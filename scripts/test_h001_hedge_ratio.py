"""H-001 Pairs Trading Hedge Ratio Test Script (ew_1to1 vs static_ret_ols vs rolling_ret_ols_60d).

Pre-registered test script for H-001 in project `statarb-research`.
Every real run (without `--dry-run` or `--self-test`) counts as ONE vault-wide trial and writes
`experiments/E-xxx.md` with deterministic metrics computed exclusively in Python (never by hand).

Data contract (exported from the uSMART / point-in-time pipeline into `data/usmart_sp500/`, gitignored):
  1) `prices.{parquet,csv.gz,csv}` — daily corporate-action-adjusted prices:
       required columns: date (YYYY-MM-DD), asset_id (permanent ID), adj_close (> 0)
       optional columns: adj_open (> 0, for t+1 open execution robustness), volume (>= 0),
                         delist_ret (float, folded into last day's return), ticker (display label),
                         includes_delisted (bool metadata flag)
  2) `membership.{parquet,csv.gz,csv}` — point-in-time S&P 500 membership + GICS sector:
       either monthly format:   month (YYYY-MM) or as_of_date (YYYY-MM-DD), asset_id, gics_sector
       or interval format:      asset_id, gics_sector, start_date, end_date (blank/NaN = still active)

Usage:
  uv run python scripts/test_h001_hedge_ratio.py --self-test
  uv run python scripts/test_h001_hedge_ratio.py --hypothesis H-001 --variant ew_1to1 --sample in_sample --dry-run
  uv run python scripts/test_h001_hedge_ratio.py --hypothesis H-001 --variant static_ret_ols --sample in_sample
  uv run python scripts/test_h001_hedge_ratio.py --hypothesis H-001 --variant rolling_ret_ols_60d --sample in_sample
"""
from __future__ import annotations

import argparse
import math
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

VAULT = Path(__file__).resolve().parents[1]
SCRIPT_REL = "scripts/test_h001_hedge_ratio.py"
DEFAULT_DATA_REL = "data/usmart_sp500"

VARIANTS = ("ew_1to1", "static_ret_ols", "rolling_ret_ols_60d")
CANDIDATE_VARIANTS = ("static_ret_ols", "rolling_ret_ols_60d")
BASELINE_VARIANT = "ew_1to1"
ALLOWED_STATUS = {"preregistered", "testing"}

# Pre-registered fixed strategy constants (DO NOT modify after first trial without issuing protocol v2)
FORMATION_MONTHS = 12
TRADING_MONTHS = 6
TOP_PAIRS = 20
Z_WINDOW_DAYS = 60
ROLLING_BETA_DAYS = 60
ENTRY_Z = 2.0
EXIT_Z = 0.0
DEFAULT_COSTS_BPS = 5.0
DEFAULT_SHORT_BORROW_BPS_PA = 50.0
BOOTSTRAP_REPS = 2000
BOOTSTRAP_BLOCK = 21
BOOTSTRAP_SEED = 20261202
MIN_UNIVERSE_STOCKS = 100
MIN_TRADING_DAYS = 252
EXTREME_DAILY_RET = 1.0  # +/-100% single-day return anomaly threshold

FIELD_ORDER = [
    "type", "id", "hypothesis", "trial_no", "code_ref", "variant", "rebalance",
    "top_pairs", "z_window", "entry_z", "exit_z", "costs_bps", "short_borrow_bps_pa",
    "sample", "sharpe", "gross_sharpe", "ann_return", "t_stat", "nw_t_stat", "max_dd",
    "turnover", "break_even_bps", "diff_sharpe_vs_ew", "p_hac_vs_ew", "p_boot_vs_ew",
    "sharpe_exact", "diff_sharpe_vs_ew_exact", "p_hac_vs_ew_exact", "p_boot_vs_ew_exact",
    "next_open_sharpe", "known_biases", "reviewer_verdict", "run_at", "tags",
]
METRICS = ["sharpe", "ann_return", "t_stat", "max_dd"]


class GateError(Exception):
    """Raised when a pre-registration gate or data integrity check blocks execution."""


# ---------- vault helpers ----------

def read_note(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    if not text.startswith("---") or end == -1:
        return {}, text
    return yaml.safe_load(text[3:end]) or {}, text[end + 4:]


def find_hypothesis(vault: Path, hyp_id: str) -> Path:
    for path in sorted((vault / "hypotheses").glob("*.md")):
        meta, _ = read_note(path)
        if meta.get("id") == hyp_id:
            return path
    raise GateError(f"ไม่พบ hypothesis id '{hyp_id}' ใน hypotheses/")


def experiments_for(vault: Path, stem: str) -> list[tuple[Path, dict]]:
    out = []
    for path in sorted((vault / "experiments").glob("E-*.md")):
        meta, _ = read_note(path)
        if f"[[{stem}]]" in str(meta.get("hypothesis", "")):
            out.append((path, meta))
    return out


def has_run(meta: dict) -> bool:
    return bool(meta.get("run_at")) or any(meta.get(k) not in (None, "") for k in METRICS)


def next_experiment_id(vault: Path) -> str:
    exp_dir = vault / "experiments"
    exp_dir.mkdir(exist_ok=True)
    nums = [int(m.group(1)) for p in exp_dir.glob("E-*.md") if (m := re.fullmatch(r"E-(\d+)", p.stem))]
    return f"E-{max(nums, default=0) + 1:03d}"


def parse_window(text: str) -> tuple[pd.Period, pd.Period]:
    if not text or ".." not in str(text):
        raise GateError(f"รูปแบบช่วงเวลาต้องเป็น YYYY-MM..YYYY-MM แต่ได้ '{text}'")
    start, end = str(text).strip().split("..", 1)
    return pd.Period(start.strip(), "M"), pd.Period(end.strip(), "M")


def git_ref(vault: Path) -> str:
    try:
        sha = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=vault, check=True, capture_output=True, text=True
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "--", SCRIPT_REL], cwd=vault, check=True, capture_output=True, text=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return f"{SCRIPT_REL}@nogit"
    return f"{SCRIPT_REL}@{sha}{'-dirty' if dirty else ''}"


# ---------- data loading & point-in-time audit ----------

def _read_table(base_dir: Path, stem: str) -> tuple[pd.DataFrame, Path]:
    for ext in (".parquet", ".csv.gz", ".csv"):
        cand = base_dir / f"{stem}{ext}"
        if cand.is_file():
            if ext == ".parquet":
                return pd.read_parquet(cand), cand
            return pd.read_csv(cand), cand
    raise GateError(
        f"ไม่พบไฟล์ {stem}.{{parquet,csv.gz,csv}} ใน '{base_dir}' — "
        "กรุณา export ข้อมูลจาก pipeline uSMART ลงโฟลเดอร์นี้ตาม schema ใน `--help` ก่อนรันจริง"
    )


def load_and_audit_data(
    data_dir: Path, min_stocks: int = MIN_UNIVERSE_STOCKS
) -> tuple[dict[str, pd.DataFrame], pd.DataFrame, dict]:
    """Load prices & point-in-time membership, run pre-trial price/volume sanity audit."""
    prices_df, prices_path = _read_table(data_dir, "prices")
    memb_df, memb_path = _read_table(data_dir, "membership")

    req_price_cols = {"date", "asset_id", "adj_close"}
    missing_p = req_price_cols - set(prices_df.columns)
    if missing_p:
        raise GateError(f"{prices_path.name} ขาดคอลัมน์บังคับ: {sorted(missing_p)}")

    prices_df = prices_df.copy()
    prices_df["date"] = pd.to_datetime(prices_df["date"])
    prices_df["asset_id"] = prices_df["asset_id"].astype(str)
    if prices_df.duplicated(subset=["date", "asset_id"]).any():
        raise GateError(f"{prices_path.name} มีแถวซ้ำของ (date, asset_id)")
    if (prices_df["adj_close"] <= 0).any():
        raise GateError(f"{prices_path.name} พบค่า adj_close <= 0")

    prices_df = prices_df.sort_values(["date", "asset_id"])
    close_wide = prices_df.pivot(index="date", columns="asset_id", values="adj_close").sort_index()
    if close_wide.shape[1] < min_stocks:
        raise GateError(
            f"จำนวนหุ้นใน {prices_path.name} มีเพียง {close_wide.shape[1]} ตัว (ต้องมีอย่างน้อย {min_stocks} ตัว)"
        )

    ret_wide = close_wide.pct_change(fill_method=None)
    if "delist_ret" in prices_df.columns:
        delist_rows = prices_df.dropna(subset=["delist_ret"])
        for row in delist_rows.itertuples():
            if row.date in ret_wide.index and row.asset_id in ret_wide.columns:
                base_r = ret_wide.at[row.date, row.asset_id]
                base_r = 0.0 if pd.isna(base_r) else float(base_r)
                ret_wide.at[row.date, row.asset_id] = (1.0 + base_r) * (1.0 + float(row.delist_ret)) - 1.0

    open_wide = None
    if "adj_open" in prices_df.columns and prices_df["adj_open"].notna().any():
        if (prices_df["adj_open"].dropna() <= 0).any():
            raise GateError(f"{prices_path.name} พบค่า adj_open <= 0")
        open_wide = prices_df.pivot(index="date", columns="asset_id", values="adj_open").reindex_like(close_wide)

    zero_vol_days = 0
    if "volume" in prices_df.columns:
        zero_vol_days = int((prices_df["volume"].fillna(0) <= 0).sum())

    extreme_count = int((ret_wide.abs() > EXTREME_DAILY_RET).sum().sum())
    has_delist_col = "delist_ret" in prices_df.columns and prices_df["delist_ret"].notna().any()
    inc_delist_flag = bool(prices_df["includes_delisted"].iloc[0]) if "includes_delisted" in prices_df.columns else False

    # Normalize membership into monthly table: index = Period('M'), columns: asset_id, gics_sector
    memb_df = memb_df.copy()
    if {"asset_id", "gics_sector"} - set(memb_df.columns):
        raise GateError(f"{memb_path.name} ต้องมีคอลัมน์ asset_id และ gics_sector")
    memb_df["asset_id"] = memb_df["asset_id"].astype(str)
    memb_df["gics_sector"] = memb_df["gics_sector"].astype(str)

    all_months = pd.period_range(close_wide.index.min().to_period("M"), close_wide.index.max().to_period("M"), freq="M")
    if "month" in memb_df.columns or "as_of_date" in memb_df.columns:
        col = "month" if "month" in memb_df.columns else "as_of_date"
        memb_df["ym"] = pd.to_datetime(memb_df[col]).dt.to_period("M") if col == "as_of_date" else memb_df[col].map(
            lambda x: pd.Period(str(x)[:7], "M")
        )
        monthly_memb = memb_df[["ym", "asset_id", "gics_sector"]].drop_duplicates(["ym", "asset_id"])
    elif "start_date" in memb_df.columns:
        memb_df["start_ym"] = pd.to_datetime(memb_df["start_date"]).dt.to_period("M")
        end_col = memb_df.get("end_date")
        memb_df["end_ym"] = (
            pd.to_datetime(end_col).dt.to_period("M") if end_col is not None else pd.Period("2099-12", "M")
        )
        memb_df["end_ym"] = memb_df["end_ym"].fillna(pd.Period("2099-12", "M"))
        records = []
        for row in memb_df.itertuples():
            ym_rng = all_months[(all_months >= row.start_ym) & (all_months <= row.end_ym)]
            for ym in ym_rng:
                records.append((ym, row.asset_id, row.gics_sector))
        monthly_memb = pd.DataFrame(records, columns=["ym", "asset_id", "gics_sector"]).drop_duplicates(["ym", "asset_id"])
    else:
        raise GateError(f"{memb_path.name} ต้องเป็นรูปแบบรายเดือน (month/as_of_date) หรือช่วงวัน (start_date/end_date)")

    biases: list[str] = []
    if not (has_delist_col or inc_delist_flag):
        biases.append("broker-delisted-coverage-unverified")
    if extreme_count > 0:
        biases.append(f"extreme-daily-returns:{extreme_count}")

    ticker_map = {}
    if "ticker" in prices_df.columns:
        ticker_map = prices_df.dropna(subset=["ticker"]).groupby("asset_id")["ticker"].last().to_dict()

    panels = {"close": close_wide, "ret": ret_wide}
    if open_wide is not None:
        panels["open"] = open_wide
    audit = {
        "prices_path": prices_path.name,
        "memb_path": memb_path.name,
        "n_assets_total": int(close_wide.shape[1]),
        "n_days_total": int(close_wide.shape[0]),
        "extreme_daily_rets": extreme_count,
        "zero_vol_days": zero_vol_days,
        "biases": biases,
        "ticker_map": ticker_map,
    }
    return panels, monthly_memb, audit


# ---------- core hedge ratio & pairs backtest engine ----------

def _ols_through_origin(y: np.ndarray, x: np.ndarray) -> float:
    denom = float(np.dot(x, x))
    if denom <= 1e-18 or not np.isfinite(denom):
        return 1.0
    b = float(np.dot(y, x) / denom)
    return b if np.isfinite(b) else 1.0


def select_cohort_pairs(
    close_form: pd.DataFrame, log_ret_form: pd.DataFrame, sector_map: dict[str, str], top_k: int = TOP_PAIRS
) -> list[tuple[str, str, float]]:
    """Select top_k minimum-SSD same-sector pairs on the formation window.

    Within each pair, order (Y, X) deterministically so std(lr_Y) >= std(lr_X) (tie-break: asset_id).
    Also pre-computes the static formation return-OLS slope `b_static` on formation log returns.
    """
    valid = close_form.notna().all(axis=0) & log_ret_form.iloc[1:].notna().all(axis=0)
    eligible = [a for a in close_form.columns[valid] if a in sector_map]
    by_sector: dict[str, list[str]] = {}
    for asset in eligible:
        by_sector.setdefault(sector_map[asset], []).append(asset)

    norm_p = close_form[eligible] / close_form[eligible].iloc[0]
    lr_mat = log_ret_form[eligible].iloc[1:]
    vols = lr_mat.std(ddof=1).to_dict()

    candidates: list[tuple[float, str, str, float]] = []
    for _, members in sorted(by_sector.items()):
        members = sorted(members)
        m = len(members)
        if m < 2:
            continue
        arr = norm_p[members].to_numpy(dtype=float)  # shape (T, m)
        for i in range(m):
            diff = arr[:, i : i + 1] - arr[:, i + 1 :]
            ssds = np.sum(diff * diff, axis=0)
            for offset, ssd in enumerate(ssds):
                a1, a2 = members[i], members[i + 1 + offset]
                # Deterministic orientation: higher formation return volatility as Y
                if (vols[a1], a1) >= (vols[a2], a2):
                    y_id, x_id = a1, a2
                else:
                    y_id, x_id = a2, a1
                b_stat = _ols_through_origin(
                    lr_mat[y_id].to_numpy(dtype=float), lr_mat[x_id].to_numpy(dtype=float)
                )
                candidates.append((float(ssd), y_id, x_id, b_stat))

    candidates.sort(key=lambda item: (item[0], item[1], item[2]))
    return [(y_id, x_id, b_stat) for _, y_id, x_id, b_stat in candidates[:top_k]]


def _pair_graph_stats(pairs: list[tuple[str, str, float]]) -> tuple[int, int]:
    deg: dict[str, int] = {}
    for y_id, x_id, _ in pairs:
        deg[y_id] = deg.get(y_id, 0) + 1
        deg[x_id] = deg.get(x_id, 0) + 1
    if not deg:
        return 0, 0
    max_deg = max(deg.values())
    shared_pairs = sum(d * (d - 1) // 2 for d in deg.values())
    return max_deg, shared_pairs


def simulate_cohort_weights(
    log_close: pd.DataFrame,
    log_ret: pd.DataFrame,
    pairs: list[tuple[str, str, float]],
    trade_dates: pd.DatetimeIndex,
    variant: str,
    z_window: int = Z_WINDOW_DAYS,
    beta_window: int = ROLLING_BETA_DAYS,
    entry_z: float = ENTRY_Z,
    exit_z: float = EXIT_Z,
) -> pd.DataFrame:
    """Compute strictly causal target stock weights W_{c, t} decided at close t (held over day t+1).

    Crucial guarantee (Shcherbyna 2026):
      - `z_t` and `b_t` at index `t` use ONLY data up to and including day `t`.
      - Target weight decided at close `t` is applied to realized stock returns on day `t+1`.
      - On the last day of `trade_dates` (or if either leg has missing price at `t`), target weight is 0
        so all cohort positions close cleanly at the end of the 6-month trading period.
    """
    if variant not in VARIANTS:
        raise ValueError(f"Unknown variant: {variant}")

    assets = sorted({a for y_id, x_id, _ in pairs for a in (y_id, x_id)})
    if not pairs or len(trade_dates) < 2:
        return pd.DataFrame(0.0, index=trade_dates, columns=assets)

    # Locate integer positions in full log_close index for fast trailing window slices
    full_idx = log_close.index
    pos_map = {dt: idx for idx, dt in enumerate(full_idx)}
    lp_np = log_close[assets].to_numpy(dtype=float)
    lr_np = log_ret[assets].to_numpy(dtype=float)
    col_ix = {a: i for i, a in enumerate(assets)}

    n_days = len(trade_dates)
    n_pairs = len(pairs)
    pair_q = np.zeros(n_pairs, dtype=int)
    weights_out = np.zeros((n_days, len(assets)), dtype=float)

    for d_i, dt in enumerate(trade_dates):
        g_idx = pos_map[dt]
        is_last_cohort_day = d_i == (n_days - 1)
        if is_last_cohort_day or g_idx < max(z_window, beta_window):
            pair_q[:] = 0
            continue

        active_legs: list[tuple[int, int, float, float]] = []
        for p_i, (y_id, x_id, b_static) in enumerate(pairs):
            yi, xi = col_ix[y_id], col_ix[x_id]
            y_win = lp_np[g_idx - z_window + 1 : g_idx + 1, yi]
            x_win = lp_np[g_idx - z_window + 1 : g_idx + 1, xi]
            if not (np.all(np.isfinite(y_win)) and np.all(np.isfinite(x_win))):
                pair_q[p_i] = 0
                continue

            if variant == "ew_1to1":
                b_t = 1.0
            elif variant == "static_ret_ols":
                b_t = b_static
            else:  # rolling_ret_ols_60d (strictly causal trailing window ending at g_idx)
                ry_w = lr_np[g_idx - beta_window + 1 : g_idx + 1, yi]
                rx_w = lr_np[g_idx - beta_window + 1 : g_idx + 1, xi]
                if not (np.all(np.isfinite(ry_w)) and np.all(np.isfinite(rx_w))):
                    pair_q[p_i] = 0
                    continue
                b_t = _ols_through_origin(ry_w, rx_w)

            # Evaluate 60-day trailing log-price spread under fixed current b_t to get causal z_t
            spread_win = (y_win - y_win[0]) - b_t * (x_win - x_win[0])
            sd = float(np.std(spread_win, ddof=1))
            if sd <= 1e-12 or not np.isfinite(sd):
                pair_q[p_i] = 0
                continue
            z_t = float((spread_win[-1] - float(np.mean(spread_win))) / sd)

            q_prev = pair_q[p_i]
            if q_prev == 0:
                if z_t >= entry_z:
                    q_now = -1
                elif z_t <= -entry_z:
                    q_now = 1
                else:
                    q_now = 0
            elif q_prev == 1:
                q_now = 0 if z_t >= exit_z else 1
            else:  # q_prev == -1
                q_now = 0 if z_t <= -exit_z else -1

            pair_q[p_i] = q_now
            if q_now != 0:
                # Gross-exposure-normalized sizing: |w_Y| + |w_X| == 1.0 always
                denom = 1.0 + abs(b_t)
                wy = float(q_now) * (1.0 / denom)
                wx = -float(q_now) * (b_t / denom)
                active_legs.append((yi, xi, wy, wx))

        if active_legs:
            scale = 1.0 / len(active_legs)  # equal-weight across open pairs in cohort
            for yi, xi, wy, wx in active_legs:
                weights_out[d_i, yi] += wy * scale
                weights_out[d_i, xi] += wx * scale

    return pd.DataFrame(weights_out, index=trade_dates, columns=assets)


def run_backtest_engine(
    panels: dict[str, pd.DataFrame],
    monthly_memb: pd.DataFrame,
    window: tuple[pd.Period, pd.Period],
    variant: str,
    costs_bps: float = DEFAULT_COSTS_BPS,
    short_borrow_bps_pa: float = DEFAULT_SHORT_BORROW_BPS_PA,
    top_k: int = TOP_PAIRS,
    z_window: int = Z_WINDOW_DAYS,
    beta_window: int = ROLLING_BETA_DAYS,
    min_days: int = MIN_TRADING_DAYS,
) -> dict:
    """Run overlapping 12m/6m pairs backtest with leg-based P&L accounting."""
    close = panels["close"]
    ret = panels["ret"]
    log_close = np.log(close)
    log_ret = log_close.diff()

    ym_series = close.index.to_period("M")
    # Cohort start months `c` whose 6-month trading window [c, c+5] overlaps [window[0], window[1]]
    first_cohort = window[0] - (TRADING_MONTHS - 1)
    last_cohort = window[1]
    cohort_starts = pd.period_range(first_cohort, last_cohort, freq="M")

    memb_by_ym = {
        ym: dict(zip(grp["asset_id"], grp["gics_sector"])) for ym, grp in monthly_memb.groupby("ym")
    }

    in_sample_mask = (ym_series >= window[0]) & (ym_series <= window[1])
    eval_dates = close.index[in_sample_mask]
    if len(eval_dates) < min_days:
        raise GateError(f"จำนวนวันทำการในช่วงทดสอบมีเพียง {len(eval_dates)} วัน (ต้องมีอย่างน้อย {min_days} วัน)")

    # Accumulate cohort weight matrices across dates (including 1 day before eval_dates[0] for lagged entry)
    eval_start_pos = close.index.get_loc(eval_dates[0])
    start_pos_with_lag = max(0, eval_start_pos - 1)
    relevant_dates = close.index[start_pos_with_lag : close.index.get_loc(eval_dates[-1]) + 1]

    weight_sum = pd.DataFrame(0.0, index=relevant_dates, columns=close.columns)
    active_cohort_count = pd.Series(0, index=relevant_dates, dtype=int)
    max_degs: list[int] = []
    shared_counts: list[int] = []
    n_cohorts_formed = 0

    for c_start in cohort_starts:
        form_start = c_start - FORMATION_MONTHS
        form_end = c_start - 1
        trade_end = c_start + (TRADING_MONTHS - 1)

        form_mask = (ym_series >= form_start) & (ym_series <= form_end)
        trade_mask = (ym_series >= c_start) & (ym_series <= trade_end)
        if form_mask.sum() < max(z_window + 5, 120) or trade_mask.sum() < 5:
            continue

        sector_map = memb_by_ym.get(form_end, {})
        if not sector_map:
            continue

        pairs = select_cohort_pairs(close.loc[form_mask], log_ret.loc[form_mask], sector_map, top_k=top_k)
        if not pairs:
            continue

        n_cohorts_formed += 1
        md, sc = _pair_graph_stats(pairs)
        max_degs.append(md)
        shared_counts.append(sc)

        c_dates = close.index[trade_mask]
        w_cohort = simulate_cohort_weights(
            log_close, log_ret, pairs, c_dates, variant=variant, z_window=z_window, beta_window=beta_window
        )
        common_dates = w_cohort.index.intersection(relevant_dates)
        if len(common_dates) > 0:
            weight_sum.loc[common_dates, w_cohort.columns] += w_cohort.loc[common_dates]
            active_cohort_count.loc[common_dates] += 1

    if n_cohorts_formed == 0:
        raise GateError("ไม่สามารถสร้าง cohort คู่หุ้นได้เลย (ตรวจช่วงปีของราคาและตาราง membership)")

    denom = active_cohort_count.replace(0, 1).astype(float)
    port_w = weight_sum.div(denom, axis=0)  # target weights decided at close t

    # Lagged weights W_{t-1} earn realized stock returns r_t on eval_dates!
    w_lag = port_w.shift(1).reindex(eval_dates).fillna(0.0)
    w_prev_lag = port_w.shift(2).reindex(eval_dates).fillna(0.0)
    r_realized = ret.reindex(eval_dates).fillna(0.0)

    # Stock-by-stock leg P&L contributions (strictly tradable leg accounting)
    stock_gross_contrib = w_lag * r_realized
    daily_gross = stock_gross_contrib.sum(axis=1)

    # Turnover on weight changes + short borrow cost on short leg
    daily_two_way_turn = (w_lag - w_prev_lag).abs().sum(axis=1)
    daily_trade_cost = daily_two_way_turn * (costs_bps / 1e4)
    daily_short_notional = (-w_lag.clip(upper=0.0)).sum(axis=1)
    daily_borrow_cost = daily_short_notional * (short_borrow_bps_pa / 252.0 / 1e4)
    daily_net = daily_gross - daily_trade_cost - daily_borrow_cost

    # Stock-level net attribution (allocate trading & borrow costs per stock leg)
    stock_turn_cost = (w_lag - w_prev_lag).abs() * (costs_bps / 1e4)
    stock_borrow_cost = (-w_lag.clip(upper=0.0)) * (short_borrow_bps_pa / 252.0 / 1e4)
    stock_net_contrib = stock_gross_contrib - stock_turn_cost - stock_borrow_cost
    stock_totals = stock_net_contrib.sum(axis=0).sort_values(ascending=False)

    pos_pool = float(stock_totals[stock_totals > 0].sum())
    top5_share = float(stock_totals.iloc[:5].clip(lower=0.0).sum() / pos_pool) if pos_pool > 1e-12 else 0.0
    top1_asset = str(stock_totals.index[0]) if len(stock_totals) > 0 else ""
    net_ex_top1 = daily_net - (stock_net_contrib[top1_asset] if top1_asset else 0.0)

    # Optional robustness check: execute at next day's open (t+1 open -> t+2 open)
    next_open_sharpe = None
    if "open" in panels:
        open_px = panels["open"]
        open_to_open_ret = open_px.shift(-1) / open_px - 1.0  # realized from open t+1 to open t+2 when indexed at t+1
        r_open_exec = open_to_open_ret.reindex(eval_dates).fillna(0.0)
        open_net = (w_lag * r_open_exec).sum(axis=1) - daily_trade_cost - daily_borrow_cost
        sd_o = float(open_net.std(ddof=1))
        next_open_sharpe = float(open_net.mean() / sd_o * np.sqrt(252.0)) if sd_o > 1e-12 else 0.0

    summary = compute_return_metrics(daily_gross, daily_net, daily_two_way_turn, daily_borrow_cost)
    ex1_sd = float(net_ex_top1.std(ddof=1))
    ex1_sr = float(net_ex_top1.mean() / ex1_sd * np.sqrt(252.0)) if ex1_sd > 1e-12 else 0.0
    ex1_wealth = (1.0 + net_ex_top1).cumprod()
    ex1_ann = float(ex1_wealth.iloc[-1] ** (252.0 / len(net_ex_top1)) - 1.0)

    summary.update({
        "daily_net": daily_net,
        "daily_gross": daily_gross,
        "w_lag": w_lag,
        "r_realized": r_realized,
        "n_cohorts": n_cohorts_formed,
        "first_date": str(eval_dates[0].date()),
        "last_date": str(eval_dates[-1].date()),
        "top5_profit_share": top5_share,
        "top1_asset": top1_asset,
        "ex_top1_sharpe": ex1_sr,
        "ex_top1_ann_return": ex1_ann,
        "next_open_sharpe": next_open_sharpe,
        "max_deg_median": float(np.median(max_degs)),
        "max_deg_max": int(np.max(max_degs)),
        "shared_pairs_median": float(np.median(shared_counts)),
        "shared_pairs_max": int(np.max(shared_counts)),
    })
    return summary


# ---------- statistical inference (HAC delta method + circular block bootstrap) ----------

def _newey_west_var(x: np.ndarray, lags: int | None = None) -> float:
    n = len(x)
    if n < 4:
        return float(np.var(x, ddof=1))
    if lags is None:
        lags = max(1, int(math.floor(4.0 * ((n / 100.0) ** (2.0 / 9.0)))))
    xc = x - np.mean(x)
    gamma0 = float(np.dot(xc, xc) / n)
    v = gamma0
    for k in range(1, min(lags + 1, n)):
        w = 1.0 - k / (lags + 1.0)
        cov = float(np.dot(xc[k:], xc[:-k]) / n)
        v += 2.0 * w * cov
    return max(v, 1e-18)


def compute_return_metrics(
    daily_gross: pd.Series, daily_net: pd.Series, daily_two_way_turn: pd.Series, daily_borrow_cost: pd.Series
) -> dict:
    net = daily_net.to_numpy(dtype=float)
    gross = daily_gross.to_numpy(dtype=float)
    turn = daily_two_way_turn.to_numpy(dtype=float)
    borrow = daily_borrow_cost.to_numpy(dtype=float)
    n = len(net)

    sd_net = float(np.std(net, ddof=1))
    sd_gross = float(np.std(gross, ddof=1))
    sharpe = float(np.mean(net) / sd_net * np.sqrt(252.0)) if sd_net > 1e-15 else 0.0
    gross_sharpe = float(np.mean(gross) / sd_gross * np.sqrt(252.0)) if sd_gross > 1e-15 else 0.0
    t_stat = float(np.mean(net) / (sd_net / np.sqrt(n))) if sd_net > 1e-15 else 0.0
    nw_se = math.sqrt(_newey_west_var(net) / n)
    nw_t_stat = float(np.mean(net) / nw_se) if nw_se > 1e-15 else 0.0

    wealth = pd.Series((1.0 + net)).cumprod()
    gross_wealth = pd.Series((1.0 + gross)).cumprod()
    ann_return = float(wealth.iloc[-1] ** (252.0 / n) - 1.0)
    gross_ann_return = float(gross_wealth.iloc[-1] ** (252.0 / n) - 1.0)
    max_dd = float((wealth / wealth.cummax().clip(lower=1.0) - 1.0).min())

    mean_two_way_turn = float(np.mean(turn))
    mean_after_borrow = float(np.mean(gross - borrow))
    break_even_bps = float((mean_after_borrow / mean_two_way_turn) * 1e4) if mean_two_way_turn > 1e-12 else 0.0

    return {
        "sharpe": sharpe,
        "gross_sharpe": gross_sharpe,
        "ann_return": ann_return,
        "gross_ann_return": gross_ann_return,
        "t_stat": t_stat,
        "nw_t_stat": nw_t_stat,
        "max_dd": max_dd,
        "turnover": 0.5 * mean_two_way_turn,  # one-way daily turnover
        "two_way_turnover": mean_two_way_turn,
        "break_even_bps": break_even_bps,
        "mean_daily_gross_bps": float(np.mean(gross) * 1e4),
        "mean_daily_net_bps": float(np.mean(net) * 1e4),
        "n_days": n,
    }


def _sharpe_diff_grad(ra: np.ndarray, rb: np.ndarray) -> tuple[float, np.ndarray, np.ndarray]:
    mu_a, mu_b = float(np.mean(ra)), float(np.mean(rb))
    ga, gb = float(np.mean(ra * ra)), float(np.mean(rb * rb))
    var_a = max(ga - mu_a * mu_a, 1e-16)
    var_b = max(gb - mu_b * mu_b, 1e-16)
    sa, sb = math.sqrt(var_a), math.sqrt(var_b)
    diff_daily = (mu_a / sa) - (mu_b / sb)
    grad = np.array([ga / (sa ** 3), -gb / (sb ** 3), -0.5 * mu_a / (sa ** 3), 0.5 * mu_b / (sb ** 3)], dtype=float)
    v_mat = np.column_stack([ra - mu_a, rb - mu_b, ra * ra - ga, rb * rb - gb])
    return diff_daily, grad, v_mat


def sharpe_difference_tests(
    ret_cand: pd.Series,
    ret_base: pd.Series,
    n_boot: int = BOOTSTRAP_REPS,
    block_size: int = BOOTSTRAP_BLOCK,
    seed: int = BOOTSTRAP_SEED,
) -> dict:
    """Test H0: SR(cand) <= SR(base) vs H1: SR(cand) > SR(base) via Ledoit–Wolf HAC & studentized CBB."""
    aligned = pd.concat([ret_cand.rename("a"), ret_base.rename("b")], axis=1).dropna()
    ra = aligned["a"].to_numpy(dtype=float)
    rb = aligned["b"].to_numpy(dtype=float)
    n = len(ra)
    if n < 30 or np.allclose(ra, rb):
        return {"diff_sharpe": 0.0, "z_hac": 0.0, "p_hac_onesided": 0.5, "p_boot_onesided": 0.5}

    diff_daily, grad, v_mat = _sharpe_diff_grad(ra, rb)
    lags = max(1, int(math.floor(4.0 * ((n / 100.0) ** (2.0 / 9.0)))))
    psi = (v_mat.T @ v_mat) / n
    for k in range(1, min(lags + 1, n)):
        w = 1.0 - k / (lags + 1.0)
        gk = (v_mat[k:].T @ v_mat[:-k]) / n
        psi = psi + w * (gk + gk.T)

    se_hac = math.sqrt(max(float(grad.T @ psi @ grad), 1e-18) / n)
    z_hac = diff_daily / se_hac
    p_hac_onesided = 0.5 * math.erfc(z_hac / math.sqrt(2.0))

    # Studentized Circular Block Bootstrap (Ledoit & Wolf 2008, Section 3.2)
    rng = np.random.default_rng(seed)
    n_blocks = int(math.ceil(n / block_size))
    m_len = n_blocks * block_size
    ra_wrap = np.concatenate([ra, ra[:block_size]])
    rb_wrap = np.concatenate([rb, rb[:block_size]])

    exceed = 0
    valid_b = 0
    for _ in range(n_boot):
        starts = rng.integers(0, n, size=n_blocks)
        idx = (starts[:, None] + np.arange(block_size)[None, :]).ravel()[:n]
        ra_b = ra_wrap[idx]
        rb_b = rb_wrap[idx]
        diff_b, grad_b, v_b = _sharpe_diff_grad(ra_b, rb_b)
        # Exact block-covariance Psi* over complete blocks (pad to m_len if needed)
        idx_full = (starts[:, None] + np.arange(block_size)[None, :]).ravel()[:m_len]
        mu_ab = np.array([np.mean(ra_b), np.mean(rb_b), np.mean(ra_b * ra_b), np.mean(rb_b * rb_b)])
        raw_full = np.column_stack([
            ra_wrap[idx_full] - mu_ab[0],
            rb_wrap[idx_full] - mu_ab[1],
            ra_wrap[idx_full] ** 2 - mu_ab[2],
            rb_wrap[idx_full] ** 2 - mu_ab[3],
        ])
        block_sums = raw_full.reshape(n_blocks, block_size, 4).sum(axis=1) / math.sqrt(block_size)
        psi_b = (block_sums.T @ block_sums) / n_blocks
        se_b = math.sqrt(max(float(grad_b.T @ psi_b @ grad_b), 1e-18) / n)
        t_star = (diff_b - diff_daily) / se_b
        valid_b += 1
        if t_star >= z_hac:
            exceed += 1

    p_boot_onesided = (exceed + 1.0) / (valid_b + 1.0)
    return {
        "diff_sharpe": float(diff_daily * math.sqrt(252.0)),
        "z_hac": float(z_hac),
        "p_hac_onesided": float(p_hac_onesided),
        "p_boot_onesided": float(p_boot_onesided),
    }


# ---------- note rendering ----------

def render_experiment_note(meta: dict, stats: dict, diff_stats: dict, audit: dict, forced_oos: bool) -> str:
    fm = yaml.safe_dump(
        {k: meta[k] for k in FIELD_ORDER}, sort_keys=False, allow_unicode=True, default_flow_style=None, width=200
    )
    oos_warn = (
        "\n> ⚠️ รัน `out_of_sample` ด้วย `--force-oos` ก่อนมี `in_sample` ที่ผ่าน Reviewer\n" if forced_oos else ""
    )
    next_open_txt = f"{stats['next_open_sharpe']:.3f}" if stats["next_open_sharpe"] is not None else "N/A (ไม่มี adj_open)"
    return f"""---
{fm}---

# {meta['id']}: H-001 `{meta['variant']}` ({meta['sample']}) · trial {meta['trial_no']}

> สร้างอัตโนมัติโดย `{meta['code_ref']}` เมื่อ {meta['run_at']} ห้ามแก้ตัวเลขด้วยมือ
{oos_warn}
## Config
- Hypothesis: {meta['hypothesis']} · Variant: `{meta['variant']}` · Sample: `{meta['sample']}`
- ช่วงวันเทรดที่วัดผล: {stats['first_date']} ถึง {stats['last_date']} ({stats['n_days']} วันทำการ · {stats['n_cohorts']} cohorts ที่เปิดใช้งาน)
- Universe & ข้อมูล: `{audit['prices_path']}` + `{audit['memb_path']}` (หุ้นทั้งหมดในไฟล์ {audit['n_assets_total']} ตัว · วันข้อมูล {audit['n_days_total']} วัน)
- การเลือกคู่ (เหมือนกันทุก variant): GICS sector เดียวกัน · SSD ต่ำสุด {meta['top_pairs']} คู่ต่อรอบ (formation {FORMATION_MONTHS} เดือน / เทรด {TRADING_MONTHS} เดือน ซ้อน 6 พอร์ต)
- สัญญาณและขนาดขา: rolling z-score {meta['z_window']} วัน (เปิด ±{meta['entry_z']}, ปิด {meta['exit_z']}, lag 1 วัน) · คง gross exposure `w_Y = 1/(1+|b|), w_X = -b/(1+|b|)` · คิด P&L จากขาหุ้นจริงเท่านั้น
- ต้นทุน: {meta['costs_bps']} bps × two-way turnover รายวัน + ค่ายืมหุ้นขา short {meta['short_borrow_bps_pa']} bps/ปี

## ผลลัพธ์
| Metric | ค่า |
|---|---|
| Net Sharpe (annualized) | {stats['sharpe']:.3f} |
| Gross Sharpe (annualized) | {stats['gross_sharpe']:.3f} |
| Net Annual Return (geometric) | {stats['ann_return'] * 100:.2f}% |
| Gross Annual Return (geometric) | {stats['gross_ann_return'] * 100:.2f}% |
| t-stat รายวัน (OLS / Newey–West HAC) | {stats['t_stat']:.3f} / {stats['nw_t_stat']:.3f} |
| Max Drawdown (net) | {stats['max_dd'] * 100:.2f}% |
| One-way Daily Turnover | {stats['turnover'] * 100:.2f}% |
| Break-even Cost (bps ต่อหน่วย two-way turnover หลังหักค่ายืมหุ้น) | {stats['break_even_bps']:.2f} bps |
| ผลต่าง Net Sharpe เทียบ `ew_1to1` (`SR(variant) − SR(ew_1to1)`) | {diff_stats['diff_sharpe']:+.3f} |
| One-sided p-value เทียบ `ew_1to1` (HAC delta / Circular block bootstrap) | {diff_stats['p_hac_onesided']:.4f} / {diff_stats['p_boot_onesided']:.4f} |
| Robustness: Net Sharpe เมื่อส่งคำสั่งที่ราคาเปิดวัน `t+1` | {next_open_txt} |

## ตัววินิจฉัยความกระจุกตัว (โปรโตคอล v1 ข้อ 9)
| ตัววินิจฉัย | ค่า |
|---|---|
| สัดส่วนกำไรสุทธิจากหุ้น 5 ตัวสูงสุด | {stats['top5_profit_share'] * 100:.2f}% |
| หุ้นที่ทำกำไรสุทธิสูงสุดอันดับ 1 (`asset_id`) | `{stats['top1_asset']}` |
| Net Sharpe / Net Ann. Return เมื่อตัดหุ้นอันดับ 1 ออก | {stats['ex_top1_sharpe']:.3f} / {stats['ex_top1_ann_return'] * 100:.2f}% |
| Max degree ของหุ้นในพอร์ตคู่ต่อ cohort (median / max) | {stats['max_deg_median']:.1f} / {stats['max_deg_max']} |
| จำนวนคู่ของคู่ที่ใช้หุ้นร่วมกันต่อ cohort (median / max) | {stats['shared_pairs_median']:.1f} / {stats['shared_pairs_max']} |

## การตรวจสอบคุณภาพข้อมูลและข้อจำกัดที่รู้อยู่แล้ว
- ผลตอบแทนรายวันของหุ้นรายตัวเกิน ±{EXTREME_DAILY_RET * 100:.0f}% ในชุดข้อมูล: {audit['extreme_daily_rets']} ครั้ง · วันที่ volume <= 0: {audit['zero_vol_days']} ครั้ง
- Known biases: `{meta['known_biases']}`
- บัญชี P&L คำนวณจากขาหุ้นจริง (`w_{{t-1}} * r_t`) ตรวจผ่าน unit test ป้องกัน phantom mean reversion แล้ว

## Reviewer notes
รอ Reviewer ตรวจ (`reviewer_verdict: pending`)
"""


# ---------- built-in pytest / --self-test sanity checks ----------

def _make_synthetic_market(
    n_days: int = 760, n_per_sector: int = 8, cointegrated: bool = False, seed: int = 20261202
) -> tuple[dict[str, pd.DataFrame], pd.DataFrame]:
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2017-01-02", periods=n_days)
    sectors = ["TECH", "FIN"]
    asset_ids = [f"ID_{s}_{i:02d}" for s in sectors for i in range(n_per_sector)]
    sec_map = {f"ID_{s}_{i:02d}": s for s in sectors for i in range(n_per_sector)}

    log_p = np.zeros((n_days, len(asset_ids)), dtype=float)
    if not cointegrated:
        # Pure independent Gaussian random walks with heterogeneous volatilities
        vols = rng.uniform(0.008, 0.028, size=len(asset_ids))
        inc = rng.normal(0.0, 1.0, size=(n_days, len(asset_ids))) * vols[None, :]
        log_p = 4.0 + np.cumsum(inc, axis=0)
    else:
        # True cointegrated pairs with distinct non-unit betas (b = 2.0) + stationary AR(1) residuals
        for s_idx in range(len(sectors)):
            base_col = s_idx * n_per_sector
            common = np.cumsum(rng.normal(0.0, 0.012, size=(n_days, n_per_sector // 2)), axis=0)
            for p_k in range(n_per_sector // 2):
                c_x = base_col + 2 * p_k
                c_y = base_col + 2 * p_k + 1
                ar_err = np.zeros(n_days)
                for t in range(1, n_days):
                    ar_err[t] = 0.75 * ar_err[t - 1] + rng.normal(0.0, 0.012)
                log_p[:, c_x] = 4.0 + common[:, p_k]
                log_p[:, c_y] = 4.0 + 2.0 * common[:, p_k] + ar_err

    close_df = pd.DataFrame(np.exp(log_p), index=dates, columns=asset_ids)
    ret_df = close_df.pct_change(fill_method=None)
    open_df = close_df * np.exp(rng.normal(0.0, 0.001, size=close_df.shape))

    ym_all = pd.period_range(dates.min().to_period("M"), dates.max().to_period("M"), freq="M")
    memb_rows = [(ym, aid, sec_map[aid]) for ym in ym_all for aid in asset_ids]
    memb_df = pd.DataFrame(memb_rows, columns=["ym", "asset_id", "gics_sector"])
    return {"close": close_df, "ret": ret_df, "open": open_df}, memb_df


def test_leg_pnl_reconciliation_no_phantom() -> None:
    """Check 1 (Shcherbyna 2026): reported gross return equals exact sum of lagged leg weights * stock returns."""
    panels, memb = _make_synthetic_market(n_days=760, n_per_sector=6, cointegrated=True, seed=101)
    win = (pd.Period("2018-01", "M"), pd.Period("2019-10", "M"))
    for variant in VARIANTS:
        res = run_backtest_engine(panels, memb, win, variant=variant, costs_bps=5.0, top_k=6, min_days=150)
        recomputed = (res["w_lag"] * res["r_realized"]).sum(axis=1)
        max_err = float((res["daily_gross"] - recomputed).abs().max())
        assert max_err < 1e-14, f"Leg P&L mismatch for {variant}: {max_err}"
        # Gross exposure at every active bar must be <= 1.0 + 1e-12
        max_gross_exp = float(res["w_lag"].abs().sum(axis=1).max())
        assert max_gross_exp <= 1.0 + 1e-12, f"Gross exposure exceeded 1.0 for {variant}: {max_gross_exp}"


def test_random_walk_null_zero_sharpe() -> None:
    """Check 2 (Shcherbyna 2026): on independent random walks, rolling/static beta must NOT manufacture Sharpe +5..+14."""
    gross_sharpes: dict[str, list[float]] = {v: [] for v in VARIANTS}
    win = (pd.Period("2018-01", "M"), pd.Period("2019-10", "M"))
    for rep in range(6):
        panels, memb = _make_synthetic_market(n_days=760, n_per_sector=6, cointegrated=False, seed=500 + rep)
        for variant in VARIANTS:
            res = run_backtest_engine(
                panels, memb, win, variant=variant, costs_bps=0.0, short_borrow_bps_pa=0.0, top_k=6, min_days=150
            )
            gross_sharpes[variant].append(res["gross_sharpe"])

    for variant, srs in gross_sharpes.items():
        med = float(np.median(srs))
        # Spread-change bug gives +6 to +14 on 100% of paths; true leg accounting stays near 0
        assert abs(med) < 1.25, f"Random-walk null failed for {variant}: median gross Sharpe = {med:.3f} ({srs})"


def test_sharpe_diff_inference_runs() -> None:
    """Verify Ledoit–Wolf HAC delta method and studentized circular block bootstrap produce valid p-values."""
    rng = np.random.default_rng(42)
    base = pd.Series(rng.normal(0.0, 0.01, size=400))
    better = base + rng.normal(0.0012, 0.004, size=400)
    out = sharpe_difference_tests(better, base, n_boot=300, block_size=21, seed=42)
    assert out["diff_sharpe"] > 0.5
    assert 0.0 <= out["p_hac_onesided"] < 0.05
    assert 0.0 <= out["p_boot_onesided"] < 0.05


def run_self_tests() -> int:
    test_leg_pnl_reconciliation_no_phantom()
    test_random_walk_null_zero_sharpe()
    test_sharpe_diff_inference_runs()
    print("PASS: H-001 self-tests passed (leg P&L reconciliation, random-walk null test, HAC + block bootstrap)")
    return 0


# ---------- CLI entry point ----------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--hypothesis", default="H-001", help="Hypothesis ID (default: H-001)")
    parser.add_argument("--variant", choices=VARIANTS, default=BASELINE_VARIANT, help="Hedge ratio variant to run")
    parser.add_argument("--sample", choices=["in_sample", "out_of_sample"], default="in_sample")
    parser.add_argument("--costs-bps", type=float, default=DEFAULT_COSTS_BPS)
    parser.add_argument("--short-borrow-bps-pa", type=float, default=DEFAULT_SHORT_BORROW_BPS_PA)
    parser.add_argument("--data-dir", type=Path, default=None, help=f"Default: <vault>/{DEFAULT_DATA_REL}")
    parser.add_argument("--vault", type=Path, default=VAULT)
    parser.add_argument("--dry-run", action="store_true", help="ตรวจ gate และพิมพ์ผลโดยไม่เขียนไฟล์ (ไม่นับเป็น trial)")
    parser.add_argument("--self-test", action="store_true", help="รัน unit tests (leg P&L + random-walk null) ไม่นับเป็น trial")
    parser.add_argument(
        "--force-oos",
        action="store_true",
        help="ยอมรัน out_of_sample ก่อนมี in_sample ที่ผ่าน Reviewer (จะถูกบันทึก oos-before-review)",
    )
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    if args.self_test:
        return run_self_tests()

    vault = args.vault.resolve()
    data_dir = (args.data_dir or (vault / DEFAULT_DATA_REL)).resolve()

    try:
        hyp_path = find_hypothesis(vault, args.hypothesis)
        hyp, _ = read_note(hyp_path)
        status = hyp.get("status")
        if status not in ALLOWED_STATUS:
            raise GateError(
                f"{args.hypothesis} มี status='{status}' ต้องเป็น preregistered หรือ testing ก่อนรัน"
            )
        stem = hyp_path.stem
        existing = experiments_for(vault, stem)
        forced_oos = False
        if args.sample == "out_of_sample":
            passed = [
                m
                for _, m in existing
                if m.get("sample") == "in_sample"
                and m.get("reviewer_verdict") == "pass"
                and str(m.get("variant")) == args.variant
            ]
            if not passed:
                if not args.force_oos:
                    raise GateError(
                        f"ยังไม่มี in_sample ของ `{args.variant}` ใน {args.hypothesis} ที่ได้ reviewer_verdict: pass "
                        "ห้ามแตะ out_of_sample"
                    )
                forced_oos = True

        window = parse_window(hyp[args.sample])

        if args.dry_run and not data_dir.exists():
            print(
                f"DRY-RUN READY  {args.hypothesis} ({status}) · variant={args.variant} · sample={args.sample} "
                f"({window[0]}..{window[1]}) · gate ผ่านครบ · รอไฟล์ข้อมูลใน '{data_dir.relative_to(vault)}/' "
                "(ยังไม่ได้เขียนไฟล์และไม่นับเป็น trial)"
            )
            return 0

        panels, monthly_memb, audit = load_and_audit_data(data_dir)
        stats = run_backtest_engine(
            panels,
            monthly_memb,
            window,
            variant=args.variant,
            costs_bps=args.costs_bps,
            short_borrow_bps_pa=args.short_borrow_bps_pa,
        )
        if args.variant == BASELINE_VARIANT:
            diff_stats = {"diff_sharpe": 0.0, "z_hac": 0.0, "p_hac_onesided": 0.5, "p_boot_onesided": 0.5}
        else:
            base_stats = run_backtest_engine(
                panels,
                monthly_memb,
                window,
                variant=BASELINE_VARIANT,
                costs_bps=args.costs_bps,
                short_borrow_bps_pa=args.short_borrow_bps_pa,
            )
            diff_stats = sharpe_difference_tests(stats["daily_net"], base_stats["daily_net"])
    except GateError as exc:
        print(f"REFUSED  {exc}")
        return 2

    stubs = [(p, m) for p, m in existing if not has_run(m)]
    trial_no = max((int(m.get("trial_no") or 0) for _, m in existing if has_run(m)), default=0) + 1
    exp_path = stubs[0][0] if stubs else vault / "experiments" / f"{next_experiment_id(vault)}.md"
    biases = list(audit["biases"]) + (["oos-before-review"] if forced_oos else [])

    meta = {
        "type": "experiment",
        "id": exp_path.stem,
        "hypothesis": f"[[{stem}]]",
        "trial_no": trial_no,
        "code_ref": git_ref(vault),
        "variant": args.variant,
        "rebalance": "daily-signal-6m-overlapping-cohorts",
        "top_pairs": TOP_PAIRS,
        "z_window": Z_WINDOW_DAYS,
        "entry_z": ENTRY_Z,
        "exit_z": EXIT_Z,
        "costs_bps": int(args.costs_bps) if float(args.costs_bps).is_integer() else float(args.costs_bps),
        "short_borrow_bps_pa": (
            int(args.short_borrow_bps_pa)
            if float(args.short_borrow_bps_pa).is_integer()
            else float(args.short_borrow_bps_pa)
        ),
        "sample": args.sample,
        "sharpe": round(stats["sharpe"], 3),
        "gross_sharpe": round(stats["gross_sharpe"], 3),
        "ann_return": round(stats["ann_return"], 4),
        "t_stat": round(stats["t_stat"], 3),
        "nw_t_stat": round(stats["nw_t_stat"], 3),
        "max_dd": round(stats["max_dd"], 4),
        "turnover": round(stats["turnover"], 4),
        "break_even_bps": round(stats["break_even_bps"], 2),
        "diff_sharpe_vs_ew": round(diff_stats["diff_sharpe"], 3),
        "p_hac_vs_ew": round(diff_stats["p_hac_onesided"], 4),
        "p_boot_vs_ew": round(diff_stats["p_boot_onesided"], 4),
        # unrounded values used by scripts/h001_kill_criteria.py (H-001 deviation D-2); rounded fields above are for display
        "sharpe_exact": float(stats["sharpe"]),
        "diff_sharpe_vs_ew_exact": float(diff_stats["diff_sharpe"]),
        "p_hac_vs_ew_exact": float(diff_stats["p_hac_onesided"]),
        "p_boot_vs_ew_exact": float(diff_stats["p_boot_onesided"]),
        "next_open_sharpe": round(stats["next_open_sharpe"], 3) if stats["next_open_sharpe"] is not None else "",
        "known_biases": biases,
        "reviewer_verdict": "pending",
        "run_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tags": ["experiment", "pairs-trading", "hedge-ratio"],
    }
    note = render_experiment_note(meta, stats, diff_stats, audit, forced_oos)
    summary_line = (
        f"{meta['id']} trial {trial_no} · {args.variant} {args.sample} · netSR {meta['sharpe']} "
        f"(ΔEW {meta['diff_sharpe_vs_ew']:+.3f}, p_hac={meta['p_hac_vs_ew']}, p_boot={meta['p_boot_vs_ew']}) · "
        f"ann {meta['ann_return']} · maxDD {meta['max_dd']}"
    )

    if args.dry_run:
        print(note)
        print(f"DRY-RUN  {summary_line} (ไม่ได้เขียนไฟล์)")
        return 0

    exp_path.parent.mkdir(exist_ok=True)
    exp_path.write_text(note, encoding="utf-8", newline="\n")
    print(f"WROTE  {exp_path.relative_to(vault).as_posix()}  {summary_line}")
    if status == "preregistered":
        hyp_txt = hyp_path.read_text(encoding="utf-8")
        hyp_path.write_text(hyp_txt.replace("status: preregistered", "status: testing", 1), encoding="utf-8", newline="\n")
        print(f"UPDATED  {hyp_path.relative_to(vault).as_posix()}  status: preregistered → testing")
    return 0


if __name__ == "__main__":
    sys.exit(main())

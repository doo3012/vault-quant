"""Check the 'VaR p%' labels on pp. 14–15 of the Marupanthorn StatArb slides (source note marupanthorn-statistical-arbitrage-2025).

The two slides are raster images without a text layer, so the label values were read by eye from enlarged crops of the
embedded images. Some digits are hidden under the plotted series. This script:
  1. extracts the embedded image of each page from the PDF in raw/ (native resolution),
  2. finds the pixel row of every horizontal dashed line in the main panel,
  3. fits value = a + b * row on the labels read with no hidden digit, and reports the value implied for every line
     (this checks the hidden digits to the precision one pixel allows),
  4. measures the colour of each band between neighbouring lines (red-orange vs blue),
  5. computes, from the printed labels only, Q99 − Q50, Q50 − Q1 and their ratio, and where 0 falls among the labels.

Nothing here uses strategy returns; it reads a source document, so it is not a trial.

Usage:
  uv run python scripts/marupanthorn_var_labels.py [--pdf raw/sources/marupanthorn-statistical-arbitrage-2025.pdf]
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

VAULT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = VAULT / "raw" / "sources" / "marupanthorn-statistical-arbitrage-2025.pdf"
LEVELS = [99, 90, 80, 70, 60, 50, 40, 30, 20, 10, 1]  # top to bottom on the slide

# Values as printed, read by eye from 5x crops (2026-12-03). `clear=False` marks a label with a hidden character;
# the hidden character is noted. These rows are excluded from the fit and checked against it instead.
LABELS = {
    14: {
        99: (1.5224, True, ""), 90: (0.8778, True, ""), 80: (0.6195, True, ""), 70: (0.3550, True, ""),
        60: (0.1723, True, ""), 50: (-0.0217, True, ""),
        40: (-0.1889, False, "last digit hidden by data points (read -0.188_)"),
        30: (-0.3223, False, "second decimal partly crossed by the series"),
        20: (-0.5472, False, "third character after '-0.5' hidden (read -0.5_72)"),
        10: (-0.9093, False, "first decimal partly crossed by the series"),
        1: (-1.4592, False, "sign and integer digit hidden (read _.4592)"),
    },
    15: {
        99: (93.5989, True, ""), 90: (58.5662, True, ""), 80: (29.8753, True, ""), 70: (9.9806, True, ""),
        60: (-3.9192, True, ""), 50: (-11.7036, True, "percent digit partly hidden, value clear"),
        40: (-16.6769, True, "percent digit partly hidden, value clear"),
        30: (-21.1953, False, "minus sign hidden (read _21.1953)"),
        20: (-27.8566, True, "percent sign partly hidden, value clear"),
        10: (-37.0795, False, "third decimal hidden (read -37.07_5)"),
        1: (-48.1038, True, ""),
    },
}
PANEL_X = (600, 1150)  # columns of the main panel to the right of the labels


def page_image(pdf: Path, page: int) -> np.ndarray:
    doc = pymupdf.open(pdf)
    xref = doc[page - 1].get_images(full=True)[0][0]
    return np.asarray(Image.open(io.BytesIO(doc.extract_image(xref)["image"])).convert("RGB")).astype(int)


def dashed_rows(a: np.ndarray) -> list[int]:
    """Rows where a large share of panel pixels are clearly darker than the row's typical background."""
    x0, x1 = PANEL_X
    lum = a[:, x0:x1].mean(axis=2)
    bg = np.percentile(lum, 90, axis=1, keepdims=True)
    frac = (lum < bg - 25).mean(axis=1)
    dark = lum < bg - 25
    # a dashed line alternates dark/light many times along the row; a solid spine or band edge does not
    switches = np.abs(np.diff(dark.astype(int), axis=1)).sum(axis=1)
    # the bottom x-axis spine is solid across the panel; tick-label text below it must not count as a line
    spine = max(r for r in range(len(lum)) if lum[r].mean() < 100)
    rows = [r for r in range(spine) if frac[r] > 0.30 and switches[r] >= 40]
    groups: list[list[int]] = []
    for r in rows:
        if groups and r - groups[-1][-1] <= 2:
            groups[-1].append(r)
        else:
            groups.append([r])
    return [int(round(np.mean(g))) for g in groups]


def band_colour(a: np.ndarray, r0: int, r1: int) -> tuple[str, tuple[int, int, int]]:
    x0, x1 = PANEL_X
    block = a[r0 + 2 : r1 - 1, x0:x1].reshape(-1, 3)
    lum = block.mean(axis=1)
    block = block[lum >= np.percentile(lum, 50)]  # drop the plotted series and dashes
    r, g, b = (int(v) for v in np.median(block, axis=0))
    if abs(r - b) < 6:
        name = "white/grey"
    else:
        name = "red-orange" if r > b else "blue"
    return name, (r, g, b)


def check_page(pdf: Path, page: int) -> None:
    a = page_image(pdf, page)
    rows = dashed_rows(a)
    labels = LABELS[page]
    print(f"== p. {page} · embedded image {a.shape[1]}x{a.shape[0]} · dashed lines found: {len(rows)}")
    if len(rows) != len(LEVELS):
        print(f"  rows {rows} · expected {len(LEVELS)} lines, stopping for this page")
        return
    clear = [(rows[i], labels[lv][0]) for i, lv in enumerate(LEVELS) if labels[lv][1]]
    x, y = np.array(clear, dtype=float).T
    b, a0 = np.polyfit(x, y, 1)
    resid = y - (a0 + b * x)
    print(f"  fit on {len(clear)} clear labels: value per pixel row {b:+.5f} · max |residual| {np.abs(resid).max():.4f}")
    for i, lv in enumerate(LEVELS):
        val, ok, note = labels[lv]
        implied = a0 + b * rows[i]
        tag = "clear" if ok else "HIDDEN"
        print(f"  VaR {lv:>2}%: row {rows[i]:>3} · printed {val:+.4f} · implied by fit {implied:+.4f} "
              f"(diff {implied - val:+.4f}) · {tag}{' · ' + note if note else ''}")
    print("  band colour between neighbouring lines (top to bottom):")
    edges = [0] + rows + [a.shape[0] - 40]
    for i in range(len(rows) - 1):
        name, rgb = band_colour(a, rows[i], rows[i + 1])
        print(f"    VaR {LEVELS[i]:>2}% → VaR {LEVELS[i + 1]:>2}%: {name} {rgb}")
    name, rgb = band_colour(a, rows[-1], rows[-1] + 12)
    print(f"    just below VaR  1%: {name} {rgb}")

    q = {lv: labels[lv][0] for lv in LEVELS}
    up, down = q[99] - q[50], q[50] - q[1]
    print(f"  from printed labels: Q99 − Q50 = {up:.4f} · Q50 − Q1 = {down:.4f} · ratio = {up / down:.4f}")
    ordered = sorted(q.items())
    below = [lv for lv, v in ordered if v < 0]
    above = [lv for lv, v in ordered if v > 0]
    print(f"  labels below 0: VaR {below[0]}%..{below[-1]}% · above 0: VaR {above[0]}%..{above[-1]}% "
          f"→ 0 lies between VaR {below[-1]}% ({q[below[-1]]}) and VaR {above[0]}% ({q[above[0]]})")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", type=Path, default=DEFAULT_PDF)
    args = ap.parse_args()
    for page in (14, 15):
        check_page(args.pdf, page)
    return 0


if __name__ == "__main__":
    sys.exit(main())

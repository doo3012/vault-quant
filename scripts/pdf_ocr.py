"""OCR helper for scanned PDFs. Deterministic steps only; no LLM is called from here.

  check   <pdf>                      which pages have a usable text layer and which need OCR
  engine  <pdf> [--lang tha+eng]     OCR the pages without text using OCRmyPDF + Tesseract, then write
                                     <stem>.source.txt with "=== pdf page N ===" markers (same format as
                                     source_to_text.py). The original PDF is never modified.
  render  <pdf> --pages 3,5-7        write page images to <stem>.pages/p-003.png for a vision model or the eye
  verify  <llm.txt> --against <txt>  compare the numbers on each page between an LLM transcription and the
                                     engine text; every number the two do not share must be checked by eye

Why the split: an OCR engine fails visibly (garbled characters), a language model fails silently (a fluent,
plausible, wrong number). Engine first; a model only for pages the engine cannot read; `verify` after.

Usage: python scripts/pdf_ocr.py check raw/sources/<id>.pdf
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MIN_CHARS = 50          # a page with fewer non-space characters has no usable text layer
MAX_BAD_RATIO = 0.05    # share of U+FFFD / private-use characters that marks a broken text layer
MARKER = re.compile(r"^=== pdf page (\d+) ===\s*$", re.M)
THAI_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")


def page_stats(pdf: Path) -> list[dict]:
    import pymupdf
    stats = []
    for i, page in enumerate(pymupdf.open(pdf), 1):
        text = re.sub(r"\s+", "", page.get_text())
        bad = sum(1 for ch in text if ch == "�" or "" <= ch <= "")
        ok = len(text) >= MIN_CHARS and bad / max(len(text), 1) <= MAX_BAD_RATIO
        stats.append({"page": i, "chars": len(text), "bad": bad, "has_text": ok})
    return stats


def ranges(pages: list[int]) -> str:
    """[3, 4, 5, 9] -> '3-5,9'"""
    out, start, prev = [], None, None
    for p in pages + [None]:
        if start is None:
            start = prev = p
        elif p is not None and p == prev + 1:
            prev = p
        else:
            out.append(str(start) if start == prev else f"{start}-{prev}")
            start = prev = p
    return ",".join(out)


def parse_pages(spec: str) -> list[int]:
    pages: set[int] = set()
    for part in spec.split(","):
        lo, _, hi = part.strip().partition("-")
        pages.update(range(int(lo), int(hi or lo) + 1))
    return sorted(pages)


def summary(pdf: Path) -> dict:
    stats = page_stats(pdf)
    weak = [s["page"] for s in stats if not s["has_text"]]
    verdict = "text-layer" if not weak else "scanned" if len(weak) == len(stats) else "mixed"
    return {"file": pdf.name, "pages": len(stats), "verdict": verdict, "weak_pages": weak, "per_page": stats}


def cmd_check(args) -> int:
    info = summary(args.pdf)
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
        return 0
    print(f"{info['file']}: {info['pages']} หน้า · {info['verdict']}")
    if not info["weak_pages"]:
        print(f"ทุกหน้ามีข้อความ ไม่ต้อง OCR → python scripts/source_to_text.py {args.pdf}")
    else:
        print(f"หน้าที่ไม่มีข้อความใช้ได้ ({len(info['weak_pages'])}): {ranges(info['weak_pages'])}")
        print(f"→ python scripts/pdf_ocr.py engine {args.pdf}")
    return 0


def cmd_engine(args) -> int:
    pdf: Path = args.pdf
    before = summary(pdf)
    if not before["weak_pages"] and not args.force:
        print("ทุกหน้ามีข้อความอยู่แล้ว ไม่ต้อง OCR (ใช้ scripts/source_to_text.py) · บังคับด้วย --force")
        return 0
    if shutil.which("tesseract") is None:
        print("ไม่พบ tesseract · macOS: brew install tesseract tesseract-lang · Ubuntu: apt install tesseract-ocr tesseract-ocr-tha",
              file=sys.stderr)
        return 1
    version = subprocess.run(["tesseract", "--version"], capture_output=True, text=True).stdout.split("\n")[0].strip()
    out_pdf = pdf.with_name(pdf.stem + ".ocr.pdf")
    # --skip-text leaves pages that already have text untouched; --output-type pdf avoids needing Ghostscript.
    # The sidecar is Tesseract's own text, one form feed per page. Reading the OCR text back out of the PDF
    # instead puts a space between every Thai glyph, which breaks searching for Thai phrases.
    with tempfile.TemporaryDirectory() as tmp:
        sidecar = Path(tmp) / "sidecar.txt"
        cmd = [sys.executable, "-m", "ocrmypdf", "--skip-text", "--output-type", "pdf", "-l", args.lang,
               "--sidecar", str(sidecar), str(pdf), str(out_pdf)]
        run = subprocess.run(cmd, capture_output=True, text=True)
        if run.returncode != 0:
            print(run.stderr.strip()[-1500:] or "ocrmypdf ล้มเหลว (ติดตั้งด้วย pip install ocrmypdf)", file=sys.stderr)
            return 1
        ocr_text = sidecar.read_text(encoding="utf-8").split("\f") if sidecar.is_file() else []

    import pymupdf
    blocks = []
    for i, page in enumerate(pymupdf.open(pdf), 1):
        from_ocr = i in before["weak_pages"] and i <= len(ocr_text)
        # Pages with text keep the original layer. Tesseract writes sara am as nikhahit + sara aa; fold it back
        # so that searching for ordinary Thai spelling (e.g. "กำไร") finds the OCR text.
        body = ocr_text[i - 1].replace("\u0e4d\u0e32", "\u0e33").strip() if from_ocr else page.get_text().strip()
        blocks.append(f"=== pdf page {i} ===\n{body}\n\n")
    text = "".join(blocks)
    still_weak = [p for p, s in zip(range(1, len(blocks) + 1), page_stats(out_pdf)) if not s["has_text"]]
    sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
    ocr_pages = ranges(before["weak_pages"]) or "-"
    out_txt = pdf.with_name(pdf.stem + ".source.txt")
    out_txt.write_text(f"<!-- source: {pdf.name} · sha256 {sha} · text_origin: ocr-engine · ocr_pages: {ocr_pages} "
                       f"· ocr_by: {version} ({args.lang}) -->\n{text}", encoding="utf-8")
    print(f"OK  {out_txt} · OCR หน้า {ocr_pages} · sha256 {sha[:12]}… · ocr_by: {version} ({args.lang})")
    if still_weak:
        print(f"ยังอ่านไม่ได้ ({len(still_weak)} หน้า): {ranges(still_weak)} "
              f"→ python scripts/pdf_ocr.py render {pdf} --pages {ranges(still_weak)}")
    return 0


def cmd_render(args) -> int:
    import pymupdf
    doc = pymupdf.open(args.pdf)
    out_dir = args.pdf.with_name(args.pdf.stem + ".pages")
    out_dir.mkdir(exist_ok=True)
    for p in parse_pages(args.pages):
        if not 1 <= p <= len(doc):
            print(f"ข้าม: ไม่มีหน้า {p} (ไฟล์มี {len(doc)} หน้า)", file=sys.stderr)
            continue
        target = out_dir / f"p-{p:03d}.png"
        doc[p - 1].get_pixmap(dpi=args.dpi).save(target)
        print(f"WROTE  {target}")
    return 0


def numbers_by_page(text: str) -> dict[int, set[str]]:
    """{page: numbers on it}; '1,234.50' and '๑,๒๓๔.๕๐' both become '1234.50'. Single digits are ignored."""
    parts = MARKER.split(text.translate(THAI_DIGITS))
    pages: dict[int, set[str]] = {}
    for i in range(1, len(parts), 2):
        found = {n.replace(",", "") for n in NUMBER.findall(parts[i + 1])}
        pages[int(parts[i])] = {n for n in found if len(n.replace(".", "")) >= 2}
    return pages


def compare(llm_text: str, engine_text: str) -> list[dict]:
    llm, engine = numbers_by_page(llm_text), numbers_by_page(engine_text)
    rows = []
    for page in sorted(llm):
        other = engine.get(page, set())
        rows.append({"page": page, "shared": len(llm[page] & other),
                     "only_llm": sorted(llm[page] - other), "only_engine": sorted(other - llm[page])})
    return rows


def cmd_verify(args) -> int:
    rows = compare(args.llm.read_text(encoding="utf-8"), args.against.read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    todo = 0
    for row in rows:
        todo += len(row["only_llm"])
        if args.json:
            continue
        flag = "ตรวจด้วยตา" if row["only_llm"] or row["only_engine"] else "ตรงกัน"
        print(f"หน้า {row['page']}: ตัวเลขตรงกัน {row['shared']} · {flag}")
        if row["only_llm"]:
            print(f"    มีเฉพาะในฉบับ LLM: {', '.join(row['only_llm'])}")
        if row["only_engine"]:
            print(f"    มีเฉพาะในฉบับ engine: {', '.join(row['only_engine'])}")
    if not rows:
        print("ไม่พบ marker '=== pdf page N ===' ในไฟล์ LLM", file=sys.stderr)
        return 1
    if not args.json:
        print(f"\nตัวเลขที่ต้องเทียบกับภาพหน้ากระดาษ: {todo} (ตัวเลขที่ตรงกันสองฉบับยังผิดพร้อมกันได้ แต่โอกาสน้อยกว่ามาก)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("check"); p.add_argument("pdf", type=Path); p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_check)
    p = sub.add_parser("engine"); p.add_argument("pdf", type=Path); p.add_argument("--lang", default="tha+eng")
    p.add_argument("--force", action="store_true"); p.set_defaults(func=cmd_engine)
    p = sub.add_parser("render"); p.add_argument("pdf", type=Path); p.add_argument("--pages", required=True)
    p.add_argument("--dpi", type=int, default=200); p.set_defaults(func=cmd_render)
    p = sub.add_parser("verify"); p.add_argument("llm", type=Path); p.add_argument("--against", type=Path, required=True)
    p.add_argument("--json", action="store_true"); p.set_defaults(func=cmd_verify)
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if hasattr(args, "pdf") and not args.pdf.is_file():
        print(f"ไม่พบไฟล์ {args.pdf}", file=sys.stderr)
        return 1
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

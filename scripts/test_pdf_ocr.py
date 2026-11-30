from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_ocr  # noqa: E402

pymupdf = pytest.importorskip("pymupdf")
LINES = ["Revenue for the quarter was 1,234.50 million baht.", "Gross margin 41.7 percent in 2025.",
         "Total assets 98,765 million."]


def make_pdf(path: Path) -> Path:
    """Page 1 has a text layer; page 2 is the same content as an image only (a 'scanned' page)."""
    doc = pymupdf.open()
    page = doc.new_page()
    for i, line in enumerate(LINES):
        page.insert_text((72, 100 + 30 * i), line, fontsize=14)
    pix = page.get_pixmap(dpi=200)
    scan = doc.new_page()
    scan.insert_image(scan.rect, pixmap=pix)
    doc.save(path)
    return path


def test_ranges_and_parse():
    assert pdf_ocr.ranges([3, 4, 5, 9]) == "3-5,9" and pdf_ocr.ranges([]) == ""
    assert pdf_ocr.parse_pages("3,5-7") == [3, 5, 6, 7]


def test_check_finds_the_scanned_page(tmp_path):
    info = pdf_ocr.summary(make_pdf(tmp_path / "doc.pdf"))
    assert info["verdict"] == "mixed" and info["weak_pages"] == [2]


def test_render_writes_page_image(tmp_path):
    pdf = make_pdf(tmp_path / "doc.pdf")
    assert subprocess.run([sys.executable, pdf_ocr.__file__, "render", str(pdf), "--pages", "2"]).returncode == 0
    assert (tmp_path / "doc.pages" / "p-002.png").stat().st_size > 1000


def test_verify_flags_numbers_that_differ():
    engine = "=== pdf page 2 ===\nRevenue 1,234.50 margin 41.7 in 2025\n"
    llm = "=== pdf page 2 ===\nRevenue 1,284.50 margin 41.7 in ๒๐๒๕\n"      # one silent digit error, Thai digits
    (row,) = pdf_ocr.compare(llm, engine)
    assert row == {"page": 2, "shared": 2, "only_llm": ["1284.50"], "only_engine": ["1234.50"]}


@pytest.mark.skipif(shutil.which("tesseract") is None or shutil.which("ocrmypdf") is None, reason="needs tesseract + ocrmypdf")
def test_engine_end_to_end(tmp_path):
    pdf = make_pdf(tmp_path / "doc.pdf")
    original = pdf.read_bytes()
    run = subprocess.run([sys.executable, pdf_ocr.__file__, "engine", str(pdf), "--lang", "eng"], capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    assert pdf.read_bytes() == original                                   # raw/ is never modified
    text = (tmp_path / "doc.source.txt").read_text(encoding="utf-8")
    assert "text_origin: ocr-engine · ocr_pages: 2" in text.splitlines()[0]
    pages = pdf_ocr.numbers_by_page(text)
    assert {"1234.50", "41.7", "2025", "98765"} <= pages[1]
    assert {"1234.50", "41.7", "2025", "98765"} <= pages[2]               # read back from the image

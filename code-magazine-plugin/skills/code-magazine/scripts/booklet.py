#!/usr/bin/env python3
"""Turn a finished magazine PDF into a print-ready booklet PDF.

Usage: booklet.py magazine.pdf booklet.pdf [--paper letter|a4|legal|a3|tabloid|WxH[mm|in]]

Each sheet side holds two magazine pages side by side (landscape sheet). Print
double-sided, flipped on the SHORT edge, then fold the stack in half and staple
along the fold (saddle stitch).

The page count is padded with blank pages up to a multiple of 4 (one sheet = 4
magazine pages). Blanks go just before the last page, so the cover stays the front
cover and the end page stays the back cover. Pages are scaled to fit each half, so
the magazine's own page size and the paper size do not have to match.
"""
import argparse, re, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter, PageObject, Transformation

PT_PER_IN = 72.0
PAPERS = {  # portrait (width, height) in points
    "letter": (8.5 * 72, 11 * 72), "a4": (595.28, 841.89), "legal": (8.5 * 72, 14 * 72),
    "a3": (841.89, 1190.55), "tabloid": (11 * 72, 17 * 72), "a5": (419.53, 595.28),
}

def parse_paper(s):
    s = s.strip().lower()
    if s in PAPERS:
        return PAPERS[s]
    m = re.fullmatch(r"([\d.]+)\s*x\s*([\d.]+)\s*(mm|in|cm)?", s)
    if not m:
        sys.exit(f"Unknown paper '{s}'. Use one of {', '.join(PAPERS)} or WxH with a unit, e.g. 210x297mm or 8.5x11in.")
    w, h = float(m[1]), float(m[2])
    k = {"mm": 72 / 25.4, "cm": 72 / 2.54, "in": 72.0, None: 72.0}[m[3]]
    return w * k, h * k

def sheet_order(n):
    """0-based magazine page numbers, in sheet order: front (left,right), back (left,right), ...
    None means a blank page. n is padded to a multiple of 4 first."""
    total = -(-n // 4) * 4
    pages = list(range(n - 1)) + [None] * (total - n) + [n - 1]  # blanks before the last page
    out = []
    for k in range(total // 4):
        out.append((pages[total - 1 - 2 * k], pages[2 * k]))        # front of sheet
        out.append((pages[2 * k + 1], pages[total - 2 - 2 * k]))    # back of sheet
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--paper", default="letter")
    a = ap.parse_args()

    pw, ph = parse_paper(a.paper)
    sheet_w, sheet_h = max(pw, ph), min(pw, ph)   # landscape sheet
    cell_w = sheet_w / 2

    reader = PdfReader(a.input)
    n = len(reader.pages)
    if n < 2:
        sys.exit("Need at least 2 pages to make a booklet.")
    writer = PdfWriter()

    for left, right in sheet_order(n):
        sheet = PageObject.create_blank_page(width=sheet_w, height=sheet_h)
        for idx, x0 in ((left, 0), (right, cell_w)):
            if idx is None:
                continue
            src = reader.pages[idx]
            w, h = float(src.mediabox.width), float(src.mediabox.height)
            s = min(cell_w / w, sheet_h / h)
            tx = x0 + (cell_w - w * s) / 2 - float(src.mediabox.left) * s
            ty = (sheet_h - h * s) / 2 - float(src.mediabox.bottom) * s
            sheet.merge_transformed_page(src, Transformation().scale(s).translate(tx, ty))
        writer.add_page(sheet)

    writer.write(a.output)
    total = -(-n // 4) * 4
    print(f"{n} magazine pages (+{total - n} blank) -> {len(writer.pages)} sheet sides, "
          f"{total // 4} sheets of {sheet_w / 72:.2f}x{sheet_h / 72:.2f} in -> {Path(a.output).resolve()}")
    print("Print double-sided, flip on SHORT edge, actual size (no 'fit to page'), then fold and staple.")

if __name__ == "__main__":
    main()

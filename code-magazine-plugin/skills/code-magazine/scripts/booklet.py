<path>C:\Documents\GitHub\code-magazine\skills\code-magazine\scripts\booklet.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """Turn a finished magazine PDF into a print-ready booklet PDF.
3: 
4: Usage: booklet.py magazine.pdf booklet.pdf [--paper letter|a4|legal|a3|tabloid|WxH[mm|in]]
5: 
6: Each sheet side holds two magazine pages side by side (landscape sheet). Print
7: double-sided, flipped on the SHORT edge, then fold the stack in half and staple
8: along the fold (saddle stitch).
9: 
10: The page count is padded with blank pages up to a multiple of 4 (one sheet = 4
11: magazine pages). Blanks go just before the last page, so the cover stays the front
12: cover and the end page stays the back cover. Pages are scaled to fit each half, so
13: the magazine's own page size and the paper size do not have to match.
14: """
15: import argparse, re, sys
16: from pathlib import Path
17: from pypdf import PdfReader, PdfWriter, PageObject, Transformation
18: 
19: PT_PER_IN = 72.0
20: PAPERS = {  # portrait (width, height) in points
21:     "letter": (8.5 * 72, 11 * 72), "a4": (595.28, 841.89), "legal": (8.5 * 72, 14 * 72),
22:     "a3": (841.89, 1190.55), "tabloid": (11 * 72, 17 * 72), "a5": (419.53, 595.28),
23: }
24: 
25: def parse_paper(s):
26:     s = s.strip().lower()
27:     if s in PAPERS:
28:         return PAPERS[s]
29:     m = re.fullmatch(r"([\d.]+)\s*x\s*([\d.]+)\s*(mm|in|cm)?", s)
30:     if not m:
31:         sys.exit(f"Unknown paper '{s}'. Use one of {', '.join(PAPERS)} or WxH with a unit, e.g. 210x297mm or 8.5x11in.")
32:     w, h = float(m[1]), float(m[2])
33:     k = {"mm": 72 / 25.4, "cm": 72 / 2.54, "in": 72.0, None: 72.0}[m[3]]
34:     return w * k, h * k
35: 
36: def sheet_order(n):
37:     """0-based magazine page numbers, in sheet order: front (left,right), back (left,right), ...
38:     None means a blank page. n is padded to a multiple of 4 first."""
39:     total = -(-n // 4) * 4
40:     pages = list(range(n - 1)) + [None] * (total - n) + [n - 1]  # blanks before the last page
41:     out = []
42:     for k in range(total // 4):
43:         out.append((pages[total - 1 - 2 * k], pages[2 * k]))        # front of sheet
44:         out.append((pages[2 * k + 1], pages[total - 2 - 2 * k]))    # back of sheet
45:     return out
46: 
47: def main():
48:     ap = argparse.ArgumentParser()
49:     ap.add_argument("input"); ap.add_argument("output")
50:     ap.add_argument("--paper", default="letter")
51:     a = ap.parse_args()
52: 
53:     pw, ph = parse_paper(a.paper)
54:     sheet_w, sheet_h = max(pw, ph), min(pw, ph)   # landscape sheet
55:     cell_w = sheet_w / 2
56: 
57:     reader = PdfReader(a.input)
58:     n = len(reader.pages)
59:     if n < 2:
60:         sys.exit("Need at least 2 pages to make a booklet.")
61:     writer = PdfWriter()
62: 
63:     for left, right in sheet_order(n):
64:         sheet = PageObject.create_blank_page(width=sheet_w, height=sheet_h)
65:         for idx, x0 in ((left, 0), (right, cell_w)):
66:             if idx is None:
67:                 continue
68:             src = reader.pages[idx]
69:             w, h = float(src.mediabox.width), float(src.mediabox.height)
70:             s = min(cell_w / w, sheet_h / h)
71:             tx = x0 + (cell_w - w * s) / 2 - float(src.mediabox.left) * s
72:             ty = (sheet_h - h * s) / 2 - float(src.mediabox.bottom) * s
73:             sheet.merge_transformed_page(src, Transformation().scale(s).translate(tx, ty))
74:         writer.add_page(sheet)
75: 
76:     writer.write(a.output)
77:     total = -(-n // 4) * 4
78:     print(f"{n} magazine pages (+{total - n} blank) -> {len(writer.pages)} sheet sides, "
79:           f"{total // 4} sheets of {sheet_w / 72:.2f}x{sheet_h / 72:.2f} in -> {Path(a.output).resolve()}")
80:     print("Print double-sided, flip on SHORT edge, actual size (no 'fit to page'), then fold and staple.")
81: 
82: if __name__ == "__main__":
83:     main()

(End of file - total 83 lines)
</content>
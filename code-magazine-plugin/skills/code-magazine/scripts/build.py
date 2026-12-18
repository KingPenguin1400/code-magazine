<path>C:\Documents\GitHub\code-magazine\skills\code-magazine\scripts\build.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """Build a magazine PDF from page markup, and report layout problems.
3: 
4: Usage: build.py content.html out.pdf [--style override.css] [--previews DIR]
5: content.html holds only the <section class="page ..."> blocks.
6: Exit code 1 means at least one page overflows (content would be cut off).
7: """
8: import argparse, base64, re, subprocess, sys
9: from pathlib import Path
10: from playwright.sync_api import sync_playwright
11: 
12: ASSETS = Path(__file__).resolve().parent.parent / "assets"
13: FAMILIES = {"space-grotesk": "Space Grotesk", "inter": "Inter", "jetbrains-mono": "JetBrains Mono"}
14: 
15: def font_faces():
16:     out = []
17:     for f in sorted((ASSETS / "fonts").glob("*.woff2")):
18:         m = re.match(r"(.+)-latin-(\d+)-(normal|italic)", f.stem)
19:         data = base64.b64encode(f.read_bytes()).decode()
20:         out.append(f"@font-face{{font-family:'{FAMILIES[m[1]]}';font-weight:{m[2]};font-style:{m[3]};"
21:                    f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")
22:     return "\n".join(out)
23: 
24: # Gently enlarge each article page (up to 22%) so short pages don't look empty.
25: FIT = """() => document.querySelectorAll('.page > .body, .page > .cut').forEach(box => {
26:   const w = document.createElement('div');
27:   w.className = 'fit';
28:   w.append(...box.childNodes);
29:   box.append(w);
30:   const wraps = () => [...w.querySelectorAll('pre')].filter(pre => {
31:     const h = pre.offsetHeight; pre.style.whiteSpace = 'pre';
32:     const h1 = pre.offsetHeight; pre.style.whiteSpace = ''; return h - h1 > 2;
33:   }).length;
34:   const before = wraps();
35:   const ok = () => wraps() <= before && w.getBoundingClientRect().bottom <= box.getBoundingClientRect().bottom - 2
36:     && [...w.querySelectorAll('*')].every(e => e.getBoundingClientRect().right <= box.getBoundingClientRect().right + 1);
37:   let z = 1;
38:   while (z < 1.22) { w.style.zoom = z + 0.02; if (!ok()) break; z += 0.02; }
39:   w.style.zoom = z;
40: })"""
41: 
42: CHECK = """() => [...document.querySelectorAll('.page')].map((p, i) => {
43:   const box = p.querySelector('.cut') || p.querySelector('.body') || p;
44:   const r = box.getBoundingClientRect();
45:   let low = r.top, wide = false;
46:   box.querySelectorAll('*').forEach(e => {
47:     if (getComputedStyle(e).position === 'absolute') return;
48:     const b = e.getBoundingClientRect();
49:     low = Math.max(low, b.bottom);
50:     if (b.right > r.right + 1) wide = true;
51:   });
52:   const wraps = [...p.querySelectorAll('pre')].reduce((n, pre) => {
53:     const c = pre.cloneNode(true); c.style.whiteSpace = 'pre'; pre.after(c);
54:     const extra = pre.getBoundingClientRect().height - c.getBoundingClientRect().height;
55:     c.remove(); return n + (extra > 2 ? 1 : 0);
56:   }, 0);
57:   return {n: i + 1, wraps, over: Math.round(low - r.bottom), wide,
58:           fill: Math.round(100 * (low - r.top) / r.height),
59:           normal: !!p.querySelector(':scope > .body')};
60: })"""
61: 
62: def main():
63:     ap = argparse.ArgumentParser()
64:     ap.add_argument("content"); ap.add_argument("output")
65:     ap.add_argument("--style"); ap.add_argument("--previews")
66:     a = ap.parse_args()
67:     css = font_faces() + (ASSETS / "magazine.css").read_text()
68:     if a.style:
69:         css += Path(a.style).read_text()
70:     html = (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head>"
71:             f"<body>{Path(a.content).read_text()}</body></html>")
72:     out = Path(a.output).resolve()
73:     out.with_suffix(".html").write_text(html)
74:     with sync_playwright() as p:
75:         browser = p.chromium.launch()
76:         page = browser.new_page(viewport={"width": 816, "height": 1056})
77:         page.emulate_media(media="print")
78:         page.set_content(html, wait_until="load")
79:         page.evaluate("document.fonts.ready")
80:         page.evaluate(FIT)
81:         report = page.evaluate(CHECK)
82:         page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
83:         browser.close()
84:     bad = False
85:     for r in report:
86:         notes = []
87:         if r["over"] > 1: notes.append(f"OVERFLOW by {r['over']}px"); bad = True
88:         if r["wide"]: notes.append("content too WIDE"); bad = True
89:         if r["normal"] and r["fill"] < 70: notes.append("looks sparse")
90:         if r["wraps"]: notes.append(f"{r['wraps']} code block(s) wrap lines")
91:         print(f"page {r['n']:>2}: {r['fill']:>3}% full {' | '.join(notes)}")
92:     if a.previews:
93:         d = Path(a.previews); d.mkdir(parents=True, exist_ok=True)
94:         subprocess.run(["pdftoppm", "-r", "60", "-png", str(out), str(d / "p")], check=True)
95:     print(f"{len(report)} pages -> {out}")
96:     sys.exit(1 if bad else 0)
97: 
98: if __name__ == "__main__":
99:     main()

(End of file - total 99 lines)
</content>
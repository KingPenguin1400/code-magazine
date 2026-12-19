#!/usr/bin/env python3
"""Build a magazine PDF from page markup, and report layout problems.

Usage: build.py content.html out.pdf [--style override.css] [--previews DIR]
content.html holds only the <section class="page ..."> blocks.
Exit code 1 means at least one page overflows (content would be cut off).
"""
import argparse, base64, re, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FAMILIES = {"space-grotesk": "Space Grotesk", "inter": "Inter", "jetbrains-mono": "JetBrains Mono"}

def font_faces():
    out = []
    for f in sorted((ASSETS / "fonts").glob("*.woff2")):
        m = re.match(r"(.+)-latin-(\d+)-(normal|italic)", f.stem)
        data = base64.b64encode(f.read_bytes()).decode()
        out.append(f"@font-face{{font-family:'{FAMILIES[m[1]]}';font-weight:{m[2]};font-style:{m[3]};"
                   f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")
    return "\n".join(out)

# Gently enlarge each article page (up to 22%) so short pages don't look empty.
FIT = """() => document.querySelectorAll('.page > .body, .page > .cut').forEach(box => {
  const w = document.createElement('div');
  w.className = 'fit';
  w.append(...box.childNodes);
  box.append(w);
  const wraps = () => [...w.querySelectorAll('pre')].filter(pre => {
    const h = pre.offsetHeight; pre.style.whiteSpace = 'pre';
    const h1 = pre.offsetHeight; pre.style.whiteSpace = ''; return h - h1 > 2;
  }).length;
  const before = wraps();
  const ok = () => wraps() <= before && w.getBoundingClientRect().bottom <= box.getBoundingClientRect().bottom - 2
    && [...w.querySelectorAll('*')].every(e => e.getBoundingClientRect().right <= box.getBoundingClientRect().right + 1);
  let z = 1;
  while (z < 1.22) { w.style.zoom = z + 0.02; if (!ok()) break; z += 0.02; }
  w.style.zoom = z;
})"""

CHECK = """() => [...document.querySelectorAll('.page')].map((p, i) => {
  const box = p.querySelector('.cut') || p.querySelector('.body') || p;
  const r = box.getBoundingClientRect();
  let low = r.top, wide = false;
  box.querySelectorAll('*').forEach(e => {
    if (getComputedStyle(e).position === 'absolute') return;
    const b = e.getBoundingClientRect();
    low = Math.max(low, b.bottom);
    if (b.right > r.right + 1) wide = true;
  });
  const wraps = [...p.querySelectorAll('pre')].reduce((n, pre) => {
    const c = pre.cloneNode(true); c.style.whiteSpace = 'pre'; pre.after(c);
    const extra = pre.getBoundingClientRect().height - c.getBoundingClientRect().height;
    c.remove(); return n + (extra > 2 ? 1 : 0);
  }, 0);
  return {n: i + 1, wraps, over: Math.round(low - r.bottom), wide,
          fill: Math.round(100 * (low - r.top) / r.height),
          normal: !!p.querySelector(':scope > .body')};
})"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("content"); ap.add_argument("output")
    ap.add_argument("--style"); ap.add_argument("--previews")
    a = ap.parse_args()
    css = font_faces() + (ASSETS / "magazine.css").read_text()
    if a.style:
        css += Path(a.style).read_text()
    html = (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head>"
            f"<body>{Path(a.content).read_text()}</body></html>")
    out = Path(a.output).resolve()
    out.with_suffix(".html").write_text(html)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 816, "height": 1056})
        page.emulate_media(media="print")
        page.set_content(html, wait_until="load")
        page.evaluate("document.fonts.ready")
        page.evaluate(FIT)
        report = page.evaluate(CHECK)
        page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        browser.close()
    bad = False
    for r in report:
        notes = []
        if r["over"] > 1: notes.append(f"OVERFLOW by {r['over']}px"); bad = True
        if r["wide"]: notes.append("content too WIDE"); bad = True
        if r["normal"] and r["fill"] < 70: notes.append("looks sparse")
        if r["wraps"]: notes.append(f"{r['wraps']} code block(s) wrap lines")
        print(f"page {r['n']:>2}: {r['fill']:>3}% full {' | '.join(notes)}")
    if a.previews:
        d = Path(a.previews); d.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "60", "-png", str(out), str(d / "p")], check=True)
    print(f"{len(report)} pages -> {out}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()

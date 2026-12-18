---
name: "code-magazine"
description: Make a magazine-style beginner cheat sheet (PDF) for any programming or coding language, covering how to start, the core concepts, building a first project, every project file and what it does, tools and tips, and a tear-out pocket cheat sheet. Use this whenever someone asks for a coding magazine, a language cheat sheet magazine, a "learn a language" booklet or starter guide, or runs this skill with just a language name. Can also produce a print-ready fold-and-staple booklet version (2 pages per sheet side) in Letter, A4, or another paper size. Not for quick syntax questions.
---

# Code Magazine

Turn a language name into a designed, printable magazine that takes a complete beginner from nothing installed to a working project.

## Inputs
- **Language** (required). If none was given, ask for it. That is the only question to ask up front.
- **Style** (optional). Otherwise use the house style below.
- **Print booklet** (optional). If the person wants something to print, fold and staple, also make a booklet PDF (two magazine pages per sheet side). Ask for **paper size** only if they ask for a booklet without naming one (Letter, A4, Legal, A3, Tabloid, or a custom size). Do not bring it up before the magazine is built; the offer belongs in step 6.

## House style
Bold editorial tech magazine: bright blue cover with a huge masthead, clean white pages with blue headings, dark code blocks, peach tip boxes, dark tear-out pocket cheat sheet. Space Grotesk headlines, Inter text, JetBrains Mono code. All of this is already in `assets/magazine.css` with the fonts bundled, so do not rewrite it.

For a requested style change, write a small `override.css` that redefines only what differs (usually the variables at the top of `magazine.css`) and pass it with `--style`. Keep everything the person did not mention. Check that text stays readable on any new background.

![image of python code magazine](preview.jpg)

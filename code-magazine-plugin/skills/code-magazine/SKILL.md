<path>C:\Documents\GitHub\code-magazine\skills\code-magazine\SKILL.md</path>
<type>file</type>
<content>
1: ---
2: name: "code-magazine"
3: description: Make a magazine-style beginner cheat sheet (PDF) for any programming or coding language, covering how to start, the core concepts, building a first project, every project file and what it does, tools and tips, and a tear-out pocket cheat sheet. Use this whenever someone asks for a coding magazine, a language cheat sheet magazine, a "learn a language" booklet or starter guide, or runs this skill with just a language name. Can also produce a print-ready fold-and-staple booklet version (2 pages per sheet side) in Letter, A4, or another paper size. Not for quick syntax questions.
4: ---
5: 
6: # Code Magazine
7: 
8: Turn a language name into a designed, printable magazine that takes a complete beginner from nothing installed to a working project.
9: 
10: ## Inputs
11: - **Language** (required). If none was given, ask for it. That is the only question to ask up front.
12: - **Style** (optional). Otherwise use the house style below.
13: - **Print booklet** (optional). If the person wants something to print, fold and staple, also make a booklet PDF (two magazine pages per sheet side). Ask for **paper size** only if they ask for a booklet without naming one (Letter, A4, Legal, A3, Tabloid, or a custom size). Do not bring it up before the magazine is built; the offer belongs in step 6.
14: 
15: ## House style
16: Bold editorial tech magazine: bright blue cover with a huge masthead, clean white pages with blue headings, dark code blocks, peach tip boxes, dark tear-out pocket cheat sheet. Space Grotesk headlines, Inter text, JetBrains Mono code. All of this is already in `assets/magazine.css` with the fonts bundled, so do not rewrite it.
17: 
18: For a requested style change, write a small `override.css` that redefines only what differs (usually the variables at the top of `magazine.css`) and pass it with `--style`. Keep everything the person did not mention. Check that text stays readable on any new background.
19: 
20: ## Workflow
21: 
22: ### 1. Get the facts right
23: Beginners cannot spot a wrong command, so check instead of relying on memory. With web search, confirm the current stable version, the official install steps, the standard project tooling and every link you print (prefer official docs).
24: 
25: Pick one mainstream toolchain (for example npm for JavaScript, Cargo for Rust) and use it throughout. Mention alternatives in one line at most.
26: 
27: ### 2. Build the example project for real
28: In a scratch folder, create a small but complete project (to-do list, quiz, tip calculator) using the language's normal layout, including a test. Run it and the test. Copy code and output into the magazine from those real files. If the toolchain cannot be installed here, say so in your reply and label output as expected, not tested.
29: 
30: ### 3. Write the pages
31: Read `references/page-templates.md` for the markup. Aim for 12-16 US Letter pages (use A4 via a `@page` and `.page` size override if asked):
32: 
33: 1. Cover
34: 2. Contents
35: 3. Start here: what the language is for, where to learn, what to install, editor setup, per operating system
36: 4. First program: write it, run it, read an error
37: 5. Core concepts, usually 3-4 pages: variables, types, operators, input/output, conditions, loops, functions, collections, objects or the language's equivalent, errors, modules, packages, file handling
38: 6. Build a project, 2-3 pages: plan, numbered steps, full code (files at full width, not in columns), how to run it
39: 7. Project files: a folder tree, then **every** file and folder in the project and what it does, marked as required, recommended or auto-generated. Also cover common files a beginner will meet in other projects (config, lock file, ignore file, environment file). Say which are safe to delete and which never to commit.
40: 8. Things to know: debugging, reading error messages, common beginner mistakes, good habits, basic Git
41: 9. Stuff to use: editor extensions, formatter, linter, debugger, key libraries, learning sites
42: 10. Pocket cheat sheet (dark tear-out, one page, syntax only, the thing they pin to the wall)
43: 11. End page
44: 
45: Explain every term the first time it appears. Pair each concept with a short example. Put at least one tip box on most article pages, for something that actually saves a beginner trouble.
46: 
47: Adapt when a language does not fit the mould: for HTML/CSS a "function" section becomes layout and selectors; for SQL the project is a small database. Do not invent concepts to fill the outline.
48: 
49: ### 4. Build and check
50: ```bash
51: python <skill-dir>/scripts/build.py content.html <language>-magazine.pdf --previews previews/
52: ```
53: The script enlarges short article pages a little on its own. Fix every OVERFLOW or WIDE report (move content to another page; do not shrink fonts). A "wrap lines" note on a code file usually means it should go full width instead of in a column, since broken lines confuse beginners. Fill sparse article pages with something useful or merge them. Then **look at every preview image**: the script cannot see an awkward masthead break, a lonely heading or a half-empty column. Rebuild until clean, and make sure the contents page numbers match.
54: 
55: If Playwright is missing: `pip install playwright && playwright install chromium`. `pdftoppm` (poppler) is only needed for previews. `booklet.py` needs `pypdf` (`pip install pypdf`).
56: 
57: ### 5. Make the print booklet (only if wanted)
58: The reading PDF has one page per sheet side. A booklet reorders the pages so that after printing double-sided, folding the stack in half and stapling the fold, they read in order. Build it from the finished PDF, after the page checks in step 4 are clean:
59: ```bash
60: python <skill-dir>/scripts/booklet.py <language>-magazine.pdf <language>-magazine-booklet.pdf --paper letter
61: ```
62: `--paper` takes `letter`, `a4`, `legal`, `a3`, `tabloid`, `a5`, or a custom `WxH` with a unit (`210x297mm`, `8.5x11in`). The sheets are landscape; the pages are scaled to fit each half, so the magazine's own page size does not need to match the paper. The page count is padded to a multiple of 4 with blank pages placed before the end page, so the cover and end page stay the outer covers. Sheet 1 should show the end page on the left and the cover on the right; glance at a preview (`pdftoppm -r 40 -png -f 1 -l 1`) before sending.
63: 
64: Tell the person how to print it: double-sided, flip on the **short edge**, actual size (not "fit to page"), then fold and staple in the middle. The default 12-16 pages is 3-4 sheets, which a standard stapler and a clean fold handle well.
65: 
66: ### 6. Deliver
67: Send the PDF, plus the booklet PDF if one was made. In a line or two, say the version it covers and anything you could not verify. If no booklet was requested, add one line offering a print-and-fold version in their paper size. Printing tip if relevant: enable "background graphics".

(End of file - total 67 lines)
</content>
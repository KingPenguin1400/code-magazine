<path>C:\Documents\GitHub\code-magazine\skills\code-magazine\references\page-templates.md</path>
<type>file</type>
<content>
1: # Page markup
2: 
3: `content.html` is a list of `<section class="page">` blocks. No `<html>`, `<head>` or CSS.
4: Escape `<`, `>` and `&` inside code (`&lt;` `&gt;` `&amp;`). This matters for HTML, C++, Java, Rust.
5: Optional code colors: `<span class="c">` comment, `<span class="k">` keyword, `<span class="s">` string.
6: 
7: ## Cover
8: The masthead is the language name. Above 5 characters, shrink it so no word breaks:
9: add `style="font-size:80pt"` (6-8 characters) or `60pt` (9 or more).
10: ```html
11: <section class="page cover">
12:   <div class="issue"><span>The beginner's issue</span><span>Month Year</span></div>
13:   <div class="masthead">Ruby</div>
14:   <div class="tagline">From zero to your first real project.</div>
15:   <pre class="hero">puts <span class="s">"Hello, world!"</span></pre>
16:   <div class="sticker">Pocket sheet inside!</div>
17:   <div class="lines">
18:     <div><b>Start here</b><span>Install and run your first program</span></div>
19:     <div><b>Build it</b><span>A project from empty folder to done</span></div>
20:     <div><b>Every file</b><span>What each one is for</span></div>
21:   </div>
22: </section>
23: ```
24: 
25: ## Contents
26: ```html
27: <section class="page">
28:   <div class="body">
29:     <div class="kicker">Inside this issue</div><h1>Contents</h1>
30:     <ul class="toc"><li><span class="n">03</span><div><b>Start here</b><span>Setup and first program</span></div></li></ul>
31:   </div>
32:   <div class="foot"><span>Ruby — The beginner's issue</span></div>
33: </section>
34: ```
35: 
36: ## Article page
37: The page number is added automatically after the footer text.
38: ```html
39: <section class="page">
40:   <div class="body">
41:     <div class="kicker">The basics</div>
42:     <h1>Variables and types</h1>
43:     <p class="lede">One or two sentences on why this matters.</p>
44:     <div class="cols">
45:       <div><h2>Variables</h2><p>Explanation.</p><pre>name = <span class="s">"Ada"</span></pre></div>
46:       <div><h2>Types</h2>
47:         <table><tr><th>Type</th><th>Example</th></tr><tr><td>Text</td><td><code>"hi"</code></td></tr></table>
48:         <div class="tip"><b>Tip</b><p>Short, useful advice.</p></div></div>
49:     </div>
50:   </div>
51:   <div class="foot"><span>Ruby — The basics</span></div>
52: </section>
53: ```
54: Other pieces: `<ol class="steps"><li>...</li></ol>`, `<div class="label">main.rb</div>` above a `<pre>`.
55: 
56: ## Pocket cheat sheet (dark tear-out)
57: ```html
58: <section class="page tearout">
59:   <span class="scissors">&#9986; Cut here and keep</span>
60:   <div class="cut">
61:     <h1>Pocket cheat sheet</h1>
62:     <div class="cols"><div><h3>Variables</h3><pre>x = 1</pre></div><div><h3>Loops</h3><pre>...</pre></div></div>
63:   </div>
64: </section>
65: ```
66: 
67: ## End page
68: ```html
69: <section class="page end">
70:   <h1>Now go build.</h1><div class="bar"></div>
71:   <p>One warm line, then one concrete next project.</p>
72: </section>
73: ```

(End of file - total 73 lines)
</content>
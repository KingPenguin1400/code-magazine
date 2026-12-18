# Page markup

`content.html` is a list of `<section class="page">` blocks. No `<html>`, `<head>` or CSS.
Escape `<`, `>` and `&` inside code (`&lt;` `&gt;` `&amp;`). This matters for HTML, C++, Java, Rust.
Optional code colors: `<span class="c">` comment, `<span class="k">` keyword, `<span class="s">` string.

## Cover
The masthead is the language name. Above 5 characters, shrink it so no word breaks:
add `style="font-size:80pt"` (6-8 characters) or `60pt` (9 or more).
```html
<section class="page cover">
  <div class="issue"><span>The beginner's issue</span><span>Month Year</span></div>
  <div class="masthead">Ruby</div>
  <div class="tagline">From zero to your first real project.</div>
  <pre class="hero">puts <span class="s">"Hello, world!"</span></pre>
  <div class="sticker">Pocket sheet inside!</div>
  <div class="lines">
    <div><b>Start here</b><span>Install and run your first program</span></div>
    <div><b>Build it</b><span>A project from empty folder to done</span></div>
    <div><b>Every file</b><span>What each one is for</span></div>
  </div>
</section>
```

## Contents
```html
<section class="page">
  <div class="body">
    <div class="kicker">Inside this issue</div><h1>Contents</h1>
    <ul class="toc"><li><span class="n">03</span><div><b>Start here</b><span>Setup and first program</span></div></li></ul>
  </div>
  <div class="foot"><span>Ruby — The beginner's issue</span></div>
</section>
```

## Article page
The page number is added automatically after the footer text.
```html
<section class="page">
  <div class="body">
    <div class="kicker">The basics</div>
    <h1>Variables and types</h1>
    <p class="lede">One or two sentences on why this matters.</p>
    <div class="cols">
      <div><h2>Variables</h2><p>Explanation.</p><pre>name = <span class="s">"Ada"</span></pre></div>
      <div><h2>Types</h2>
        <table><tr><th>Type</th><th>Example</th></tr><tr><td>Text</td><td><code>"hi"</code></td></tr></table>
        <div class="tip"><b>Tip</b><p>Short, useful advice.</p></div></div>
    </div>
  </div>
  <div class="foot"><span>Ruby — The basics</span></div>
</section>
```
Other pieces: `<ol class="steps"><li>...</li></ol>`, `<div class="label">main.rb</div>` above a `<pre>`.

## Pocket cheat sheet (dark tear-out)
```html
<section class="page tearout">
  <span class="scissors">&#9986; Cut here and keep</span>
  <div class="cut">
    <h1>Pocket cheat sheet</h1>
    <div class="cols"><div><h3>Variables</h3><pre>x = 1</pre></div><div><h3>Loops</h3><pre>...</pre></div></div>
  </div>
</section>
```

## End page
```html
<section class="page end">
  <h1>Now go build.</h1><div class="bar"></div>
  <p>One warm line, then one concrete next project.</p>
</section>
```

"""Render a README via GitHub's markdown API into light/dark preview HTML (served from repo root)."""
import json, re, subprocess, sys, html
from pathlib import Path
repo = Path(sys.argv[1]); md = sys.argv[2]; out = Path(sys.argv[3])
text = (repo / md).read_text(encoding="utf-8")
body = subprocess.run(["gh", "api", "markdown", "--input", "-"], input=json.dumps(
    {"text": text, "mode": "markdown", "context": "hakupao/sdtm-pedia"}), capture_output=True, text=True, check=True).stdout
# mermaid blocks -> client-side render (GitHub renders them in an iframe)
def mm(m):
    src = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
    return f'<pre class="mermaid">{html.escape(src)}</pre>'
body = re.sub(r'<div class="highlight highlight-source-mermaid[^"]*"[^>]*><pre[^>]*>(.*?)</pre></div>', mm, body, flags=re.S)
body = re.sub(r'<pre lang="mermaid"[^>]*><code>(.*?)</code></pre>', mm, body, flags=re.S)
for theme in ("light", "dark"):
    bg = "#ffffff" if theme == "light" else "#0d1117"
    page = f"""<!doctype html><html><head><meta charset="utf-8"><base href="/">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.5.1/github-markdown-{theme}.min.css">
<style>body{{background:{bg};margin:0}} .markdown-body{{box-sizing:border-box;max-width:1012px;margin:0 auto;padding:32px}}
.wrap{{max-width:1012px;margin:24px auto;border:1px solid {'#d0d7de' if theme=='light' else '#30363d'};border-radius:6px}}</style>
<script type="module">import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.esm.min.mjs';
mermaid.initialize({{startOnLoad:true, theme:'{'default' if theme=='light' else 'dark'}'}});</script>
</head><body><div class="wrap"><article class="markdown-body">{body}</article></div></body></html>"""
    (out.parent / f"{out.name}-{theme}.html").write_text(page, encoding="utf-8")
print("ok")
# second pass: GitHub API emits mermaid as an enrichment section; rewrite the generated pages
for theme in ("light", "dark"):
    f = out.parent / f"{out.name}-{theme}.html"
    s = f.read_text(encoding="utf-8")
    def enr(m):
        d = json.loads(html.unescape(m.group(1)))["data"]
        return f'<pre class="mermaid">{html.escape(d)}</pre>'
    s = re.sub(r'<section[^>]*>\s*<div class="js-render-enrichment-target" data-json="([^"]*)".*?</section>', enr, s, flags=re.S)
    f.write_text(s, encoding="utf-8")
# third pass: github.com's <themed-picture> element lets the img inside <a> follow the <source>s; emulate by unwrapping
for theme in ("light", "dark"):
    f = out.parent / f"{out.name}-{theme}.html"
    s = f.read_text(encoding="utf-8")
    s = re.sub(r'(<picture>(?:(?!</picture>).)*?)<a target="_blank"[^>]*>(<img[^>]*>)</a>', r'\1\2', s, flags=re.S)
    f.write_text(s, encoding="utf-8")

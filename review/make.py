#!/usr/bin/env python3
"""record.txt → index.html (python3 make.py)"""
import html, os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "record.txt"), encoding="utf-8").read()
out, ul = [], False
def close():
    global ul
    if ul: out.append("</ul>"); ul = False
for line in src.splitlines():
    t = html.escape(line)
    if line.startswith("- "):
        if not ul: out.append("<ul>"); ul = True
        out.append(f"<li>{t[2:]}</li>"); continue
    close()
    if line.startswith("## "): out.append(f"<h3>{t[3:]}</h3>")
    elif line.startswith("# "): out.append(f"<h2>{t[2:]}</h2>")
    elif line.startswith("  "): out.append(f'<p class="in">{t.strip()}</p>')
    elif line: out.append(f"<p>{t}</p>")
close()
page = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>전체 정리와 첨언 — Merte</title>
<style>
:root{--paper:#f6f4ee;--ink:#111110;--soft:#5d5b55;--mark:#ffe46b}
@media (prefers-color-scheme:dark){:root{--paper:#111110;--ink:#f3f1ea;--soft:#a5a299}}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.7 "Pretendard","Noto Sans KR",system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main{max-width:720px;margin:0 auto;padding:24px 20px 80px}
h2{margin:56px 0 8px;padding-top:14px;border-top:1.5px solid var(--ink);font-size:1.5rem}
main>h2:first-of-type{border:0;margin-top:24px}
h3{margin:28px 0 6px;font-size:1.08rem}
p{margin:6px 0}.in{margin-left:1em;color:var(--soft)}ul{padding-left:1.2em;margin:6px 0}
a{color:inherit}.bar{display:flex;gap:10px;flex-wrap:wrap}
.bar a{border:1.5px solid var(--ink);border-radius:8px;padding:6px 12px;text-decoration:none;font-weight:700;font-size:.9rem}
.bar a.m{background:var(--mark);color:#111110;border-color:var(--mark)}
.score{font-size:3.4rem;font-weight:900;line-height:1.1;margin:20px 0 0}
.score small{font-size:1rem;color:var(--soft);font-weight:400}
</style></head><body><main>
<div class="bar"><a href="../pages.html">← 목록</a><a class="m" href="record.txt" download="merte-record.txt">TXT 받기</a></div>
<div class="score">48<small> / 100 이상함 점수</small></div>
""" + "\n".join(out) + "\n</main></body></html>\n"
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(page)

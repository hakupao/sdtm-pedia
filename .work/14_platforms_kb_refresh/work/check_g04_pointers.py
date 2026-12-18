#!/usr/bin/env python3
"""Gemini 04 来源指针核对: (a) 引用的 knowledge_base/ 路径是否存在; (b) 紧随其后 (同一行) 的 §X.Y[.Z] 是否出现在该文件标题中;
(c) "chNN §X.Y" 简写: §X 的章号应与 chNN 一致 (§8.x 在 ch08, 不在 ch04).
用法: python3 check_g04_pointers.py <04.md> <knowledge_base>"""
import re, sys
from pathlib import Path
F, KB = Path(sys.argv[1]), Path(sys.argv[2])
CH = {int(re.match(r"ch(\d+)", p.name).group(1)): p for p in (KB / "chapters").glob("ch*.md")}
def heads(p): return "\n".join(l for l in p.read_text().splitlines() if l.startswith("#"))
for i, ln in enumerate(F.read_text().splitlines(), 1):
    for m in re.finditer(r"knowledge_base/([\w./-]+\.md)", ln):
        p = KB / m.group(1)
        if not p.exists(): print(f"L{i}\tMISSING_FILE\t{m.group(1)}"); continue
        tail = ln[m.end():m.end() + 60]
        s = re.match(r"`?\s*§\s*([\d.]+\d)", tail)
        if s and p.parent.name == "chapters" and not re.search(r"^#+\s*§?" + re.escape(s.group(1)) + r"(?![\d.]*\d)", heads(p), re.M):
            print(f"L{i}\tSECTION_NOT_IN_FILE\t{m.group(1)} §{s.group(1)}")
    for c, sec in re.findall(r"\bch0?(\d+)\b[^§\n]{0,40}?§\s*(\d+)\.(?:\d|\b)", ln):
        if int(c) != int(sec) and int(c) in CH:
            print(f"L{i}\tCHAPTER_MISMATCH\tch{c} §{sec}.x")
# (d) 简写 "chNN §X.Y.Z" 的小节须存在于该章文件
for i, ln in enumerate(F.read_text().splitlines(), 1):
    for c, sec in re.findall(r"\bch0?(\d+)\b(?:[^§\n`]{0,25})§\s*([\d.]+\d)", ln):
        p = CH.get(int(c))
        if p and int(sec.split(".")[0]) == int(c) and not re.search(r"^#+\s*§?" + re.escape(sec) + r"(?![\d.]*\d)", heads(p), re.M):
            print(f"L{i}\tSHORT_SECTION_MISSING\tch{c} §{sec}")

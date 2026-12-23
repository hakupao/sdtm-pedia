#!/usr/bin/env python3
"""VARIABLE_INDEX.md §3 的每个 CT code: 引用它的域里, 至少一个 spec.md 末尾 Cross References → Controlled Terminology 有链接,
链接指向存在的 terminology 文件, 且那个文件里确有这个码? 用法 (仓库根): python3 -I .work/16_kb_next/scripts/ct_link_check.py [KB_DIR]"""
import os, re, sys
KB = sys.argv[1] if len(sys.argv) > 1 else "knowledge_base"
rd = lambda p: open(f"{KB}/{p}", encoding="utf-8").read()
sec3 = rd("VARIABLE_INDEX.md").split("\n## 3. ", 1)[1]
codes = {m.group(1): [x.strip().split(".")[0] for x in m.group(2).split(",")] for m in re.finditer(r"^\| (C\d+) \| \d+ \| (.+) \|$", sec3, re.M)}
links = {}   # domain -> {code: file}
for d in {d for v in codes.values() for d in v}:
    t = rd(f"domains/{d}/spec.md").split("\n## Cross References", 1)[-1]
    t = t.split("\n### Controlled Terminology", 1)[1].split("\n### ", 1)[0] if "\n### Controlled Terminology" in t else ""
    links[d] = {m.group(1): m.group(2) for m in re.finditer(r"\[[^\]]*\((C\d+)\)\]\(\.\./\.\./([^)#]+)[^)]*\)", t)}
none, partial, badfile, absent = {}, {}, [], []
for c, ds in sorted(codes.items()):
    have = sorted({d for d in ds if c in links[d]}); miss = sorted(set(ds) - set(have))
    if not have: none[c] = ds
    elif miss: partial[c] = miss
    for d in have:
        f = links[d][c]
        if not os.path.exists(f"{KB}/{f}"): badfile.append((c, d, f))
        elif c not in rd(f): absent.append((c, d, f))
print("CT codes:", len(codes), "| 至少一个引用域有链接:", len(codes) - len(none), "| 一个都没有:", len(none), sorted(none.items()))
print("有的引用域缺链接的码:", len(partial), partial); print("链接目标不存在:", badfile); print("目标文件里没有这个码:", absent)

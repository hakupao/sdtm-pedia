#!/usr/bin/env python3
"""Gemini 04 (手写) 全文对 KB 机械扫描, 产出待人工复核的命中清单 (不自动判错).
(1) 变量是否存在: 以 63 域代码开头的大写词 / --XXX 通用变量, 不在 KB 变量集合里的;
(2) 域名全称: "XX (Name)" / "Name (XX)" 与 KB spec.md 标题不一致的;
(3) Core: 同一行里 "VAR ... Req|Exp|Perm" 与 KB 该变量 Core 不一致的;
(4) 计数: 含数字 + 域/变量/codelist/个 的行, 列出供人工核对.
用法: python3 scan_gemini04.py <04.md> <knowledge_base>
"""
import re, sys
from pathlib import Path

F, KB = Path(sys.argv[1]), Path(sys.argv[2])
lines = F.read_text().splitlines()

# --- KB 事实 ---
dom_name, core, kbvars = {}, {}, set()
for sp in sorted((KB / "domains").glob("*/spec.md")):
    t = sp.read_text(); d = sp.parent.name
    m = re.match(r"# (\S+) — (.+)", t)
    if m: dom_name[d] = m.group(2).strip()
    for v in re.finditer(r"^### ([A-Z][A-Z0-9]+)\s*\n(.*?)(?=^### |\Z)", t, re.M | re.S):
        kbvars.add(v.group(1))
        c = re.search(r"\*\*Core:\*\*\s*(\w+)", v.group(2))
        if c: core.setdefault(v.group(1), {})[d] = c.group(1)
alltext = "\n".join(p.read_text() for p in KB.rglob("*.md"))
generic = set(re.findall(r"--[A-Z][A-Z0-9]{1,7}\b", alltext))
words = set(re.findall(r"\b[A-Z][A-Z0-9]{2,7}\b", alltext))  # KB 中出现过的任何大写词 (含 CT 值)
codes = set(dom_name) | {"SUPP", "RELREC", "CO", "SV", "SE", "TA", "TE", "TV", "TI", "TS", "TD", "TM"}
prefixes = {c for c in dom_name if len(c) == 2}

def rep(kind, i, msg):
    print(f"{kind}\tL{i}\t{msg}\t|\t{lines[i-1].strip()[:150]}")

# 表格块的域: 首格变量中, 以某域代码开头且在该域 spec 里的最多者
from collections import Counter
tbl_dom, blk = {}, []
def _flush():
    c = Counter(v[:2] for _, v in blk if v[:2] in core.get(v, {}))
    d = c.most_common(1)[0][0] if c else None
    for j, _ in blk: tbl_dom[j] = d
for i, ln in enumerate(lines + [""], 1):
    if ln.lstrip().startswith("|"):
        c0 = ln.strip().strip("|").split("|")[0].strip(" *`")
        blk.append((i, c0))
    elif blk:
        _flush(); blk = []

for i, ln in enumerate(lines, 1):
    # (1) 变量存在
    for tok in set(re.findall(r"(?<![-\w])([A-Z]{2}[A-Z0-9]{2,6})(?![\w])", ln)):
        if tok[:2] in prefixes and tok not in kbvars and tok not in codes and tok not in words:
            rep("VAR_NOT_IN_KB", i, tok)
        elif tok[:2] in prefixes and tok not in kbvars and tok not in codes and re.search(r"\b" + tok + r"\b", ln) and tok[:2] + "SEQ" in kbvars and tok not in words:
            pass
    for g in set(re.findall(r"--[A-Z][A-Z0-9]{1,7}\b", ln)):
        if g not in generic:
            rep("GENERIC_NOT_IN_KB", i, g)
    # (2) 域名
    for code, name in re.findall(r"\b([A-Z]{2})\**\s*\(([A-Z][A-Za-z][^()]{2,60})\)", ln) + \
            [(c, n) for n, c in re.findall(r"([A-Z][A-Za-z][A-Za-z /,&-]{2,60}?)\**\s*\(\**([A-Z]{2})\**\)", ln)]:
        if code in dom_name:
            kn = dom_name[code].lower(); nn = name.strip().strip("*").lower()
            if nn not in kn and kn not in nn:
                rep("DOMAIN_NAME", i, f"{code}: 04='{name.strip()}' KB='{dom_name[code]}'")
    # (3) Core: a) 表格行 (首格为变量, 某格为 Req/Exp/Perm); b) "- Req/Exp/Perm ...: A, B(Perm)" 列表; c) VAR (X) / VAR Core=X
    claims = []
    cells = [c.strip(" *`") for c in ln.strip().strip("|").split("|")] if ln.lstrip().startswith("|") else []
    if cells and re.fullmatch(r"[A-Z][A-Z0-9]{2,7}", cells[0]):
        for c in cells[1:]:
            if c in ("Req", "Exp", "Perm"): claims.append((cells[0], c))
    m = re.match(r"^\s*- \**(Req|Exp|Perm)\b[^:]*:\s*(.*)$", ln)
    if m:
        for tok in re.split(r",\s*", m.group(2)):
            v = re.match(r"\**([A-Z][A-Z0-9]{2,7})\**(?:\((Req|Exp|Perm)\))?", tok.strip())
            if v: claims.append((v.group(1), v.group(2) or m.group(1)))
    claims += re.findall(r"\b([A-Z][A-Z0-9]{3,7})\b\**\s*\((Req|Exp|Perm)\b", ln)
    claims += re.findall(r"\b([A-Z][A-Z0-9]{3,7})\b[^|\n]{0,30}?Core\s*[=:]\s*\**(Req|Exp|Perm)", ln)
    claims += re.findall(r"^\s*- \*\*([A-Z][A-Z0-9]{3,7})\*\*[^\n|]*?Core\s*[=:]\s*\**(Req|Exp|Perm)", ln)
    for var, cl in set(claims):
        kc = core.get(var, {})
        d = tbl_dom.get(i)
        own = kc.get(d) if d in kc else (kc.get(var[:2]) if var[:2] in kc else None)
        vals = {own} if own else set(kc.values())
        if vals and cl not in vals:
            rep("CORE", i, f"{var}: 04={cl} KB={sorted(vals)}")
    # (4) 计数
    if re.search(r"\d+\s*(个域|域|domains?|个变量|variables|codelists?|个 codelist|条)", ln):
        rep("COUNT", i, "review")

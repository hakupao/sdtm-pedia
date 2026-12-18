#!/usr/bin/env python3
"""S3 Gemini 04 (手写) 对照检查: 可机械核对的事实 vs 旧 KB (v1.4) / 新 KB (kb-2026.11.28).
(a) §1.26 Core 对照表: 每个变量的 Core 归类; (b) 全文 `VAR ... Core=X` / `(Req|Exp|Perm)` 断言; (c) C-code 是否在 KB 中存在.
分类: OK / 旧已不符 (v1.4 前就错, 非补修引起) / 补修后新不符 (重点).
用法: python3 check_gemini04.py <04.md> <old-kb> <new-kb>
"""
import re, sys
from pathlib import Path

F, OLD, NEW = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
text = F.read_text()

def cores(kb):
    d = {}
    for sp in (kb / "domains").glob("*/spec.md"):
        for m in re.finditer(r"^### ([A-Z][A-Z0-9]+)\s*\n(.*?)(?=^### |\Z)", sp.read_text(), re.M | re.S):
            c = re.search(r"\*\*Core:\*\*\s*(\w+)", m.group(2))
            if c: d.setdefault(m.group(1), {})[sp.parent.name] = c.group(1)
    return d

def ccodes(kb):
    return set(re.findall(r"\bC\d{5,6}\b", "\n".join(p.read_text() for p in kb.rglob("*.md"))))

co, cn = cores(OLD), cores(NEW)
rows = []
sec = text[text.index("### §1.26"):text.index("## §2.")]
dom = None
for ln in sec.splitlines():
    m = re.match(r"^#### ([A-Z]{2}) 域", ln)
    if m: dom = m.group(1); continue
    m = re.match(r"^- (Req|Exp|Perm)\b[^:]*:\s*(.*)$", ln)
    if not (m and dom): continue
    claim = m.group(1)
    for tok in re.split(r",\s*", m.group(2)):
        v = re.match(r"\**([A-Z][A-Z0-9]{2,})\**(?:\((\w+)\))?", tok.strip())
        if not v: continue
        var, override = v.group(1), v.group(2)
        cl = override or claim
        o, n = co.get(var, {}).get(dom), cn.get(var, {}).get(dom)
        if n is None and o is None: st = "KB 无此变量"
        elif n == cl: st = "OK"
        elif o != cl and o == n: st = "旧已不符"
        else: st = "补修后新不符"
        rows.append((dom, var, cl, o, n, st))

print("## (a) §1.26 Core 对照表\n")
print("| 状态 | 条数 |\n|---|---|")
for s in ["OK", "旧已不符", "补修后新不符", "KB 无此变量"]:
    print(f"| {s} | {sum(1 for r in rows if r[5] == s)} |")
print("\n| 域 | 变量 | 04 写 | v1.4 KB | 当前 KB | 状态 |\n|---|---|---|---|---|---|")
for r in rows:
    if r[5] != "OK": print("| " + " | ".join(str(x) for x in r) + " |")

print("\n## (b) 全文 `VAR ... Core=X` 断言\n")
n_ok = 0
for m in re.finditer(r"\b([A-Z][A-Z0-9]{3,7})\b[^\n|]{0,40}?Core\s*[=:]\s*\**(Req|Exp|Perm)", text):
    var, cl = m.group(1), m.group(2)
    o = set(co.get(var, {}).values()); n = set(cn.get(var, {}).values())
    if not n: continue
    if cl in n: n_ok += 1; continue
    st = "旧已不符" if cl not in o and o == n else "补修后新不符"
    print(f"- {var} 写 {cl}; v1.4 KB {sorted(o)}; 当前 KB {sorted(n)} → {st}")
print(f"\n其余 {n_ok} 条与当前 KB 一致。")

print("\n## (c) C-code\n")
cs = sorted(set(re.findall(r"\bC\d{5,6}\b", text)))
ko, kn = ccodes(OLD), ccodes(NEW)
miss_new = [c for c in cs if c not in kn]
print(f"04 中 C-code {len(cs)} 个; 不在当前 KB: {miss_new or '无'}; 其中 v1.4 KB 有而当前没有: {[c for c in miss_new if c in ko] or '无'}")

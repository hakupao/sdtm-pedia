#!/usr/bin/env python3
"""S2 防静默丢失检查. 输出 markdown 到 stdout.

A. 原样合并段全量比对: 产物里每个 `<!-- source: X -->` 段 vs 仓库 knowledge_base/X (当前 = kb-2026.11.28).
   EXACT = 去首尾空白后逐字相同; NORM = 连续空行压成一行后相同; DIFF = 其他 (压缩/改写类文件属预期).
B. 来源集合: 新旧产物引用的 KB 路径集合必须相同 (每个平台).
C. 有损/抽取类文件逐域条目数 (新产物 vs 新 KB, 旧产物 vs 旧 KB): 覆盖率下降的域列出.
用法: python3 integrity.py <old-sandbox> <new-sandbox> <repo-root>
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

OLD, NEW, REPO = map(Path, sys.argv[1:4])
SRC_RE = re.compile(r"^(?:<!-- source: (\S+?) -->|## Source: `(\S+?)`)\s*$", re.M)
# 预期原样合并的文件 (其余按压缩/抽取类处理)
VERBATIM = {
    "chatgpt": "*",
    "gemini": "*",
    "notebooklm": [f"{i:02d}_" for i in range(1, 42) if i not in (2,)],
    "claude": ["00_", "02_", "03_"],
}


def segments(text):
    """[(src, body)] by `<!-- source -->` markers."""
    ms = list(SRC_RE.finditer(text))
    out = []
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        src = m.group(1) or "knowledge_base/" + m.group(2)   # NotebookLM 用 `## Source: \`domains/..\``
        body = re.sub(r"\n-{3,}\s*$", "", text[m.end():end].rstrip())   # 段间分隔线 `---` 不算内容
        out.append((src, body))
    return out


def norm(s):
    return re.sub(r"\n\s*\n+", "\n\n", s.strip())


def kb_path(root, src):
    src = src.split("#")[0]
    return root / src if src.startswith("knowledge_base/") else None


def is_verbatim(plat, name):
    v = VERBATIM[plat]
    return v == "*" or any(name.startswith(p) for p in v)


print("## A. 原样合并段 vs kb-2026.11.28 (全量)\n")
print("| 平台 | 文件数 | 段数 | EXACT | NORM | DIFF | 无对应 KB 文件 |")
print("|---|---|---|---|---|---|---|")
diff_list = []
for plat in ["chatgpt", "gemini", "notebooklm", "claude"]:
    files = sorted((NEW / "out" / plat).glob("*.md"))
    nf = ns = ex = nm = df = miss = 0
    for f in files:
        if not is_verbatim(plat, f.name):
            continue
        nf += 1
        for src, body in segments(f.read_text(encoding="utf-8")):
            p = kb_path(REPO, src)
            ns += 1
            if p is None or not p.exists():
                miss += 1
                diff_list.append(f"{plat}/{f.name}: 来源 `{src}` 不是 KB 文件")
                continue
            kb = p.read_text(encoding="utf-8")
            if body.strip() == kb.strip():
                ex += 1
            elif norm(body) == norm(kb):
                nm += 1
            else:
                df += 1
                diff_list.append(f"{plat}/{f.name}: `{src}` 与 KB 不同")
    print(f"| {plat} | {nf} | {ns} | {ex} | {nm} | {df} | {miss} |")
print()
if diff_list:
    print("不一致段:\n")
    for d in diff_list[:60]:
        print(f"- {d}")
    print()

print("## B. 来源集合 (新旧产物引用的 KB 路径)\n")
for plat in ["chatgpt", "gemini", "notebooklm", "claude"]:
    def srcs(root):
        s = set()
        for f in (root / "out" / plat).glob("*.md"):
            s |= {src for src, _ in segments(f.read_text(encoding="utf-8"))}
        return s
    o, n = srcs(OLD), srcs(NEW)
    print(f"- {plat}: 旧 {len(o)} / 新 {len(n)}; 仅旧 {sorted(o - n) or '无'}; 仅新 {sorted(n - o) or '无'}")
print()


# ---- C. 逐域条目数 ----
def kb_counts(kbroot):
    d = {}
    for dom_dir in sorted((kbroot / "domains").iterdir()):
        dom = dom_dir.name
        ex = dom_dir / "examples.md"
        sp = dom_dir / "spec.md"
        asm = dom_dir / "assumptions.md"
        d[dom] = {
            "examples": len(set(re.findall(r"^#{2,4}\s+Example\s+(\d+)", ex.read_text(), re.M))) if ex.exists() else 0,
            "vars": len(re.findall(r"^### [A-Z][A-Z0-9_]*\s*$", sp.read_text(), re.M)) if sp.exists() else 0,
            "asm_top": len(re.findall(r"^\d+\.\s", asm.read_text(), re.M)) if asm.exists() else 0,
        }
    return d


def out_counts(root):
    c = defaultdict(dict)
    cl = root / "out" / "claude"
    for src, body in segments((cl / "05_mega_spec.md").read_text()):
        dom = src.split("/")[2]
        c[dom]["05_vars"] = len(re.findall(r"^\| \d+ \| ", body, re.M))
    for src, body in segments((cl / "06_assumptions.md").read_text()):
        dom = src.split("/")[2]
        c[dom]["06_top"] = len(re.findall(r"^\d+\.\s", body, re.M))
    for src, body in segments((cl / "07_examples_catalog.md").read_text()):
        dom = src.split("/")[2]
        c[dom]["07_ex"] = len(re.findall(r"^- Example \d+", body, re.M))
    for fn in ("09_examples_data_high.md", "10_examples_data_others.md"):
        for src, body in segments((cl / fn).read_text()):
            dom = src.split("/")[2]
            c[dom]["09/10_ex"] = len(set(re.findall(r"Example\s+(\d+)", body)))
    v4 = (cl / "04_variable_index.md").read_text()
    for m in re.finditer(r"^### ([A-Z]+)\n(.*)$", v4, re.M):
        c[m.group(1)]["04_vars"] = len(re.findall(r"[A-Z][A-Z0-9]+\(", m.group(2)))
    return c


ok, nk = kb_counts(OLD / "knowledge_base"), kb_counts(REPO / "knowledge_base")
oc, nc = out_counts(OLD), out_counts(NEW)
pairs = [("05_vars", "vars"), ("06_top", "asm_top"), ("07_ex", "examples"), ("09/10_ex", "examples"), ("04_vars", "vars")]
print("## C. Claude 压缩/抽取文件逐域条目数 (产物/KB)\n")
print("覆盖率 = 产物条目数 / KB 条目数. 只列「新覆盖率 < 旧覆盖率」或「新产物为 0 而 KB > 0」的域.\n")
print("| 指标 | 旧合计 产物/KB | 新合计 产物/KB | 覆盖下降的域 |")
print("|---|---|---|---|")
for oname, kname in pairs:
    tot_o = sum(oc[d].get(oname, 0) for d in ok); tko = sum(ok[d][kname] for d in ok)
    tot_n = sum(nc[d].get(oname, 0) for d in nk); tkn = sum(nk[d][kname] for d in nk)
    worse = []
    for d in nk:
        kn, ko = nk[d][kname], ok.get(d, {}).get(kname, 0)
        pn, po = nc[d].get(oname, 0), oc[d].get(oname, 0)
        rn = pn / kn if kn else 1
        ro = po / ko if ko else 1
        if (kn and pn == 0 and po) or rn + 1e-9 < ro:
            worse.append(f"{d} ({po}/{ko}→{pn}/{kn})")
    print(f"| {oname} | {tot_o}/{tko} | {tot_n}/{tkn} | {', '.join(worse) or '无'} |")

#!/usr/bin/env python3
"""Gemini 04 第五轮修订 (S10 attempt 5): 处理第四轮复核 (evidence/step_10_audit_r4.md) 的 DM §4.a 遗漏 L269.
在 fix_gemini04_r4.py 产物上运行.
用法: python3 fix_gemini04_r5.py <04.md> <edits.md>
"""
import sys
from pathlib import Path

F, LOG = Path(sys.argv[1]), Path(sys.argv[2])
s = s0 = F.read_text()
FA = "Findings About Events or Interventions"

# (复核编号, 类别, 原文, 新文, KB 出处)
E = [
("L269", "规则", "ARMCD=\"A\", ACTARMCD=\"B\" (或者 ACTARMCD 填特殊值, ACTARMUD 填自由文本) |",
 "ARMCD=\"A\", ACTARMCD=\"B\" (ACTARMCD 必须是 TA 中的 ARMCD; 实际治疗不对应任何 Arm 时 ACTARMCD / ACTARM 留空, ARMNRS=\"UNPLANNED TREATMENT\", ACTARMUD 填说明) |",
 "domains/DM/spec.md §ACTARMCD (must be a value of ARMCD in the Trial Arms dataset); DM/assumptions.md:22,24 (4.a.ii, 4.a.iv); SE/examples.md:82"),
]

rows = []
for n, (ref, cat, old, new, src) in enumerate(E, 202):
    c = s.count(old)
    assert c == 1, f"#{n} ({ref}) 原文出现 {c} 次: {old[:60]!r}"
    line = s0[:s0.index(old)].count("\n") + 1  # 行号按本轮输入 (未改动前) 计
    s = s.replace(old, new)
    rows.append((n, ref, cat, line, old, new, src))
F.write_text(s)

def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
out = ["", "## 第五轮 (S10 attempt 5): 第四轮复核 DM §4.a 遗漏 L269", "",
       "行号为第四轮修订后 (attempt 4 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r4.md`.", "",
       "| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|---|"]
out += [f"| {n} | {r} | {c} | L{l} | {cell(o)} | {cell(w)} | {cell(k)} |" for n, r, c, l, o, w, k in rows]
LOG.write_text(LOG.read_text().rstrip("\n") + "\n" + "\n".join(out) + "\n")
print(f"applied {len(rows)} round-5 edits")

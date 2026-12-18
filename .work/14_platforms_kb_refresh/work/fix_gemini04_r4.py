#!/usr/bin/env python3
"""Gemini 04 第四轮修订 (S10 attempt 4): 处理第三轮复核 (evidence/step_10_audit_r3.md) 的 PARTLY #150、遗漏 L295、不计分 2 项.
在 fix_gemini04_r3.py 产物上运行.
用法: python3 fix_gemini04_r4.py <04.md> <edits.md>
"""
import sys
from pathlib import Path

F, LOG = Path(sys.argv[1]), Path(sys.argv[2])
s = s0 = F.read_text()
FA = "Findings About Events or Interventions"

# (复核编号, 类别, 原文, 新文, KB 出处)
E = [
("#150", "域用法", "独立 Findings 域 (Urinary System Findings, 非 LB), 承载尿检 (urinalysis) 项 + 其他泌尿系统 findings.",
 "独立 Findings 域 (Urinary System Findings, 非 LB), 承载泌尿系统的 findings.", "domains/UR/assumptions.md:5; LB/assumptions.md:56"),
("L295", "指针 / 规则", "当受试者换组 / 未治 / UNPLANNED TREATMENT 时 ACTARMCD ≠ ARMCD, 正合 assumption §4.a.iii (ARMNRS 不必填, 因 ARMCD≠ACTARMCD 已自解释).",
 "受试者换组时 ACTARMCD ≠ ARMCD, ARMNRS 不填 (§4.a.iii: 两者不同已足以说明); 分配后未治疗时 ACTARMCD / ACTARM 为空, ARMNRS 必填 (§4.a.ii, KB 示例 \"ASSIGNED, NOT TREATED\"); 接受了计划外治疗时 ARMNRS=\"UNPLANNED TREATMENT\" 并填 ACTARMUD (§4.a.iv).",
 "domains/DM/assumptions.md:22-24 (4.a.ii-iv); DM/examples.md:28,38"),
("不计分", "Core", "- Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC, DTHFL, RACE,",
 "- Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, RFXENDTC, DTHDTC, DTHFL, RACE,", "domains/DM/spec.md RFXENDTC Core=Exp"),
("不计分", "Core", "- Exp: PCORRES, PCORRESU, PCSTRESC, PCSTRESN, PCSTRESU, PCLLOQ, PCNAM, PCSPEC",
 "- Exp: PCORRES, PCORRESU, PCSTRESC, PCSTRESN, PCSTRESU, PCLLOQ, PCNAM, PCSPEC, VISITNUM, PCDTC", "domains/PC/spec.md VISITNUM / PCDTC Core=Exp"),
]

rows = []
for n, (ref, cat, old, new, src) in enumerate(E, 198):
    c = s.count(old)
    assert c == 1, f"#{n} ({ref}) 原文出现 {c} 次: {old[:60]!r}"
    line = s0[:s0.index(old)].count("\n") + 1  # 行号按本轮输入 (未改动前) 计
    s = s.replace(old, new)
    rows.append((n, ref, cat, line, old, new, src))
F.write_text(s)

def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
out = ["", "## 第四轮 (S10 attempt 4): 第三轮复核 PARTLY #150 / 遗漏 L295 / 不计分 2 项", "",
       "行号为第三轮修订后 (attempt 3 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r3.md`.", "",
       "| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|---|"]
out += [f"| {n} | {r} | {c} | L{l} | {cell(o)} | {cell(w)} | {cell(k)} |" for n, r, c, l, o, w, k in rows]
LOG.write_text(LOG.read_text().rstrip("\n") + "\n" + "\n".join(out) + "\n")
print(f"applied {len(rows)} round-4 edits")

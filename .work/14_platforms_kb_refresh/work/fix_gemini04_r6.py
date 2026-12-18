#!/usr/bin/env python3
"""Gemini 04 第六轮修订 (S10 收尾): 第五轮复核 PASS 后, 处理其全文通读列出的 5 处口径外矛盾 (evidence/step_10_audit_r5.md).
在 fix_gemini04_r5.py 产物上运行.
用法: python3 fix_gemini04_r6.py <04.md> <edits.md>
"""
import sys
from pathlib import Path

F, LOG = Path(sys.argv[1]), Path(sys.argv[2])
s = s0 = F.read_text()
FA = "Findings About Events or Interventions"

# (复核编号, 类别, 原文, 新文, KB 出处)
E = [
("r5-L353", "变量用法", "MHTERM 必须是诊断术语 (MedDRA PT), CMTRT 必须是药物名.",
 "MHTERM 填病史原文 (如 \"高血压\"), 用字典编码后的 PT 放 MHDECOD; CMTRT 填药物名.",
 "domains/MH/assumptions.md:18 (2.a MHTERM verbatim), :20 (2.c MHDECOD)"),
("r5-L751", "CT", "如 C66742 No Yes Response 只许 \"Y\"/\"N\".",
 "如 C66742 No Yes Response (Extensible: No; 共 N / NA / U / Y 4 个值, 个别变量再收窄, 如 AESER 只用 \"Y\" / \"N\").",
 "terminology/core/general_part4.md:5-7 (C66742 Extensible: No, 4 terms); AE/spec.md §AESER (Valid values are Y and N)"),
("r5-L752", "CT", "如 C66767 Action Taken with Study Treatment 多数是 extensible.",
 "如 C71620 Unit、C66726 Pharmaceutical Dosage Form (均为 Extensible: Yes); 注意 C66767 Action Taken with Study Treatment 是 Extensible: No.",
 "terminology/core/general_part5.md:5-7 (C71620 Yes); interventions.md:122-124 (C66726 Yes); ae.md:5-7 (C66767 No)"),
("r5-L1151", "Core / 用法", "- AEDECOD 必须是 MedDRA PT (Preferred Term).\n- AELLT (Lowest Level Term) 可选, 但记录原始最低层级.",
 "- AEDECOD (Req) 是字典 PT, 字典通常用 MedDRA; 字典名和版本写在 Define-XML.\n- AELLT (Lowest Level Term) 为 Exp (MedDRA 编码时应提供).",
 "domains/AE/assumptions.md:30 (2.c such as MedDRA); AE/spec.md §AELLT Core=Exp"),
("r5-L2343", "Core / 用法", "- DS.DSDECOD=\"DEATH\" → DM.DTHDTC 必填 + DM.DTHFL=\"Y\"",
 "- DS.DSDECOD=\"DEATH\" → DM.DTHFL=\"Y\" (死亡日期未知也要填); 已知日期时填 DM.DTHDTC",
 "domains/DM/spec.md §DTHFL (Should be populated even when the death date is unknown)"),
]

rows = []
for n, (ref, cat, old, new, src) in enumerate(E, 203):
    c = s.count(old)
    assert c == 1, f"#{n} ({ref}) 原文出现 {c} 次: {old[:60]!r}"
    line = s0[:s0.index(old)].count("\n") + 1  # 行号按本轮输入 (未改动前) 计
    s = s.replace(old, new)
    rows.append((n, ref, cat, line, old, new, src))
F.write_text(s)

def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
out = ["", "## 第六轮 (S10 收尾): 第五轮复核全文通读的 5 处口径外矛盾", "",
       "行号为第五轮修订后 (attempt 5 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r5.md`.", "",
       "| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|---|"]
out += [f"| {n} | {r} | {c} | L{l} | {cell(o)} | {cell(w)} | {cell(k)} |" for n, r, c, l, o, w, k in rows]
LOG.write_text(LOG.read_text().rstrip("\n") + "\n" + "\n".join(out) + "\n")
print(f"applied {len(rows)} round-6 edits")

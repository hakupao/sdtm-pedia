# -*- coding: utf-8 -*-
"""指令文件第二轮一致性修订: 处理 evidence/step_10_audit_r7.md B 部分的 2 处计数遗漏 + 4 处 5 类外矛盾. 断言原文恰好 1 次.
在 fix_instructions_r2.py 之后运行. 用法 (仓库根): python3 .work/14_platforms_kb_refresh/work/fix_instructions_r3.py <清单.md (追加)>"""
import sys

S = 'releases/v1.6/self_deploy/'
MISS = "ARM, ARMCD, ELEMENT, EPOCH, IDVAR, MIDS, NHOID, TAETORD, VISIT, VISITNUM"
E = [
    ('notebooklm/instructions.md', "— 176 independent Req variables, Q1 red line anchor",
     f"— 2026-04 audit listing 176 Req variable names; it omits 10 names that are Req only in TA / TE / TV / SV / SM / OI / RELREC ({MISS}), so check those in the spec buckets",
     "domains/*/spec.md (Core=Req 的不同变量名共 186 个; 缺的 10 个只在 TA/TE/TV/SV/SM/OI/RELREC 中为 Req)"),
    ('notebooklm/instructions.md', "Req-variable coverage = 176/176 (∅ gap)",
     "bucket 42 lists 176 of the 186 Req variable names", "同上"),
    ('notebooklm/instructions.md', "- `STUDYID` → all 64 domains, Core=Req.", "- `STUDYID` → all 63 domains, Core=Req.",
     "domains/*/spec.md (63 个 spec, STUDYID 均为 Req)"),
    ('notebooklm/instructions.md', "Day 1 = first dose day; no Day 0;", "Day 1 = the date of RFSTDTC; no Day 0;",
     "chapters/ch04 §4.4.4 (RFSTDTC is designated as study day 1)"),
    ('notebooklm/instructions.md', "— never `H/L/N`. (C66769). Source: `34_ct_lb.md`.",
     "— never `H/L/N`. (C78736). Source: `33_ct_general.md`.",
     "domains/LB/spec.md §LBNRIND (NRIND) C78736; notebooklm/uploads/33_ct_general.md 收录 C78736"),
    ('gemini/sdtm-pedia/SKILL.md', "- ARMCD null assignment (observational / RWD / screen failure / unplanned): ARMCD → null;",
     "- ARMCD null assignment (observational / RWD / screen failure / not assigned): ARMCD → null;",
     "domains/DM/assumptions.md:21-24 (计划外治疗时为空的是 ACTARMCD / ACTARM, ARMNRS=UNPLANNED TREATMENT)"),
    ('claude/system_prompt.md', "6 large MedDRA codelists ≥500 terms e.g. C65047/C67154 are stub-only",
     "6 large codelists ≥500 terms e.g. C65047 Laboratory Test Code / C67154 Laboratory Test Name are stub-only",
     "terminology (C65047 Laboratory Test Code, C67154 Laboratory Test Name)"),
    ('claude/system_prompt.md', "Six large MedDRA codelists (≥500 terms, e.g. C65047/C67154 with 2,536 terms each)",
     "Six large codelists (≥500 terms, e.g. C65047 Laboratory Test Code / C67154 Laboratory Test Name with 2,536 terms each)",
     "同上"),
]
rows = []
for f, a, b, src in E:
    s = open(S + f, encoding='utf-8').read()
    assert s.count(a) == 1, (f, a[:50])
    line = s[:s.index(a)].count('\n') + 1
    open(S + f, 'w', encoding='utf-8').write(s.replace(a, b))
    rows.append((f, line, a, b, src))

def cell(x): return x.replace('|', '\\|')
out = ['', '## 第二轮 (`work/fix_instructions_r3.py`): `step_10_audit_r7.md` B 部分', '',
       '| # | 文件 (self_deploy/) | 行 | 原文 | 新文 | KB 出处 |', '|---|---|---|---|---|---|']
out += [f'| I{i} | `{f}` | L{l} | {cell(a)} | {cell(b)} | {cell(k)} |' for i, (f, l, a, b, k) in enumerate(rows, 8)]
p = sys.argv[1]
open(p, 'w', encoding='utf-8').write(open(p, encoding='utf-8').read().rstrip('\n') + '\n' + '\n'.join(out) + '\n')
print(f'applied {len(rows)} instruction edits')

# -*- coding: utf-8 -*-
"""指令文件第三轮: 处理 evidence/step_10_audit_r8.md 的 3 个判断项 (VISITNUM Core, BSTEST CT, XPT v5 label 长度). 断言原文恰好 1 次.
在 fix_instructions_r3.py 之后运行. 用法 (仓库根): python3 .work/14_platforms_kb_refresh/work/fix_instructions_r4.py <清单.md (追加)>"""
import sys

S = 'releases/v1.6/self_deploy/'
MISS = "ARM, ARMCD, ELEMENT, EPOCH, IDVAR, MIDS, NHOID, TAETORD, VISIT, VISITNUM"
E = [
    ('notebooklm/instructions.md', "- Timing variables (`EPOCH`, `VISIT`, `VISITNUM`, `VISITDY`, `TAETORD`) are mostly `Perm` / `Perm*`.",
     "- Timing variables `EPOCH`, `VISIT`, `VISITDY`, `TAETORD` are mostly `Perm` / `Perm*`; `VISITNUM` is `Exp` in most domains (29 of 36 specs that carry it).",
     "domains/*/spec.md §VISITNUM: Exp 29 / Perm 5 / Req 2"),
    ('gemini/sdtm-pedia/SKILL.md', "BSTESTCD/BSTEST Req (CT=C124300)", "BSTESTCD/BSTEST Req (CT: BSTESTCD C124300, BSTEST C124299)",
     "domains/BS/spec.md (BSTESTCD) C124300, (BSTEST) C124299"),
    ('gemini/sdtm-pedia/SKILL.md', "BSTESTCD / BSTEST (Req, CT=C124300)", "BSTESTCD / BSTEST (Req, CT=C124300 / C124299)", "同上"),
    ('gemini/sdtm-pedia/SKILL.md', "8-char variable name / 200-char label /", "8-char variable name / 40-char label /",
     "chapters/ch04_general_assumptions.md:256 (labels, up to 40 characters)"),
]
rows = []
for f, a, b, src in E:
    s = open(S + f, encoding='utf-8').read()
    assert s.count(a) == 1, (f, a[:50])
    line = s[:s.index(a)].count('\n') + 1
    open(S + f, 'w', encoding='utf-8').write(s.replace(a, b))
    rows.append((f, line, a, b, src))

def cell(x): return x.replace('|', '\\|')
out = ['', '## 第三轮 (`work/fix_instructions_r4.py`): `step_10_audit_r8.md` 判断项', '',
       '| # | 文件 (self_deploy/) | 行 | 原文 | 新文 | KB 出处 |', '|---|---|---|---|---|---|']
out += [f'| I{i} | `{f}` | L{l} | {cell(a)} | {cell(b)} | {cell(k)} |' for i, (f, l, a, b, k) in enumerate(rows, 16)]
p = sys.argv[1]
open(p, 'w', encoding='utf-8').write(open(p, encoding='utf-8').read().rstrip('\n') + '\n' + '\n'.join(out) + '\n')
print(f'applied {len(rows)} instruction edits')

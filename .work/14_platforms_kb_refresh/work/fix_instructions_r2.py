# -*- coding: utf-8 -*-
"""指令文件与 KB / 修订后 04 的一致性修订 (S10 收尾, advisor 建议的定向检查发现). 每处断言原文恰好 1 次.
用法 (仓库根): python3 .work/14_platforms_kb_refresh/work/fix_instructions_r2.py <清单输出.md>"""
import sys

S = 'releases/v1.6/self_deploy/'
AE_EXP = "AELLT / AELLTCD / AEPTCD / AEHLT / AEHLTCD / AEHLGT / AEHLGTCD / AEBODSYS / AEBDSYCD / AESOC / AESOCCD / AESER / AEACN / AEREL / AESTDTC / AEENDTC"
E = [
    ('gemini/sdtm-pedia/SKILL.md',
     "- Exp (~10): AESER / AEREL / AEACN / AELLT / AELLTCD / AEPTCD / AEHLT / AEHLTCD / AEHLGT / AEHLGTCD",
     "- Exp (16): " + AE_EXP, "domains/AE/spec.md (Core=Exp 恰 16 个)"),
    ('gemini/sdtm-pedia/SKILL.md',
     "/ AEOUT / AEACNOTH / all timing variables",
     "/ AEOUT / AEACNOTH / timing variables other than AESTDTC and AEENDTC", "domains/AE/spec.md §AESTDTC, §AEENDTC Core=Exp"),
    ('gemini/sdtm-pedia/SKILL.md',
     "6 Req / ~10 Exp / all other Qualifiers Perm.", "6 Req / 16 Exp / all other Qualifiers Perm.", "domains/AE/spec.md"),
    ('gemini/sdtm-pedia/SKILL.md',
     "- ARMCD / ARM (planned group): Core=Req", "- ARMCD / ARM (planned group): Core=Exp (not Req!)",
     "domains/DM/spec.md §ARMCD, §ARM Core=Exp"),
    ('gemini/sdtm-pedia/SKILL.md',
     "| RELREC scope = subject-level record links only |",
     "| RELREC relates records (RELTYPE empty) or whole datasets (USUBJID / IDVARVAL empty, RELTYPE ONE / MANY) |",
     "chapters/ch08 §8.2.2, §8.3.1; domains/RELREC/spec.md §RELTYPE"),
    ('chatgpt/system_prompt.md',
     "`AE.AEDECOD (Role: Topic, Core: Req)`", "`AE.AEDECOD (Role: Synonym Qualifier, Core: Req)`",
     "domains/AE/spec.md §AEDECOD Role=Synonym Qualifier"),
    ('claude/system_prompt.md',
     "`AE.AEDECOD (Role: Topic, Core: Req)`", "`AE.AEDECOD (Role: Synonym Qualifier, Core: Req)`",
     "domains/AE/spec.md §AEDECOD Role=Synonym Qualifier"),
]
rows = []
for f, a, b, src in E:
    s = open(S + f, encoding='utf-8').read()
    assert s.count(a) == 1, (f, a[:50])
    line = s[:s.index(a)].count('\n') + 1
    open(S + f, 'w', encoding='utf-8').write(s.replace(a, b))
    rows.append((f, line, a, b, src))

def cell(x): return x.replace('|', '\\|')
out = ['# 指令文件一致性修订 (S10 收尾)', '',
       '> 起因: advisor 建议对指令做定向检查 (与修订后 04 / KB 矛盾的锚点). 脚本 `work/fix_instructions_r2.py`.', '',
       '| # | 文件 (self_deploy/) | 行 | 原文 | 新文 | KB 出处 |', '|---|---|---|---|---|---|']
out += [f'| I{i} | `{f}` | L{l} | {cell(a)} | {cell(b)} | {cell(k)} |' for i, (f, l, a, b, k) in enumerate(rows, 1)]
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f'applied {len(rows)} instruction edits')

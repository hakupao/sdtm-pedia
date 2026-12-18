# Step 10 收尾复核 (r9): 指令文件第三轮修订 I16-I19

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28`.

## 0. 总判定: **PASS**

I16-I19: CORRECT 4 / WRONG 0。新文没有引入新错误。`git diff` 中与本轮相关的 hunk 与清单一一对应。

## 1. 逐条复核

| # | 文件:行 | 判定 | KB 出处 / 核对 |
|---|---|---|---|
| I16 | notebooklm/instructions.md:97 | CORRECT | domains/*/spec.md Core 统计: VISITNUM 出现在 36 个 spec 中，Exp 29 / Perm 5 / Req 2，"29 of 36" 准确。其余四个变量确实多为 Perm: EPOCH Perm 43 / Req 1 (TA); VISIT Perm 35 / Req 1 (TV); VISITDY 36 个全是 Perm; TAETORD Perm 42 / Req 1 (TA)。原文的 `Perm*` 星号 (表示个别域为 Req) 保留，表述成立 |
| I17 | gemini/sdtm-pedia/SKILL.md:104 | CORRECT | BS/spec.md: BSTESTCD (BSTESTCD) C124300; BSTEST (BSTEST) C124299 |
| I18 | gemini/sdtm-pedia/SKILL.md:141 | CORRECT | 同上; "C124300 / C124299" 与 "BSTESTCD / BSTEST" 顺序对应 |
| I19 | gemini/sdtm-pedia/SKILL.md:113 | CORRECT | ch04:256 "Variable descriptive names (labels), up to 40 characters"。XPT v5 的格式规格不在 KB 内，但 40 字符与 KB 一致 |

## 2. 可复跑命令 (仓库根目录)

```bash
S=releases/v1.6/self_deploy
git diff -U0 -- $S/notebooklm/instructions.md $S/gemini/sdtm-pedia/SKILL.md | grep -E '^[-+]' | grep -E 'VISITNUM|BSTEST|XPT'
python3 - <<'PY'
import re,glob
from collections import Counter
T={}
for f in glob.glob('knowledge_base/domains/*/spec.md'):
    v=None
    for l in open(f):
        m=re.match(r'### (\S+)',l); v=m.group(1) if m else v
        m=re.match(r'- \*\*Core:\*\* (\S+)',l)
        if m and v in('EPOCH','VISIT','VISITNUM','VISITDY','TAETORD'): T.setdefault(v,Counter())[m.group(1)]+=1
print(T)
PY
grep -A8 '^### BSTEST' knowledge_base/domains/BS/spec.md | grep Controlled
sed -n 256p knowledge_base/chapters/ch04_general_assumptions.md
```

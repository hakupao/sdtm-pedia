# Step 10 收尾复核 (r8): 指令文件第二轮修订 I8-I15

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28`.

## 0. 总判定: **PASS**

| 项 | 结果 |
|---|---|
| I8-I15 | CORRECT 8 / PARTLY 0 / WRONG 0 (`git diff` 的 hunk 与清单一一对应) |
| r7 列出的 2 处遗漏 + 4 处 5 类外问题 | 全部已处理 |
| bucket 42 的处理方式 (包内不改，只在指令里说明) | 可以接受，理由见 §2 |
| 四份指令全文复扫 (口径同 r7) | 5 类内遗漏 0; 5 类外矛盾 0; r7 的 3 个判断项未改 (不计分) |

## 1. 逐条复核

| # | 文件:行 | 判定 | KB 出处 |
|---|---|---|---|
| I8 | notebooklm:10 | CORRECT | domains/*/spec.md: 186 个不同 Req 变量名。漏掉的 10 个各自为 Req 的域: ARM / ARMCD / EPOCH / TAETORD → TA; ELEMENT → TE; VISIT → TV; VISITNUM → SV、TV; MIDS → SM; NHOID → OI; IDVAR → RELREC。与新文所列 "TA / TE / TV / SV / SM / OI / RELREC" 完全一致 |
| I9 | notebooklm:153 | CORRECT | 同 I8 (176 of 186) |
| I10 | notebooklm:100 | CORRECT | 63 个 spec 都有 STUDYID，且均为 Req |
| I11 | notebooklm:104 | CORRECT | ch04:877 "The subject reference start date (RFSTDTC) is designated as study day 1" |
| I12 | notebooklm:107 | CORRECT | LB/spec.md §LBNRIND (NRIND) C78736; uploads/33_ct_general.md:2181 收录 C78736 |
| I13 | SKILL:191 | CORRECT | DM/assumptions.md:21 (ARMCD 为空 → ARMNRS); DM/examples.md:36-37 (SCREEN FAILURE / NOT ASSIGNED)。删掉 "unplanned" 后，与 :22、:24 和 SE/examples.md:82 不再矛盾 |
| I14 / I15 | claude:36 / :143 | CORRECT | terminology/core/lb_part2.md (C65047 Laboratory Test Code)、lb_part3.md (C67154 Laboratory Test Name); 各 2536 个 term |

更正: 我在 r7 §3.1 写的漏缺域为 "TA/TE/TV/SUPPQUAL/SM/MS"，有误。IDVAR 在 RELREC 中为 Req (在 SUPPQUAL 中是 Exp)，NHOID 在 OI 中为 Req (不是 MS)。以 I8 的写法为准，这处更正不影响 r7 的判定。

## 2. bucket 42 的处理是否可接受

可以接受，理由:

- 指令只描述包里有什么，不再声称 "∅ gap"，所以事实错误已经消除。
- 新文点名了缺的 10 个变量名和它们所在的域，并要求到 spec bucket 里查。缺口对模型可见，可以操作。
- bucket 42 的包内说明 (`176 独立 Req 变量`、`✅ PASS — 零漏集`) 仍然与 KB 不符，属于发布包内容的遗留问题，不在本轮复核范围内。建议在 KNOWN_LIMITATIONS 中写一句，或下次重建上传包时一并修正。

## 3. 全文复扫 (口径同 r7)

- 针对 r7 的问题点 (176 / 64 / first dose / MedDRA / C66769 / unplanned) 全文 grep: 剩余命中都与 KB 一致。
  - "64 domain assumptions (incl. DI)" 有 3 处: SKILL:41、claude:25、chatgpt:25。KB 有 63 个 spec 加上只有 assumptions 的 DI，所以 64 正确。
  - notebooklm:108 AESEV C66769: 正确。
- 其余行在 r7 已逐行通读，本轮未改动。
- r7 §3.3 的三个判断项仍在 (不计分)，建议顺手修:
  - notebooklm:97: VISITNUM 多数为 Exp。
  - SKILL:104/141: BSTEST 的 codelist 是 C124299。
  - SKILL:113: XPT label 写成 200 字符，不在 KB 范围。

## 4. 可复跑命令 (仓库根目录)

```bash
S=releases/v1.6/self_deploy
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ
git diff -U0 -- $S/notebooklm $S/gemini/sdtm-pedia/SKILL.md $S/claude $S/chatgpt | grep -E '^[-+]' | grep -v '^+++\|^---'
python3 - <<'PY'
import re,glob
R={}
for f in glob.glob('knowledge_base/domains/*/spec.md'):
    d=f.split('/')[2]; v=None
    for l in open(f):
        m=re.match(r'### ([A-Z][A-Z0-9]+)\s*$',l); v=m.group(1) if m else v
        if l.startswith('- **Core:** Req') and v: R.setdefault(v,[]).append(d)
print(len(R)); [print(v,sorted(R[v])) for v in ['ARM','ARMCD','ELEMENT','EPOCH','IDVAR','MIDS','NHOID','TAETORD','VISIT','VISITNUM']]
PY
sed -n 877p knowledge_base/chapters/ch04_general_assumptions.md; grep -A8 '^### LBNRIND$' knowledge_base/domains/LB/spec.md | grep Controlled
grep -n 'C78736' $S/notebooklm/uploads/33_ct_general.md | head -1
grep -nE '\b(176|64|186|first dose|MedDRA|C66769|unplanned)\b' $S/notebooklm/instructions.md $S/gemini/sdtm-pedia/SKILL.md $S/claude/system_prompt.md $S/chatgpt/system_prompt.md
```

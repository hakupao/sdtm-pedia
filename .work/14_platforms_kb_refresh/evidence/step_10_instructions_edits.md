

## 第三轮 (`work/fix_instructions_r4.py`): `step_10_audit_r8.md` 判断项

| # | 文件 (self_deploy/) | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|
| I16 | `notebooklm/instructions.md` | L97 | - Timing variables (`EPOCH`, `VISIT`, `VISITNUM`, `VISITDY`, `TAETORD`) are mostly `Perm` / `Perm*`. | - Timing variables `EPOCH`, `VISIT`, `VISITDY`, `TAETORD` are mostly `Perm` / `Perm*`; `VISITNUM` is `Exp` in most domains (29 of 36 specs that carry it). | domains/*/spec.md §VISITNUM: Exp 29 / Perm 5 / Req 2 |
| I17 | `gemini/sdtm-pedia/SKILL.md` | L104 | BSTESTCD/BSTEST Req (CT=C124300) | BSTESTCD/BSTEST Req (CT: BSTESTCD C124300, BSTEST C124299) | domains/BS/spec.md (BSTESTCD) C124300, (BSTEST) C124299 |
| I18 | `gemini/sdtm-pedia/SKILL.md` | L141 | BSTESTCD / BSTEST (Req, CT=C124300) | BSTESTCD / BSTEST (Req, CT=C124300 / C124299) | 同上 |
| I19 | `gemini/sdtm-pedia/SKILL.md` | L113 | 8-char variable name / 200-char label / | 8-char variable name / 40-char label / | chapters/ch04_general_assumptions.md:256 (labels, up to 40 characters) |

# Step 10 — Gemini 04 第六轮修订 (#203-207) 独立复核

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28` (`git diff --quiet` 为真).

## 0. 总判定: **PASS**

| 项 | 结果 |
|---|---|
| 复现 (r1→r6 + cmp) | REPRO_OK; 第六轮 applied 5，diff 只涉及 L353 / L751-752 / L1151-1152 / L2343 |
| #203-207 | CORRECT 5 / PARTLY 0 / WRONG 0 |
| r5 口径全部脚本 | 输出与 r5 逐行相同; §8 issues=1 (DI); 取值命名 59 行 ok; DM §4.a 检索结果与 b5 完全相同; 文件仍为 2830 行 |

## 1. 逐条复核

| # | 行 | 判定 | KB 出处 | 有没有说过头 |
|---|---|---|---|---|
| 203 | L353 | CORRECT | MH/assumptions.md:18 (2.a MHTERM 为 verbatim)、:20 (2.c 字典 PT 放 MHDECOD) | 小措辞: KB 原文是 "If the sponsor codes …"，编码是有条件的; 新文 "用字典编码后的 PT 放 MHDECOD" 没有说必须编码，可接受 |
| 204 | L751 | CORRECT | terminology/core/general_part4.md:5-14 (C66742 Extensible: No; N/NA/U/Y); AE/spec.md §AESER Notes "Valid values are "Y" and "N"" | 无 |
| 205 | L752 | CORRECT | terminology/core/general_part5.md:5-7 (C71620 Unit, Extensible: Yes); interventions.md:122-124 (C66726, Extensible: Yes); ae.md:5-7 (C66767, Extensible: No) | 两个 Extensible: Yes 的例子都经 KB 核实 |
| 206 | L1151-1152 | CORRECT | AE/assumptions.md:30 (AEDECOD Req, "such as MedDRA", Define-XML 写字典名和版本); AE/spec.md §AEDECOD Notes; §AELLT Core=Exp; AE/assumptions.md:82 (第 12 条: AELLT 等只适用于 MedDRA 编码的提交，"not expected for non-MedDRA coding") | "AELLT 为 Exp (MedDRA 编码时应提供)" 与第 12 条一致，没有说过头。"字典通常用 MedDRA" 中的 "通常" 是 "such as" 的意译，属于轻度推断，可接受 |
| 207 | L2343 | CORRECT | DM/spec.md §DTHFL Notes ("Should be populated even when the death date is unknown"); §DTHDTC Exp | 无 |

## 2. 新问题检查

- Core / 命名 / 域名 / 计数 / 指针扫描、§8 全表、取值命名检查、DM §4.a 检索，输出均与 r5 相同。
- 规则关键词行从 111 减到 108，减少的正是 #203、#206、#207 删掉的 "必须/必填"。
- 5 处修改中的 Core 值 (AEDECOD Req、AELLT Exp) 与 KB 一致。
- 未引入新问题。

## 3. 可复跑命令 (仓库根目录)

```bash
G=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md; W=.work/14_platforms_kb_refresh
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ
git show HEAD:$G > /tmp/a.md && python3 -B $W/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md \
 && for r in r2 r3 r4 r5; do python3 -B $W/work/fix_gemini04_$r.py /tmp/a.md /tmp/e.md; done && cp /tmp/a.md /tmp/b5.md \
 && python3 -B $W/work/fix_gemini04_r6.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md $G && echo REPRO_OK
diff /tmp/b5.md $G
sed -n 5,7p knowledge_base/terminology/core/general_part5.md; sed -n 122,124p knowledge_base/terminology/core/interventions.md; sed -n 5,7p knowledge_base/terminology/core/ae.md
sed -n 18,20p knowledge_base/domains/MH/assumptions.md; sed -n '30p;82p' knowledge_base/domains/AE/assumptions.md
grep -A8 '^### AELLT$' knowledge_base/domains/AE/spec.md | grep Core; grep -A8 '^### AESER$' knowledge_base/domains/AE/spec.md | grep Notes
grep -A8 '^### DTHFL$' knowledge_base/domains/DM/spec.md | grep Notes
# 全部扫描: 见 step_10_audit_r5.md §4 及其引用的 r4/r3/r2 命令
```

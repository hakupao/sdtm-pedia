# S10 Gemini 04 全文专项修订 — 汇总

> 裁定第 1 条 (bot 受托代裁, 2026-12-18). 结论: **PASS** (第 5 轮复核 PASS, 第 6 轮 5 处、第 7 轮 10 处复核全部 CORRECT; 四份指令另对齐 19 处, 复核 r9 PASS).

## 结果

- 文件: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md`
  - 2,806 → 2,830 行; 140,220 → 148,159 字节; cl100k 53,247 → 55,560 tokens (Gemini 合计 727,918, validator rc=0)
- 修订清单 (原文 → 新文 + KB 出处): `evidence/step_10_g04_edits.md` #1-217
  - #76 = §8 域速查表按 KB `domains/*/spec.md` 整节重生 (8 个 Class 小节, 64 行 = 63 spec 域 + DI)
  - 其余 216 处替换, 分 7 轮; 每处脚本先断言原文恰好出现 1 次
- 派单点名的 v1.5 遗留错误 (REPORT 旧 §5 第 2 条) 全部修掉:
  - 7 处 Core / 变量名: AEBODSYS (#1)、RFXSTDTC / RFICDTC / RFPENDTC (#2, #4, #5, #25, #27)、AESOCD / AELAT (#23-24)、VSMETHOD (#26)
  - §1.24b 3 处表述 + 1 处说过头: #56-61
  - BE "Bulk Events" → Biospecimen Events, §1.25 重写: #52

## 各轮

| 轮 | 脚本 | 条目 | 复核 (独立, 不同 subagent_type) | 结论 | 失败归档 |
|---|---|---|---|---|---|
| 1 | `work/fix_gemini04.py` | #1-76 (75 处 + §8) | oh-my-claudecode:verifier → `step_10_audit.md` | 74 CORRECT / 2 PARTLY; 遗漏 22 → FAIL | `failures/step_10_attempt_1.md` |
| 2 | `work/fix_gemini04_r2.py` | #77-140 (64) | oh-my-claudecode:critic → `step_10_audit_r2.md` | 63 / 1 PARTLY; 遗漏 13 → FAIL | `failures/step_10_attempt_2.md` |
| 3 | `work/fix_gemini04_r3.py` | #141-197 (57) | 同一 critic 续审 → `step_10_audit_r3.md` | 56 / 1 PARTLY; 遗漏 1 → FAIL | `failures/step_10_attempt_3.md` |
| 4 | `work/fix_gemini04_r4.py` | #198-201 (4) | → `step_10_audit_r4.md` | 4 CORRECT; DM §4.a 专项遗漏 1 → FAIL | `failures/step_10_attempt_4.md` |
| 5 | `work/fix_gemini04_r5.py` | #202 (1) | → `step_10_audit_r5.md` | **PASS** (5 类 + DM §4.a 专项 0 遗漏); 列出 5 处口径外矛盾 | — |
| 6 | `work/fix_gemini04_r6.py` | #203-207 (5) | → `step_10_audit_r6.md` | 5 CORRECT, 全部脚本重跑无新问题 | — |
| 7 | `work/fix_gemini04_r7.py` | #208-217 (10) | → `step_10_audit_r7.md` A 部分 | 10/10 CORRECT; 推断措辞收回 KB 口径 | — |

写作方 = 主会话 (本 worker); 复核方 brief: `subagent_prompts/step_10_verifier{,_r2}.md` (r3-r6 为续审消息, 要点写在各 audit 报告头部).

## 复跑 (仓库根)

```bash
W=.work/14_platforms_kb_refresh/work; F=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md
git show 9b29d49c:$F > /tmp/a.md
python3 $W/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md
for r in 2 3 4 5 6 7; do python3 $W/fix_gemini04_r$r.py /tmp/a.md /tmp/e.md; done
cmp /tmp/a.md $F && cmp /tmp/e.md .work/14_platforms_kb_refresh/evidence/step_10_g04_edits.md && echo REPRO_OK
python3 $W/check_g04_pointers.py $F knowledge_base && python3 $W/scan_gemini04.py $F knowledge_base | cut -f1 | sort | uniq -c
```

## 连带修改

- Gemini `SKILL.md`: 文件 token 表按 validator 实数 (01 145,735 / 02 274,888 / 03 251,735 / 04 55,560, 合计约 728K);
  路由表 2 处指针: "§4.4.3 Study Day" → §4.4.4, "01 ch04 §8" → 01 ch08.

## 指令文件对齐 (第七轮同批)

四份指令 (ChatGPT / Claude system_prompt, Gemini SKILL.md, NotebookLM instructions) 全文对 KB 复核, 共改 19 处, 清单 `evidence/step_10_instructions_edits.md`:

| 批 | 脚本 | 条目 | 复核 | 结论 | 失败归档 |
|---|---|---|---|---|---|
| 1 | `work/fix_instructions_r2.py` | I1-I7 | `step_10_audit_r7.md` B 部分 | 7 CORRECT; 全文遗漏 2 + 口径外 4 → FAIL | `failures/step_10_attempt_7.md` |
| 2 | `work/fix_instructions_r3.py` | I8-I15 | `step_10_audit_r8.md` | **PASS**; 另列 3 个判断项 | — |
| 3 | `work/fix_instructions_r4.py` | I16-I19 | `step_10_audit_r9.md` | **PASS** (4/4 CORRECT) | — |

## 剩余说明

- 04 仍是手写摘要. 复核覆盖: 每轮逐条复核 + 全文按 5 类脚本扫描 + DM §4.a 专项 + 111 行规则性措辞人工核对;
  没有规则性措辞的叙述句未逐句人工通读 (见 `step_10_audit_r5.md`). KNOWN_LIMITATIONS 已写明与 01-03 冲突时以 KB 文件为准.

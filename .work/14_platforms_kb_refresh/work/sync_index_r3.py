# -*- coding: utf-8 -*-
"""第七轮 + 指令对齐 (I1-I19) 后同步索引文档: 206 → 216, 加 r7-r9 复核与 attempt_7. 断言原文恰好 1 次. 仓库根运行."""
D = '.work/14_platforms_kb_refresh/'
R7 = "| 7 | `work/fix_gemini04_r7.py` | #208-217 (10) | → `step_10_audit_r7.md` A 部分 | 10/10 CORRECT; 推断措辞收回 KB 口径 | — |"
INSTR = """
## 指令文件对齐 (第七轮同批)

四份指令 (ChatGPT / Claude system_prompt, Gemini SKILL.md, NotebookLM instructions) 全文对 KB 复核, 共改 19 处, 清单 `evidence/step_10_instructions_edits.md`:

| 批 | 脚本 | 条目 | 复核 | 结论 | 失败归档 |
|---|---|---|---|---|---|
| 1 | `work/fix_instructions_r2.py` | I1-I7 | `step_10_audit_r7.md` B 部分 | 7 CORRECT; 全文遗漏 2 + 口径外 4 → FAIL | `failures/step_10_attempt_7.md` |
| 2 | `work/fix_instructions_r3.py` | I8-I15 | `step_10_audit_r8.md` | **PASS**; 另列 3 个判断项 | — |
| 3 | `work/fix_instructions_r4.py` | I16-I19 | `step_10_audit_r9.md` | **PASS** (4/4 CORRECT) | — |
"""
E = {
 D+'evidence/step_10_summary.md': [
  ("(第 5 轮复核 PASS, 第 6 轮收尾 5 处复核全部 CORRECT).", "(第 5 轮复核 PASS, 第 6 轮 5 处、第 7 轮 10 处复核全部 CORRECT; 四份指令另对齐 19 处, 复核 r9 PASS)."),
  ("140,220 → 147,985 字节; cl100k 53,247 → 55,504 tokens (Gemini 合计 727,862", "140,220 → 148,159 字节; cl100k 53,247 → 55,560 tokens (Gemini 合计 727,918"),
  ("`evidence/step_10_g04_edits.md` #1-207", "`evidence/step_10_g04_edits.md` #1-217"),
  ("其余 206 处替换, 分 6 轮", "其余 216 处替换, 分 7 轮"),
  ("| → `step_10_audit_r6.md` | 5 CORRECT, 全部脚本重跑无新问题 | — |", "| → `step_10_audit_r6.md` | 5 CORRECT, 全部脚本重跑无新问题 | — |\n" + R7),
  ("for r in 2 3 4 5 6; do", "for r in 2 3 4 5 6 7; do"),
  ("04 55,504, 合计约 728K);", "04 55,560, 合计约 728K);"),
  ("## 剩余说明", INSTR.strip('\n') + "\n\n## 剩余说明"),
 ],
 D+'REPORT.md': [
  ("206 处替换 + §8 重生; 复核 6 轮, 前 4 轮 FAIL 已归档 | `evidence/step_10_summary.md`, `evidence/step_10_g04_edits.md`, `evidence/step_10_audit{,_r2..r6}.md`, `failures/step_10_attempt_{1..4}.md` |",
   "216 处替换 + §8 重生; 复核 7 轮, 前 4 轮 FAIL 已归档; 四份指令另对齐 19 处 (I1-I19), 复核 r9 PASS | `evidence/step_10_summary.md`, `evidence/step_10_g04_edits.md`, `evidence/step_10_instructions_edits.md`, `evidence/step_10_audit{,_r2..r9}.md`, `failures/step_10_attempt_{1..4,7}.md` |"),
  ("(#1-207; #76 为 §8 整节重生)。", "(#1-217; #76 为 §8 整节重生; #208-217 为第七轮, 把 10 处超出 KB 的推断收回 KB 原话)。\n- **指令文件对齐**: 四份指令中与 KB 矛盾的 19 处 (AE Exp 列表、ARMCD Core、RELREC 范围、AEDECOD Role、Req 计数、STUDYID 63 域、Day 1 = RFSTDTC、LBNRIND C78736、BSTEST C124299、XPT v5 label 40 字符、VISITNUM Core、Claude 的 codelist 名称等), 清单 `evidence/step_10_instructions_edits.md` (原文 → 新文 + KB 出处)。"),
  ("| 6 | #203-207 | 同上 | 5/5 CORRECT; 全部脚本重跑无新问题 |",
   "| 6 | #203-207 | 同上 | 5/5 CORRECT; 全部脚本重跑无新问题 |\n| 7 | #208-217 + 指令 I1-I7 | 同上 | 04: 10/10 CORRECT; 指令: 全文遗漏 2 + 口径外 4 → FAIL (归档 attempt 7) |\n| 8 | 指令 I8-I15 | 同上 | **PASS** (8/8 CORRECT); 另列 3 个判断项 |\n| 9 | 指令 I16-I19 | 同上 | **PASS** (4/4 CORRECT, 无新错误) |"),
  ("| rc=0, 727,862 tokens |", "| rc=0, 727,918 tokens (04 = 55,560) |"),
 ],
 D+'PLAN.md': [
  ("**S10 结果**: 6 轮修订, 206 处替换", "**S10 结果**: 7 轮修订, 216 处替换"),
  ("第 5 轮 PASS, 第 6 轮收尾 5 处全部 CORRECT。", "第 5 轮 PASS, 第 6 轮 5 处、第 7 轮 10 处 (推断收回 KB 原话) 全部 CORRECT。四份指令对齐 19 处 (I1-I19, `evidence/step_10_instructions_edits.md`), 复核 r7 FAIL (归档 `failures/step_10_attempt_7.md`) → r8 / r9 PASS。"),
  ("Playwright 1217 装入共享缓存、标准配置 e2e 通过;", "Playwright 1217 装入共享缓存 (官方安装器卡死, 归档 `failures/step_13_attempt_1.md`)、标准配置 e2e 通过;"),
 ],
 D+'RETROSPECTIVE.md': [
  ("6 轮 206 处全部在", "7 轮 216 处全部在"),
  ("最后是 206 处 + §8 整节重生。", "最后是 216 处 + §8 整节重生。"),
  ("- **扫描器只认形状**", "- **指令文件同样会错**: 只修 04 时没复核四份指令, 收尾前才发现 AE Exp、ARMCD Core、Req 计数等 19 处与 KB 矛盾。改了包里任何手写文件, 指令也要一并对 KB 全文复核。\n- **扫描器只认形状**"),
 ],
 D+'_progress.json': [
  ('"evidence/step_10_summary.md, evidence/step_10_g04_edits.md, evidence/step_10_audit{,_r2..r6}.md"', '"evidence/step_10_summary.md, evidence/step_10_g04_edits.md, evidence/step_10_instructions_edits.md, evidence/step_10_audit{,_r2..r9}.md"'),
  ('"206 replacements + §8 regenerated; verifier rounds 1-4 FAIL (archived), round 5 PASS, round 6 5/5 CORRECT"', '"216 replacements + §8 regenerated; verifier rounds 1-4 FAIL (archived), round 5 PASS, rounds 6-7 all CORRECT; instructions aligned (I1-I19): r7 FAIL (archived), r8/r9 PASS"'),
  ('"failures/step_10_attempt_4.md"\n', '"failures/step_10_attempt_4.md",\n        "failures/step_10_attempt_7.md"\n'),
  ('"evidence": "evidence/step_13_tests.md"\n', '"evidence": "evidence/step_13_tests.md",\n      "failures": ["failures/step_13_attempt_1.md"]\n'),
  ("fix_gemini04_r{2..6}.py", "fix_gemini04_r{2..7}.py"),
 ],
 'docs/PROGRESS.md': [
  ("手写 Gemini 04 已全文修订 (206 处, 独立复核 PASS)", "手写 Gemini 04 已全文修订 (216 处) 且四份指令对齐 19 处, 独立复核 PASS"),
 ],
 '.work/meta/worklog/phase14_platforms_kb_refresh.md': [
  ("6 轮共 206 处替换", "7 轮共 216 处替换"),
  ("第 6 轮收尾 5 处全部 CORRECT。见 `evidence/step_10_summary.md`。", "第 6 轮 5 处、第 7 轮 10 处全部 CORRECT。见 `evidence/step_10_summary.md`。\n- 四份指令对 KB 全文复核, 改 19 处 (`evidence/step_10_instructions_edits.md`); 复核 r7 FAIL (归档 attempt_7), r8 / r9 PASS。"),
 ],
}
for f, reps in E.items():
    s = open(f, encoding='utf-8').read()
    for a, b in reps:
        assert s.count(a) == 1, (f, a[:60])
        s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
print('ok')

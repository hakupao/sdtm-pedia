# S10 收尾 attempt 7 — 04 第七轮 PASS, 指令文件 B 部分 FAIL

> 状态: 失败 (归档, 规则 B). 下一 attempt = `work/fix_instructions_r3.py`.
> (attempt 5、6 为 PASS, 无失败档; 本档编号沿用复核轮次 r7.)

## 输入
- A: 04 第七轮 `work/fix_gemini04_r7.py` (#208-217, 推断措辞改回 KB 口径)
- B: 指令文件 `work/fix_instructions_r2.py` (I1-I7) + 四份指令全文与 KB 对照

## 技术判定 (`evidence/step_10_audit_r7.md`)
- A: 10/10 CORRECT, 无新推断 → PASS
- B: I1-I7 全部 CORRECT; 全文扫描遗漏 2 处 (notebooklm: STUDYID "64 domains"; "176 Req / ∅ gap", KB 为 186 个 Req 变量名) → FAIL
- 5 类外 4 处: LBNRIND codelist C66769 (应 C78736) 与来源 bucket; "Day 1 = first dose day" (应 RFSTDTC); SKILL "unplanned" 时 ARMCD 为空; Claude 把 C65047/C67154 称为 MedDRA codelist

## 业务判定
- 不合格. 指令文件此前没有对照 KB 做过全文复核, 本轮是第一次.

## 下一 attempt 输入
- 上述 6 处全部修 (`work/fix_instructions_r3.py`, I8-I15); bucket 42 本身是 2026-04 审计产物, 不改包内容, 只在指令中如实说明它缺的 10 个变量名

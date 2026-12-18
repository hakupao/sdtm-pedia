# S10 attempt 3 — Gemini 04 第三轮修订, 独立复核未通过

> 状态: 失败 (归档, 规则 B). 下一轮 = attempt 4 (`work/fix_gemini04_r4.py`).

## 输入
- attempt 2 产物 (sha256 前 16 位 `5ec6b192bc9e377b`) + `evidence/step_10_audit_r2.md` #125、R1-R14、§4.2-§4.4 (含不计分项)
- 写作方补扫: `--TESTCD=` / `QNAM=` / `--PARMCD=` 取值机检 (0 违规); 域 assumptions 条目指针逐条对照

## 产物
- `work/fix_gemini04_r3.py` 57 处替换, 清单 #141-197

## 技术判定 (`evidence/step_10_audit_r3.md`, 同一 critic 续审)
- #141-197: CORRECT 56 / PARTLY 1 (#150: UR 行首仍写"承载尿检", 与新加的"尿常规放 LB"矛盾) / WRONG 0
- r2 遗留全部处理; 命名取值 46 个全部合规; assumptions 指针除 L295 外全部一致
- **遗漏 1 处 (L295)**: "未治 / UNPLANNED TREATMENT 时 ARMNRS 不必填 (§4.a.iii)" — KB §4.a.ii / iv 相反
- 不计分: DM Exp 漏 RFXENDTC, PC Exp 漏 VISITNUM / PCDTC; 编辑清单行号在 L2411 后少 1 (按逐步修改后的文本计算所致)

## 业务判定
- 不合格, 但已收敛: 剩余 1 处规则陈述 + 1 处自相矛盾.

## 根因
- 写作方补扫只核对"条目存在且主题相符", 没核对"条目能否支撑那句话的结论" (L295).
- 新文只改了半句, 同行旧说法未同步删除 (#150).
- 清单行号用逐步修改后的文本计算. 已改为按本轮输入原文计算 (r2 / r3 脚本同步修正, 重跑后清单已更正).

## 下一 attempt 输入
- attempt 3 产物 + 上述 4 项; 复核继续由同一 critic 执行, 范围 = #198-201 + 全文同类再扫

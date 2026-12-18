# S10 attempt 4 — Gemini 04 第四轮修订, 复核 FAIL (DM §4.a 专项 1 处)

> 状态: 失败 (归档, 规则 B). 下一轮 = attempt 5 (`work/fix_gemini04_r5.py`, 1 处).

## 输入
- attempt 3 产物 + `evidence/step_10_audit_r3.md` 的 PARTLY #150、遗漏 L295、不计分 2 项

## 产物
- `work/fix_gemini04_r4.py` 4 处 (#198-201); r2 / r3 脚本的清单行号改为按每轮输入原文计算, 整链重跑后清单行号已更正

## 技术判定 (`evidence/step_10_audit_r4.md`, 同一 critic)
- #198-201 全部 CORRECT; r3 遗留全部处理; 清单行号全部正确; 原 5 类全文复扫无新增
- 写作方要求的 DM §4.a 专项检索发现 1 处: L269 "或者 ACTARMCD 填特殊值, ACTARMUD 填自由文本" —
  KB: ACTARMCD 必须取 TA 的 ARMCD; 计划外治疗时 ACTARMCD / ACTARM 留空, ARMNRS="UNPLANNED TREATMENT", ACTARMUD 填说明
  (DM/assumptions.md:22,24; SE/examples.md:82). 与已改对的 L295 矛盾.

## 业务判定
- 不合格 (按专项口径). 原 5 类已 PASS; 这一句没有来源指针, 前几轮扫描器按"指针 / Core 值 / 名称"形状都抓不到.

## 根因
- 同一规则 (DM §4.a) 的陈述散在 L258-300 多处, 修 L295 时没有把整节同主题陈述一起核对.

## 下一 attempt 输入
- attempt 4 产物 + L269 改法; 复核范围 = #202 + DM §4.a 相关陈述全文再检索 + r4 全部脚本重跑

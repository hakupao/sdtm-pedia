# S6 attempt 1 — 规则 A 抽检 PARTLY (GE6)

- **输入**: `evidence/step_06_samples.md` 中的 24 条样本 (seed 20261218, 每平台 6 条), 由独立 verifier
  (`oh-my-claudecode:verifier`, opus; brief 见 `subagent_prompts/step_06_verifier.md`) 对照 kb-2026.11.28 核对。
- **产物**: `evidence/step_06_audit.md`
- **技术判定**: 23/24 CONFIRMED; GE6 (Gemini 手写 04 §1.24b) PARTLY; verifier 另选 S1 CONFIRMED、S2 FAIL (v1.5 遗留)。
- **业务判定**: 脚本生成的文件全部与新 KB 同步。手写 04 有 1 处由本次刷新引入的失效:
  - L997 来源指针仍写 `PP/examples.md` 的 "Method B/C/A 示例"。KB 已把该节移出 PP (PP 现在只留指回 PC 的说明),
    四种方法的示例在 `PC/examples.md` §6.3.5.9.3。
  - S3 的机械检查只查 Core 和 C-code, 没覆盖来源指针。因此 step_03 里「补修引起的新不符 0 条」对来源指针不成立。
- **处置 (attempt 2)**: 只改 L997 的来源指针, 改成 `PC/examples.md` §6.3.5.9.3 加 PP 指回说明;
  token 变化 +38, 已补记到 step_04。
- **未处置 (v1.5 就有, 交主人决定)**:
  - L989: Method D 的 relrec 行数应为「浓度数 + 参数数」, 文件写成相乘。
  - L954: PPGRPID 用于 Method A/B, 文件写成 A/C。
  - §1.25 L1004: BE 应为 Biospecimen Events, 文件写成 Bulk Events, 且「被 MB/MS 替代」在 KB 中没有依据。
  - 另有 step_03 登记的 7 处 Core / 变量名问题。
- **下一 attempt 输入**: 无需重跑抽检。L997 的修正只动这一行, 改后用 grep 确认新指针存在 (`grep -n "PC/examples.md\` §6.3.5.9.3" <04>`)。

> 追记 (2026-12-18, 同日稍后): 上面「处置」一节只写了 L997。之后又按 verifier 给出的 KB 依据改了 L954 (A/C→A/B) 和 L989 (相乘→相加, 12+7=19)。
> 3 处改动由独立 critic 复核, 全部 CORRECT。复核还发现另外 4 处早期问题, 都没有修, 记录在 `step_06_attempt_2.md`。
> 所以上面「未处置」清单里的 L989、L954 已处置, 其余 (§1.25 BE、step_03 的 7 处) 仍交主人。

# S6 attempt 2 — GE6 修正后复核: 3 处改对, 另有 v1.5 遗留错误 (PARTLY)

- **输入**: attempt 1 定位的 3 处错误 (L954 A/C→A/B; L989 相乘→相加, 12+7=19; L997 来源指针)。修改由写作方完成。
- **复核**: 由独立 `oh-my-claudecode:critic` (opus) 执行, 与 attempt 1 的 verifier 不是同一 lane。
  它逐条核对 §1.24/§1.24b (约 L940–1000), 对照 PC/PP 的 examples、assumptions、spec 和 RELREC/spec。
- **技术判定**: 3 处改动全部 CORRECT。其余主张里, 方法配对、基数、记录数排序、Core 值都 CORRECT。
- **仍有错误** (都是 v1.5 就有的手写错误, 不是本次刷新引入的):
  1. L974/L977: 把 Example 1 的场景 ("所有浓度算所有参数") 当成了 Method A 的适用条件。
     KB 的说法是: 方法按链接变量区分, 选哪种看 RELREC 行数和实现难度 (PC/assumptions.md:44,109)。
  2. L985: RELID 写成 "study 内 unique"。KB 是 "Unique value within USUBJID" (RELREC/spec.md:68)。
  3. L995: 反模式 "Method A 同时填 PCSEQ + PCGRPID → 应择一" 错误。PCSEQ 是 Req (PC/spec.md:38), 而且 KB 允许混用 (PC/examples.md:426-432)。
  4. L993 (说过头): 只填 PPRFTDTC 不建 RELREC 不一定违规, analysis metadata 也是合法方式 (PC/assumptions.md:25)。
- **业务判定**: 脚本生成的文件与 kb-2026.11.28 同步 (23/23)。手写 04 的问题不是这次刷新造成的。
  它没法从 KB 重新生成, 逐行改一轮就要复核一轮, 已超出本次「按 KB 重生」的范围。
- **处置**: 停在这里, 不继续改 04。S6 记 PARTLY。
- **下一 attempt 输入 (交主人)**: 建议给 Gemini 04 单独做一次专项修订。
  - 范围: 全文 (约 1,000 行) 对照 KB 逐条核对, 覆盖 step_03 的 7 处、本文件的 4 处、step_06_audit 自选的 S2 (BE = Biospecimen Events)。
  - 方式: 改完由独立 reviewer 全文复核, 不抽样。

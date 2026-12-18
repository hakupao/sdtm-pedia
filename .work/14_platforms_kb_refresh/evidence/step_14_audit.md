# S14 规则 A 抽检 — Claude 09 Method A–D 小标题 (独立复核)

> 复核方: `oh-my-claudecode:verifier` (opus, 只读), 与写作方 (本 worker 主会话) 不同 (规则 D)。提示词: `subagent_prompts/step_14_verifier.md`。
> 对象: 提交 `a7b7ddeb`。复核期间 HEAD 前进到 `0a00568b` (只改 BUILD_MANIFEST), 不影响结论。
> 改动属「抽取」步骤, 抽检 N = 9 (6 个小标题段落 + diff 全量 + 文档 + 补丁影响范围), 至少 5 处的要求满足, 含 Method A/B/C/D 各一处。

## 结论: **PASS** (9/9 CORRECT)

| 项 | 判定 | 证据 (KB 行 → 09 行) |
|---|---|---|
| S1 Ex1 / Method A | CORRECT | KB L68 (表 L73) → 09 L2643 (表 L2645); 在 Example 1 (L2639) 与 Example 2 (L2755) 之间; 4 行表逐行相同 |
| S2 Ex2 / Method B | CORRECT | KB L211 (表 L215) → 09 L2768 (表 L2770); 11 行相同; 与相邻 A (2 行)、C (8 行) 的表不同, 无串表 |
| S3 Ex3 / Method C | CORRECT | KB L331 (表 L336) → 09 L2872 (表 L2874); 10 行相同 |
| S4 Ex4 / Method D | CORRECT | KB L436 (表 L443) → 09 L2953 (表 L2955); 51 行相同; 在 `### PP — Examples` (L3014) 之前 |
| S5 Ex4 / Method A, 无 B/C | CORRECT | KB L398 (表 L405) → 09 L2929 (表 L2931); 17 行相同; Example 4 区间只有 A、D |
| S6 Ex1 / Method D | CORRECT | KB L144 → 09 L2710; 38 行相同; RELID 1 为 19 行 (KB 同) |
| S7 diff 只有新增 + 总数 | CORRECT | +28 行 (14 小标题 + 14 空行), 0 删除; 09 有 14 个 `##### Method`, KB 有 14 个 `#### Method` |
| S8 文档与实测一致, 三语一致 | CORRECT | 16/16、80% / 77%、Gemini 绕过办法与 `step_09_live.md` 一致; +224 tokens、1,339,834 tokens (+3.42%) 自行用 cl100k_base 核算一致; 三语逐句意思与数字一致 |
| S9 补丁 7 的影响范围 | CORRECT | 全 KB examples.md 中非 Example 的 h4 只有 PC 这 14 个; 复核方自建沙箱, 新旧补丁各跑一遍: 10 相同, 09 只多 PC 的 28 行; 标题扫描只有这 14 行状态改变 |

复核方另做: 自写脚本取每个 Method 下的 relrec 表与 KB 逐行比较 (14/14 相同); 从 `claude_bundle_v1.6.zip` 解出 09 与仓内 sha256 相同, ZIP 哈希与 BUILD_MANIFEST 一致。

## 口径外发现 (不阻断) 与处理

| # | 发现 | 处理 |
|---|---|---|
| 1 | 复核期间 HEAD 前进到 `0a00568b` | 只改 BUILD_MANIFEST, 无需处理 |
| 2 | 09/10 首行生成时间仍为 2026-11-27 | 设计如此: 脚本取 KB 源文件最大 mtime, 不取当前时间 (保证重跑字节一致)。不改 |
| 3 | KNOWN_LIMITATIONS 三语没写「16/16 实测用的是修复前的 09」 | CHANGELOG 三语已写明; 差 224 tokens, 80% 结论不受影响。记入 REPORT §8.1「修复后未在平台复测」, KNOWN_LIMITATIONS 不改 |
| 4 | `step_09_live.md` 写「KB 原文 15 处」, 实为 14 个小标题 + 1 行正文 | 实测记录按派单原样提交, 不改; 口径在 `step_14_claude09.md` §3 和 REPORT §8.2 说明 |
| 5 | Claude `system_prompt.md` L28「Examples 1-4 with Methods A-D」, 而 Example 4 只有 A、D | 既有的笼统写法, 不在本次范围; 列入 REPORT §5 第 4 条备查 |

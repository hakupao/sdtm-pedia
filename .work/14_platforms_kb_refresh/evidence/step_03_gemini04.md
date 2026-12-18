# S3 Gemini 04 (手写) 对照 194 处补修

> 命令: `python3 .work/14_platforms_kb_refresh/work/check_gemini04.py releases/v1.5/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md $TMPDIR/sdtm14/old/knowledge_base knowledge_base`

04 (2,806 行) 由 2026-04 主 session 手写, 不是脚本产物, 不能重生。本步对其中可机械核对的事实 (Core 归类、Core 断言、C-code) 对照 v1.4 KB 与当前 KB。

## (a) §1.26 Core 对照表

| 状态 | 条数 |
|---|---|
| OK | 126 |
| 旧已不符 | 2 |
| 补修后新不符 | 0 |
| KB 无此变量 | 3 |

| 域 | 变量 | 04 写 | v1.4 KB | 当前 KB | 状态 |
|---|---|---|---|---|---|
| AE | AESOCD | Exp | None | None | KB 无此变量 |
| AE | AEBODSYS | Perm | Exp | Exp | 旧已不符 |
| AE | AELAT | Perm | None | None | KB 无此变量 |
| DM | RFXSTDTC | Perm | Exp | Exp | 旧已不符 |
| VS | VSMETHOD | Perm | None | None | KB 无此变量 |

## (b) 全文 `VAR ... Core=X` 断言

- RFICDTC 写 Perm; v1.4 KB ['Exp']; 当前 KB ['Exp'] → 旧已不符
- RFPENDTC 写 Perm; v1.4 KB ['Exp']; 当前 KB ['Exp'] → 旧已不符

其余 21 条与当前 KB 一致。

## (c) C-code

04 中 C-code 55 个; 不在当前 KB: ['C117711']; 其中 v1.4 KB 有而当前没有: 无

C117711 出现在第 1519-1525 行, 是「KB 未收录时如何回答」的反例演示, 不是事实断言。

## 结论

- **补修引起的新不符: 0 条。** 04 沿用 v1.5 文件 (字节不变), v1.6 的 Gemini 包为「01-03 按 kb-2026.11.28 重生 + 04 手写沿用」。
- 早已存在的不符 (v1.4 KB 时就不符, 与补修无关) 7 处: AEBODSYS / RFXSTDTC / RFICDTC / RFPENDTC 的 Core 写成 Perm (KB 为 Exp); AESOCD (应为 AESOCCD)、AELAT、VSMETHOD 在 KB 中不存在。
  本任务不改手写文件, 列入「需主人决定」(建议按 KB 改这 7 处)。
- 机械核对只覆盖 Core 与 C-code; 其余叙述性内容由规则 A 抽检 (step_06) 抽 1 条人工核对。

> 补注 (S6): 本步只机械核对 Core= 和 C-code, 没覆盖来源指针。S6 抽检 GE6 发现 L997 指向已删的 PP Method 节,
> 这是本次刷新引入的, 已修 (见 `failures/step_06_attempt_1.md`)。所以「补修引起的新不符 0 条」只对 Core / C-code 成立。

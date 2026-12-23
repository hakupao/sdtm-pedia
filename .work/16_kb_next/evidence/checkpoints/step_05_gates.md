# step 05 — 闸

> 状态: **通过** (2026-12-23). attempt 1 未通过, 归档在 `evidence/failures/step_05_attempt_1.md`
> 对象: 最终内容, 快照 `068cb398` (`git stash create`, 不在分支上), KB 树 `f3c6a8690c09942b176ebadcaa94de821d689f9d`. 改最后 4 行之前在 KB 树 `7221eadb…` 上也完整跑过一遍, 同样全过. Tier B 脚本都在 `scripts/tierb_sandbox.sh` 建的沙箱里跑.

## 顺序

先用旧基线比新知识库, 证明没有回退, 再重建基线. 反过来会把回退吸收进新基线.

## 结果

| 闸 | 命令 | 结果 |
|---|---|---|
| 旧基线: 原子指纹 | `scripts/gates.sh <sandbox> old` | 6636 条, 回退 0, 新命中 0 |
| 旧基线: 覆盖重算 | 同上 | 不同的节 0; 范围内 174 节残留 0; G-TB1 174/174, G-TB2 157/174 (与改前相同) |
| 旧基线: 表格普查 BPCPP / MB / EG / REL | 同上 | 4 组都与旧基线相同 |
| 台账整链 | `scripts/gates.sh <sandbox> chain <run_chain.sh>` | 台账 12492 行, 标签变化 0, 任何字段变化 0, md5 `eef9bb14e5afab7e68a231ddd18cfa1c` 不变; `s0_classify` 退出码 0; 7 个产物 md5 与改前对照相同 |
| 重建 T0 基线 + 变异 | `scripts/gates.sh <sandbox> rebuild` | 13 / 13 变异已施加, `MUTATION RESULT: ALL MATCH`; 详见 `.work/10_tier_b_repair/evidence/checkpoints/t4_t0_refresh.md` §9 |
| 指针核对 | `python3 .work/16_kb_next/scripts/pointer_check.py` | 687 条, WRONG 0, ROUTE 0, 退出码 0. 改前 689 条, WRONG 13, ROUTE 3 (审查之后补了「内容说法」一类检查, 改前的数也按新脚本重算) |
| 指针核对的变异 | `bash .work/16_kb_next/scripts/pointer_mutate.sh <tmp>` | 21 / 21 变红 |
| 受控术语路线 | `python3 .work/16_kb_next/scripts/ct_link_check.py` | 147 / 147 个码在每个引用它的域都有链接 |
| 索引全量对规格 | `python3 .work/16_kb_next/scripts/index_diff.py <旧索引> knowledge_base/VARIABLE_INDEX.md` | 1499 行 x 6 格, 不符 0; 630 行变化的分类与预期相同; 文件与生成器输出逐字节相同 |
| 登记表定位 | 逐行核 `kb_text_span` 是否在 `kb_line_now` | 改前 274 / 274, 改后 276 / 276; 旧行里只有 `B-MK T-1` 变了 |
| 标题 diff | `t4_heading_diff.py cd9b3bd0 HEAD` (沙箱) | 标题变化 0 |
| 总闸预跑 (改前改后各一遍) | `bash .work/10_tier_b_repair/scripts/t4/t4_gate_prerun.sh <log>` | 覆盖数字、台账计数、全量表格普查、`t3_direct_hit`、`t3_mutation` (M0 / M2 / M7 绿, 其余红) 与改前相同; 只有反向溯源不同, 见下 |
| 依赖登记表的旧检查 (改前改后各一遍) | `typo_assert.py`、`typo_assert.py --plan`、`ct_assert.py`、`t4_ack_lists.py`、`t4_supp_report.py` | 5 个的输出与退出码改前改后相同 (`--plan` 与 `ct_assert` 改前就按设计失败, 见 HANDOFF) |
| 链接 | `python3 tools/check_links.py` | live docs 42 = 基线 |
| 网站 (没改 `web/`) | `npx vitest run`; `npm run build` | 14 个文件 65 条通过; 构建成功, 49 页 |

## 不算通过的检查 (改前就是这样, 本批没有动)

- `verify_p0p1p2.py`: 改前改后都是 V3、V5 失败 (它拿一个旧提交作比较).
- `verify_v8_full.py`: 退出码 0, 但实际检查 0 条 (按旧的中文标题找), 等于没查, 不当作证据.
- 整链里的 `t3_report.py`: 沙箱里退出码 1, 因为缺一个没有入库的中间文件; 改前对照也是 1. 它只出报告, 不影响台账.
- 整链里 `fp_match` 对 2026-11 最初的基线退出码 1: 改前就是这样, 那些回退都在 `s0_classify` 的已登记清单里.

## 反向溯源多出 14 行 (不是通过条件, 如实记)

`t3_reverse_trace.py` 逐行问「相对 `302ec4c` 新增的行能不能在 PDF 里找到」. 改前未溯源 0 行, 改后 14 行:

- `ROUTING.md` 11 行、`INDEX.md` 2 行、`VARIABLE_INDEX.md` 的日期 1 行.
- 三个都是知识库自写的导航文件, PDF 里本来就没有这些字. Tier B 那一轮没有动过它们, 所以当时是 0.
- 从 PDF 来的文件 (domains / chapters / model) 未溯源仍是 0. 脚本没有改, 以后再跑都会报这 14 行.

## 提交之后的复跑

上面的结果来自提交前的快照. 提交后又在 `7bee9935` (KB 树相同) 上新建沙箱完整跑了一遍 `old`、`chain` 和变异 (不带 `--make-baseline`): 回退 0, 台账与 7 个产物 md5 不变, `ALL MATCH`, 变异日志与入库的 `t0_mutation_head.log` 逐字节相同.

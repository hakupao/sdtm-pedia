# step 00 — 基线 (改动之前, 提交 `cd9b3bd0`)

> 主控执行, 2026-12-23. `$S` = 仓库外的临时目录. 主检出只读.

| 项 | 命令 (仓库根) | 结果 |
|---|---|---|
| 沙箱对照: 台账整链 | `bash .work/16_kb_next/scripts/tierb_sandbox.sh cd9b3bd0 $S/sbx1 <主检出>`, 再在沙箱里跑主检出 `work/scratch/t4/r3l/run_chain.sh` 的同款步骤 (只换仓库根) | 台账 md5 `eef9bb14e5afab7e68a231ddd18cfa1c` = 登记值; 7 个产物 md5 与上一轮 (R4L) 的最后一次运行逐一相同; 只有 `section_coverage.wc.jsonl` 的时间戳字段不同 |
| 沙箱对照: T0 基线与变异 | 沙箱里 `t0_mutation_head.sh --make-baseline`, 再 `t0_mutation_head.sh` | 5 个基线 md5 与登记相同, 第 6 个 (`section_coverage`) 399 行只差 `aggregated_by.ts`; 13 / 13 applied, ALL MATCH, exit 0 |
| 指针核对 | `python3 -I .work/16_kb_next/scripts/pointer_check.py` | 664 项: ROUTING 140 (WRONG 9 / ROUTE 2 / LABEL 10), INDEX 524 (WRONG 0 / LABEL 3 / COUNT 2); 未认领 0. 明细 `evidence/pointers_before.{txt,tsv}` |
| 指针核对的变异 | `bash .work/16_kb_next/scripts/pointer_mutate.sh $S/pmut` | 16 / 16 变红 |
| CT code 链接 | `python3 -I .work/16_kb_next/scripts/ct_link_check.py` | 147 / 147 码在每个引用它的域的 `spec.md` 末尾都有链接; 目标文件都在、都含该码 |
| 索引候选 | `python3 .work/04_optimization/scripts/generate_variable_index.py $S/VI.cand.md`; `python3 -I .work/16_kb_next/scripts/index_diff.py knowledge_base/VARIABLE_INDEX.md $S/VI.cand.md` | 630 行: 日期 1 / Type 2 / 单码加短名 510 / 多码加短名 10 (2 码 6、3 码 2、5 码 2) / `—`→`*` 107; 第 1、3 节 0. 与 `CHECK_RECORD.md` §4.3 逐项相同. 候选第 2 节 1,499 行 × 6 格对 `spec.md` 不符 0 |
| 链接 | `python3 tools/check_links.py 2>&1 \| grep "live docs"` | live docs 42 (= 基线) |
| 旧校验 `verify_p0p1p2.py` | `python3 -I .work/04_optimization/scripts/verify_p0p1p2.py` | **改动前就红** (V3、V5): 它拿 `spec.md` 与加交叉引用之前的旧提交比行数, Tier B 之后必然不同. 只用来做前后对比 |
| 旧校验 `verify_v8_full.py` | `python3 -I .work/04_optimization/scripts/verify_v8_full.py` | 退出码 0 但**检查了 0 条** (还在找中文小节标题, 索引早已改成英文) — 空转的绿, 不能当证据; 由 `index_diff.py` 的全量核代替 |

沙箱第一次没设 `core.abbrev 7`, 台账 md5 是 `50bc2862…`: 差别只在证据字段里短提交号是 8 位还是 7 位; 设好后逐字节相同.

> 补记 (2026-12-23): 上面指针核对的数字 (664 条, WRONG 9, ROUTE 2) 是脚本第一版的. 审查之后补了「内容说法」检查, 按新脚本重算改前为 689 条, WRONG 13, ROUTE 3; `evidence/pointers_before.*` 已换成新脚本的输出.

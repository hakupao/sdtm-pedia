# 派单: auditor (verifier, opus) — 规则 A 语义抽检 (只读)

你没有参与这批改动。只读, 不改仓库文件, 不 commit / stash / checkout。`.work/10_tier_b_repair/scripts/` 下的脚本不要直接跑。**不要读** `.work/16_kb_next/evidence/checkpoints/` 与 `PLAN.md` §3。

**A. 索引抽检**: 样本 `.work/16_kb_next/evidence/step_04_sample.md` (40 行, 来自 `knowledge_base/VARIABLE_INDEX.md` 第 2 节)。逐行打开 `knowledge_base/domains/<域>/spec.md` 里 `### <变量>` 那一块, 自己读, 把 6 格 (变量名 / Label / Type / Role / Core / CT) 逐格对: 索引格应等于规格字段原文; 规格的 Controlled Terms 为空时索引写 `—`。另外确认该变量确实只在这一个域出现 (第 2 节的定义)。样本行里的内容也要与 `VARIABLE_INDEX.md` 该行号的现文一致。
其中 Type 一列, 对 DM 的 RFSTDTC / RFENDTC 再看一眼 PDF (物理页 63); 对 CT 为 `*` 的行任取 3 行, 到该域规格表所在 PDF 页确认 PDF 也是 `*` (页码查 `.work/02_indexing/page_index.json`)。PDF 只读: `/Volumes/DevSSD/Project/sdtm-pedia/source/cdisc/SDTMIG v3.4 (no header footer).pdf`。

**B. ROUTING / INDEX 改动全量核**: `git diff cd9b3bd0 -- knowledge_base/ROUTING.md knowledge_base/INDEX.md` 的每个改动行, 打开它所指的文件与小节, 逐词确认括号 / 冒号后列的每个主题都真的在那个小节 (含下级小节) 里; 再确认改动行以外逐字节未变。以一个照着这份指引找答案的人的角度走一遍第 49、54 行的路线: 任取 5 个 CT code (自己用随机数选, 写明种子) 从 VARIABLE_INDEX §3 走到 terminology 文件, 看能不能找到值列表。

输出 (作为回复返回, 中文): A 的 40 行表 (`# | 变量 | 6 格是否全等 | 备注`)、错误数; B 的逐行表; 总判定 PASS / FAIL; 查不了的写明。不写含用户名的绝对路径。

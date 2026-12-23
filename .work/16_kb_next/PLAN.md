# 16 下一版知识库的准备 — PLAN

<!-- chain: C / D -->
> 状态: **已完成, 随标签 `kb-2026.12.23` 发版** (2026-12-23; 发版由主人另行同意, 下文是发版前的计划) | Tier 2 | 分支 `hakupao/kb-next-version-prep` (从 main `cd9b3bd0`), 只做本地提交
> TL;DR: 把 15 号核对攒下的小改一次做完: 变量索引全量重新生成 (630 行), `ROUTING.md` / `INDEX.md` 指错的 13 行, 3 处候选小改 (原列 4 处, O65 已撤回, 见 D8), 笔误登记补 2 行, 几处文档小项. 走 writer → reviewer → 独立抽检 → 重建 T0 基线, 然后停下. 不推送、不打标签、不发版; 主要风险是 `ROUTING.md` 整份进问答站的系统提示词, 以及 Tier B 脚本写死了主检出路径.

## 1. 授权与边界

- 主人 2026-12-23 在协调方待办项「下一版知识库」上答复 (经待办项转达, 逐字): 问「下一版知识库现在开始准备吗？（只在本地改和审，发版另外问你）」→「现在准备现在做」.
- **收哪些、怎么改是协调方裁定 (bot 受托代裁), 不是主人逐条选定**; 主人可推翻.
- 不推送 / 不合并 / 不打 tag / 不发 Release; 不改 `releases/`、`web/`; 不碰 sdtm-rag 仓与部署机; README 的 KB 徽章与「当前 kb-…」不改 (定了版本日期再改). CLAUDE.md 的「KB 更新」路由词这次不适用.

## 2. 范围

| # | 项 | 做法 | 来源 |
|---|---|---|---|
| S1 | `VARIABLE_INDEX.md` 全量重新生成 | 生成器先输出到临时文件, 分类与 `CHECK_RECORD.md` §4.3 对得上后, 原样落盘, 不手改, 不改生成器 | 协调方裁定 (K-3 改法 1) |
| S2 | `ROUTING.md` / `INDEX.md` 的指针 | 脚本逐条核全部指针; 只改指错的, 不改措辞、不重排、不增删条目 | 协调方裁定 |
| S3a | MK 两格 en dash (`domains/MK/examples.md:52`、`:57`) + 登记行 `B-MK T-1` | `76-95%` → `76–95%`; 登记行的片段与备注同步 | 候选清单 |
| S3b | O67 `model/06_relationship_datasets.md:190` 一格 | 名称与同文件 §6.6 标题一致 | 候选清单 |
| S3c | O64 `domains/CE/examples.md:7`、`:70` 两行自拟标签 | 照 PDF p151 / p153 | 候选清单 |
| S3d | ~~O65 `domains/PP/examples.md:110` 重复指针~~ **已撤回** | 这一版不改, 文件与 `cd9b3bd0` 逐字节相同, 见 D8 | 候选清单; 协调方 2026-12-23 撤回 |
| S4 | 笔误登记表补两行 (K-1、O71 ①) | 知识库正文不动, 只登记原文如此 | 协调方裁定 |
| S5 | 文档小项 | 单独提交, 见 §4 step 7 | 协调方裁定 |

不收: TA 三个自拟标题、TT / TP 的 DOMAIN 格、SUPPQUAL 旁加说明、清单里标「不改」的.

## 3. 决策

| # | 决定 | 理由 |
|---|---|---|
| D1 | 指针判定分三类: **WRONG** (目标不存在 / 编号指到别的小节 / 标签内容不在所指小节) 与 **ROUTE** (说那里有某样东西, 实际没有) → 改; **LABEL** (编号与内容都对, 标签是译名或内容概括) → 只列不改 | 协调方 2026-12-23 答复本任务的提问 (bot 受托代裁): 第 49 / 54 行属指错, 改; 「§一 / §二 / §三」与第 179 行「§1.3 (Changes from v3.3)」不改 |
| D2 | 第 49 / 54 行改之前先核 VARIABLE_INDEX §3 的 147 个码 | 协调方要求. 结果 147 / 147 都能在引用它的域的 `spec.md` 末尾找到链接, 目标文件都在、都含该码 (`scripts/ct_link_check.py`) |
| D3 | CE `:70` 写成 `**Bone Fracture Assessment**`, 不写成 `**CRF**` | PDF p153 上这张表单没有 "CRF" 标签, 只有表单内标题; 这几个字在知识库里只出现在这一行, 换成 `**CRF**` 会丢 PDF 内容 (原子 `ig34_p0153_a0001`). `:7` 对应 p151, 标签就是 "CRF" |
| D4 | K-1 可以进登记表 | 表里已有同类「PDF 自身不一致、照录」的行 (`cat: obs`, 如 `T4R2 RELSPEC N-1`), 不是硬塞. 用新批名 `KB16`, id 不带 `T-n`, 免得被台账链按批名 + 编号匹配到 |
| D5 | 台账 (`coverage_ledger.wc.jsonl`) 不重写 | 改的都不是台账判定的内容; 用整链重跑证明标签零变化, 有变化再议 |
| D6 | Tier B 脚本只在沙箱里跑 (`scripts/tierb_sandbox.sh`), 仓库里的脚本不改 | 它们写死主检出的绝对路径, 在本工作区直接跑会读到没改过的知识库 (假绿), 或写进主检出. 对照: 沙箱在 `cd9b3bd0` 上重跑整链, 台账 md5 = `eef9bb14…` (与登记相同), T0 变异 ALL MATCH |
| D8 | 撤回 O65 (step 05 attempt 1 之后加) | 删掉那句指针会让 6 条 `relrec.xpt` 原子回退 (台账把目标文件记成了 PP, 真正的表在 PC), 与「fp 回退 0」「台账标签变化 0」不能同时满足. 协调方裁定 (bot 受托代裁): 撤回, 两个通过条件不放宽; 记录 `evidence/failures/step_05_attempt_1.md` |
| D9 | 审查之后再改 4 行: `ROUTING.md:56` (BDI-II → BPI)、`:60` (去掉「extensible 含义」), `INDEX.md:167` (去掉 PE、SR)、`:178` (去掉 BDI-II) | 都是「说那里有、实际没有」, 按 D1 属 ROUTE. 原脚本没有查这一类, 审查方发现, 主控逐条核实. 协调方裁定改, 并定为这一版对这两份文件的最后一批改动 |
| D7 | 索引里 `*` 有两种含义 (第 1 节 = 各域不一致; 第 2 节 CT 列 = 可能受控), 不加说明 | 要改生成器, 超出「脚本产物即最终内容」; 列进汇报 |

## 4. 步骤

| Step | 任务 | 角色 | 产出 |
|---|---|---|---|
| 0 | 基线: 沙箱对照、指针核对 (改前)、索引候选分类、既有校验在基线上的结果 | 主控 | `evidence/checkpoints/step_00_baseline.md` |
| 1 | 本 PLAN + 派单文 + 脚本先提交 | 主控 | 提交 1 |
| 2 | 改知识库文件 (撤回 O65、补改 `INDEX.md` 后为 6 个) + 登记表 3 行 | `executor` (opus) | `evidence/checkpoints/step_02_writer.md` |
| 3 | 审: 自己看 PDF 页, 不给它主控的结论 | `code-reviewer` (opus) | `evidence/checkpoints/step_03_review.md` |
| 4 | 规则 A 抽检 + `ROUTING.md` / `INDEX.md` 改动全量核 | `verifier` (opus) | `evidence/checkpoints/step_04_audit.md` |
| 5 | 闸: 旧基线对新知识库 (先证明没有回退) → 整链台账零变化 → 重建 T0 基线 → 变异; 链接、指针、索引、标题 diff、web 测试 | 主控 | `evidence/checkpoints/step_05_gates.md` |
| 6 | Chain D: `mapping.md` → `TRACEABILITY.md` → worklog | 主控 | — |
| 7 | 文档小项 (S5) + Chain B / C 注册 | 主控 | 单独提交 |
| 8 | `RETROSPECTIVE.md`, 汇报, 停下 | 主控 | — |

提交拆分: ① 计划与脚本; ② 知识库正文; ③ 登记表 + T0 基线 + Chain D; ④ 文档小项与注册. **②③ 里 MK 两格与登记行 `B-MK T-1` 互相依赖, 要退一起退.**

## 5. 验证

- **索引抽检 (规则 A)**: 从 629 个变动行 (去掉日期行) 抽 **N = 40**, 种子 **20261223**, 分层: 2 格 Type 全取、`—` → `*` 取 8、多码取 4、单码取 26. 样本只给位置与索引整行, 不给分类与规格的值; 判定人逐格 (6 格) 对各域 `spec.md`. 另有脚本全量核 (1,499 行 × 6 格, 解析器另写, 不用生成器的).
- **指针**: `scripts/pointer_check.py` 逐条核 + 残余检查 (含指针字样而没被认领的片段必须为 0); `scripts/pointer_mutate.sh` 每种形态各改坏一处, 都要变红.
- **通过条件**: 抽检错误 0; reviewer PASS; `live docs` = 42 不升; 指针 WRONG / ROUTE = 0; fp 回退 0; 台账标签变化 0; T0 变异 ALL MATCH.
- 任何一项不过: 归档 `evidence/failures/step_NN_attempt_X.md`, 改后重审.

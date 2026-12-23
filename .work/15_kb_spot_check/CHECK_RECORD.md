# 知识库三处疑点核对记录 (K-1 / K-2 / K-3)

> 状态: **核对完成, 知识库未改** (2026-12-22); §6 的 4 点都已裁定 (1 主人 2026-12-22; 2 协调方 2026-12-22; 3、4 协调方 2026-12-23, bot 受托代裁), 执行在 `.work/16_kb_next/`
> 分支: `kb-check/2026-12-22-k1-k3` (本地, 未 push, 未打 tag)
> 合入补记 (2026-12-22): 上一行与 §9 写的是合入前的状态。本分支已快进合入 main (`84a0d557`、`ce9afb08`) 并随 main 推送, 本地分支已删, 新目录已按 Chain C 注册; 裁定现状见 §6 各条后的补记与 `docs/PROGRESS.md` 15 行。正文其余部分没有改。
> 来源: 下游 sdtm-rag 2026-11-29 抽检记下的三处疑点; 主人 2026-12-22 同意做 "只读核对, 要改的先在本地攒着"
> 边界: 不 push / 不打 tag / 不建 Release / 不动 `releases/`、`web/`、站点 / 不触发下游

## 1. 结论一览

| # | 疑点 | 类别 | 知识库改不改 | 已有记录 |
|---|---|---|---|---|
| K-1 | SUPPQUAL 示例 1 第 2 行 QORIG = Derived 且 QEVAL = SPONSOR | 原文如此 (知识库 = PDF; 规则与示例在 PDF 里字面不合) | 不改 | 逐格核对有 (Tier B 两次), 但 "规则与示例不合" 这件事此前没人登记; 本次记为观察项 O72 |
| K-2 | ch08 正文 "COMBO 1" 与同例表格 COMBO1 | 原文如此 (PDF p430 自相矛盾) | 不改 | **已裁定**: 登记 `B-ch08 N-1` / `B-REL N-1`, 裁定 A4-7 / A4-8 = A (照录) |
| K-3 | VARIABLE_INDEX 里 RFSTDTC / RFENDTC 的 Type = DateTime, DM spec 是 Char | 派生文件过期 (索引由脚本从 `spec.md` 生成, Tier B 改了 spec 之后没重生成) | 先不改, 等裁定 (§5 三个改法) | spec 一侧已裁定 (Tier B S-SPEC1: 以 PDF 为准 = Char); 索引一侧没有记录 |

三处都不需要改知识库正文。分支上只有本记录、一条观察项和独立复核原文。

## 2. K-1: SUPPQUAL 的 QEVAL 规则与示例

### 2.1 原文与知识库

| 内容 | PDF (SDTMIG v3.4) | 知识库 | 是否一致 |
|---|---|---|---|
| 规则 (正文) | p432: "For objective data, the value in QEVAL will be null. For subjective data, the value in QEVAL should reflect the role of the person or institution assigning the value (e.g., "SPONSOR", "ADJUDICATION COMMITTEE")." 前一句把 objective 定义为 "values are collected or derived algorithmically", subjective 为 "attributions where values are assigned by a person or committee" | `domains/SUPPQUAL/assumptions.md:9`; `chapters/ch08_relationships.md:189` | 逐字一致 |
| 规则 (规格表 QEVAL 行) | p432: "Used only for results that are subjective (e.g., assigned by a person or a group). Should be null for records that contain objectively collected or derived data." | `domains/SUPPQUAL/spec.md:88-95`; `chapters/ch08_relationships.md:210` | 逐字一致 |
| 规格表 QORIG 行 | p432: "…QORIG is used to indicate the origin of this data. Examples: "CRF", "Assigned", "Derived"." | `domains/SUPPQUAL/spec.md:79-86` | 逐字一致 |
| 示例 1 第 2 行 | p433 suppae.xpt Row 2: QNAM AETRTEM / QLABEL Treatment Emergent Flag / QVAL N / **QORIG Derived / QEVAL SPONSOR** | `domains/SUPPQUAL/examples.md:16`; `chapters/ch08_relationships.md:239` | 逐格一致 |

Tier B 已两次逐格核过这张表 (含对渲染页): `.work/10_tier_b_repair/evidence/checkpoints/t2_B-SUPPQUAL_review.md:48` ("一致")、`t2_B-SUPPQUAL_audit.md:56` ("QEVAL SPONSOR — 全一致")。那两次核的是 "知识库是否等于 PDF", 没有人提过规则与示例之间的出入。PDF 笔误登记里没有这一条 (`grep -n QEVAL .work/10_tier_b_repair/work/t2_pdf_typo_registry.jsonl` 无命中)。

### 2.2 给主人的说明 (不看 PDF 也能读)

**规则怎么写。** SUPP-- 数据集里每条记录有两个相关的栏: QORIG 说这个值从哪来 (CRF 收集 / Derived 推导 / Assigned 指定), QEVAL 说是谁做的评估。SDTMIG v3.4 在两个地方给了同一条规则: 数据分客观和主观两种; 客观数据 = 收集来的, 或按算法推导出来的, QEVAL 留空; 主观数据 = 由某个人或委员会判定的 (原文叫 attribution), QEVAL 填判定者的角色, 例如 SPONSOR、ADJUDICATION COMMITTEE。

**示例怎么写。** 紧接着的官方示例 (§8.4.3 Example 1) 有两行。第 1 行是 CRF 收集的值, QEVAL 空, 符合规则。第 2 行是 "是否治疗期间出现的不良事件" 标记 (AETRTEM = N), QORIG 写 Derived, QEVAL 写 SPONSOR。

**出入在哪。** 按字面, Derived 就是推导出来的, 属于客观数据, QEVAL 应该空; 这一行却填了 SPONSOR。所以第 2 行的两个格子和规则对不上: 要么 QEVAL 不该填, 要么 QORIG 不该写 Derived (如果是申办方人为判定, 按 QORIG 自己给的三个例值, 更贴切的是 Assigned)。

**能不能读通。** 能找到一种说得过去的读法, 但要靠推测: 规则真正的分界是 "客观还是主观", 不是 QORIG 填什么。同一页的规则正文自己就把 SPONSOR 列为主观评估者的例子, 又拿 "不良事件是否治疗期间出现" 当作 "由研究者和独立裁定者各自判定" 的例子 (AETRTEMI / AETRTEMA)。照这个读法, 示例想表达的是 "申办方判定的标记", QEVAL = SPONSOR 说得通, 只是 QORIG 写成 Derived 不严谨。原文没有任何一句话这样解释, 这是读者替它圆的。另外, 原文各处说这条规则的力度也不一样: §8.4 正文写 "will be null", 规格表写 "Should be null", 而 §4.5.4 (p56) 只写 QEVAL "is not required when the data are objective" (不要求填, 没说必须空)。

**是不是知识库抄错了。** 不是。知识库这一行与 PDF p433 逐格相同, Tier B 两次对照渲染页核过, 这次又对了一遍文本层, 独立复核者也看了渲染页 (§7)。

**是不是 v3.4 才有的。** 不是。仓里的 SDTMIG v3.2 日英对照版 (`source/cdisc/SDTM_IG_3_2 _JPN_Final.pdf` p679) 同一示例同一行就是 DERIVED / SPONSOR; SDTM v2.0 模型文档 (`source/cdisc/SDTM_v2.0.pdf`, 知识库 `model/06_relationship_datasets.md:78`) 的 QEVAL 规则也是同一句。也就是说, 这条规则和这个示例至少从 v3.2 起就并排放着。v3.2 里出入还更明显: 当时的规则正文多一个括注 "For subjective data (when QORIG="ASSIGNED")" (p673), 明说 QEVAL 对应的是 Assigned, 而同一节的示例有 3 行 DERIVED / SPONSOR (p678 suppdm 的 ITT、PPROT 两行, p679 这一行)。v3.4 删掉了那个括注和 suppdm 示例, 留下了这一行。

**在整本 IG 里是不是孤例。** 是。把知识库里所有同时带 QORIG、QEVAL 两列的 SUPP-- 示例表数了一遍 (90 行, 含 ch04 / ch08 与域文件的重复): QORIG = Derived 的只有这一行 (在 ch08 和 SUPPQUAL 各出现一次); 其余填了 QEVAL 的 4 行 QORIG 都是 CRF (ch04 的 3 行 ADJUDICATION COMMITTEE, 对应 PDF p57; FT 的 1 行 INVESTIGATOR), 没有第二个 "Derived + 非空 QEVAL"。这 4 行同时说明原文自己也不把 "QEVAL 非空" 和 "QORIG = Assigned" 绑在一起。省略了列的示例表不在这个计数里。

**没查的。** 没有查 CDISC 是否就这一处发过勘误, 也没有查 v3.4 之后的版本是否改了这个示例 (仓里没有这些文件, 本次不联网)。所以这里只说 "v3.4 原文的规则与示例字面不合", 不说 "CDISC 写错了"。

**对问答站抽检意味着什么。** 问答站如果被问到 "推导出来的补充限定值 QEVAL 填什么", 按规则答 "留空" 是对的; 如果它引用示例 1 第 2 行说 "Derived 也可以填 SPONSOR", 它引用的也是原文。两种回答都有原文依据, 抽检不能把其中一种直接判错。可选的处理 (主人定, 这里不替选):

- **A. 抽检口径上认 "原文如此"**: 这一题两种答法都算对, 或把这一题从判分里拿掉; 知识库不动。
- **B. 在知识库示例旁加一条 KB note** (本仓已有 `> KB note (not in SDTMIG): …` 的写法): 写明这一行与 §8.4 规则字面不合、知识库照录原文、规则以 §8.4 正文与规格表为准。这样问答站检索到示例时会连带读到提示。代价: 改 2 个文件各 1 行 (`domains/SUPPQUAL/examples.md`、`chapters/ch08_relationships.md`), 要走 Chain D 并发一版 KB; note 的措辞等于替 CDISC 做了解读, 需要主人认可这句话。
- **C. 两样都做**: 先按 A 处理抽检, B 攒到下一版知识库。

### 2.3 登记

- 已登记为观察项 **O72** (`.work/10_tier_b_repair/work/out_of_scope_findings.md` 末行), 与 O71 ① 同一种记法 (原文疑点, 知识库照录, 只记录)。
- **没有**往 `t2_pdf_typo_registry.jsonl` 加行。原因: 那张表参与 Tier B 台账的匹配 (`scripts/t3/t3_errata_build.py`、`t3_writeback.py`), `HANDOFF.md` 写明改它之后要走 writer → reviewer 并重建 T0 变异基线; 为一条 "只记录" 的观察去动台账链不划算。如果裁定要进登记表, 建议的行 (比照第 274 行 `T4R2 RELSPEC N-1` 的写法):

```json
{"batch": "KB-CHECK-20261222", "id": "K-1 SUPPQUAL N-1", "kb_file": "knowledge_base/domains/SUPPQUAL/examples.md", "kb_line_now": 16, "kb_text_span": "| Derived | SPONSOR |", "pdf_page": 433, "pdf_value": "ig34 p433 Ex1 suppae Row 2 QORIG Derived + QEVAL SPONSOR; p432 正文与规格表: 客观 (收集或推导) 数据 QEVAL 为空", "kb_value": "照录", "handling": "照录", "basis": "PDF 自身不一致: p432 规则与 p433 示例; KB 照录, 不改", "cat": "obs", "span_count_in_file": 1}
```

## 3. K-2: RELREC Example 3 的 "COMBO 1" 与 COMBO1

| 内容 | PDF p430 | 知识库 | 是否一致 |
|---|---|---|---|
| 正文句 | "…using CMGRPID = “COMBO 1”, allowing the relationship among these 5 records…" (有空格) | `chapters/ch08_relationships.md:135`; `domains/RELREC/examples.md:42` | 一致 |
| 表格 Row 2 IDVARVAL | `COMBO1` (无空格) | `chapters/ch08_relationships.md:142`; `domains/RELREC/examples.md:49` | 一致 |

已有裁定, 链条:

1. 登记: `t2_pdf_typo_registry.jsonl` 第 229 行 `B-ch08 N-1`、第 150 行 `B-REL N-1 (RELREC 副本)`, 处理 = "照录+T4", 依据 = "PDF 自相矛盾"。
2. 批内复审: `evidence/checkpoints/t2_B-ch08_review.md:41` — "PDF 自相矛盾照录 … (均不可由 PDF 确定) ✓"。
3. 提交裁定: `evidence/checkpoints/t4_user_decisions.md` §1 A4 组 A4-7 / A4-8, 选项 A = 维持照录, B = 改成 COMBO1。
4. 裁定结果: 同文件 §000 U-7 行 "A4 = A" (2026-11-27 委托代裁), 主人同日追认整份委托 (`evidence/checkpoints/t4_owner_confirmation.md`)。层级如实说: A4-7 / A4-8 两行的 "用户选" 栏是空的, 生效依据是整组代裁加主人对委托的整体追认, 不是主人逐条选的 (该确认文件自述了这个局限)。

结论: 原文如此, 维持照录, 不重复劳动。下游抽检可直接引用这条裁定。

## 4. K-3: VARIABLE_INDEX 的 RFSTDTC / RFENDTC Type

### 4.1 三个来源各写什么

| 来源 | RFSTDTC / RFENDTC 的 Type | 依据 |
|---|---|---|
| PDF p63 (DM 规格表) | **Char** | 文本层两行 Type 列均 "Char"; Tier B 对渲染页核过 (`t2_S-SPEC1_review.md:37`) |
| 本机的 xlsx `SDTMIG_v3.4.xlsx` Variables 表 | **DateTime** | 全表 1,917 行里只有这两行是 DateTime (Char 1,579 / Num 336 / DateTime 2); 同文件 ReadMe 说 Type 只有 Char / Num。注意这份 xlsx 不是原封文件: 元数据显示 2026-04-13 在本机另存过, Variables 表 D1 表头是 `CM` (应为 Dataset Name), 所以不能断言 DateTime 出自 CDISC 发布的原件 |
| `knowledge_base/domains/DM/spec.md:44` / `:53` | Char | Tier B S-SPEC1 (提交 `3a3b7240`) 由 DateTime 改为 Char |
| `knowledge_base/VARIABLE_INDEX.md:430-431` | DateTime | 文件头 "Generated: 2026-08-07", 之后没重生成 |

### 4.2 口径来源

- 索引**不是**从 xlsx 生成的, 是 `.work/04_optimization/scripts/generate_variable_index.py` 读 63 个 `domains/*/spec.md` 生成的。
- spec.md 最初由本机这份 xlsx 生成, 所以带了它的 DateTime; 索引 2026-08-07 生成时照抄。
- Tier B S-SPEC1 (2026-11) 逐字段对 PDF, 发现 xlsx 与 PDF 不一致, 按 "以 PDF 为准" 把 spec 改成 Char (`t2_S-SPEC1.md:39`, `t2_S-SPEC1_review.md:37`)。
- Tier B 扫描批的规则禁止碰 INDEX / ROUTING / VARIABLE_INDEX (`subagent_prompts/t2s_scan_writer_v1.0.md:14`), 收尾时也没有安排重生成。所以索引停在旧值。

结论: Type 该是什么已经裁定过 (Char), 现在的问题是派生文件过期。

### 4.3 重生成会动多少

把生成器输出指到临时文件后与现文件比 (命令见 §8): 2,017 行里 630 行不同, 全部在第 2 节 "Domain-Specific Variables"; 第 1 节 (24 个共用变量) 和第 3 节 (CT 交叉引用, 147 个码表) 一行不变。

| 列 | 模式 | 行数 | 成因 |
|---|---|---|---|
| 文件头 | Generated 日期 | 1 | — |
| Type | DateTime → Char | 2 | S-SPEC1 改 DM spec (= K-3) |
| CT | `C66742` → `(NY) C66742` (单个码表加 PDF 短名) | 510 | Tier B S-CT (提交 `44fb0421`) 给 spec 的 CT 格加了 PDF 的码表短名 |
| CT | 同上, 一格多个码表 (2 / 3 / 5 个) | 10 | 同上 |
| CT | `—` → `*` | 107 | Tier B 给 "可能受控" 的变量补了 PDF 的星号 |

Label / Role / Core 三列 0 差异。也就是说除了 K-3 这 2 格, 索引与 spec 之间没有别的实质出入; 另外 627 格是 CT 列的写法跟着 spec 变了。

### 4.4 三个改法 (等裁定, 本次都没做)

| 改法 | 做什么 | 索引改动 | 要注意 |
|---|---|---|---|
| **1. 全量重生成** | 直接跑生成器 | 630 行 | CT 列写法变了 (多了短名和 `*`)。下游 sdtm-rag 有测试钉住这个文件 (生成器注释提到 `scripts/tests/test_kb_crossref_completeness.py`, 钉的是第 3 节, 第 3 节不变; 但那边是否还有读第 2 节 CT 列的代码, 本仓看不到, 要在 sdtm-rag 一侧确认)。`*` 在索引第 1 节已有含义 (各域取值不一致), 到第 2 节 CT 列又表示 "可能受控", 同一文件两种含义, 需要在生成器的 "How to Use" 里加一句说明 |
| **2. 生成器里把 CT 格归一后再生成** | 改生成器: 去掉 `(XX) ` 短名、`*` 写回 `—`, 再重生成 | 3 行 (2 格 + 日期) | 索引的 CT 列继续保持 "只放 C-code" 的旧写法, 与 spec 的写法不同是有意的; 生成器多一段归一逻辑, 要有测试 |
| **3. 手改 2 格** | 直接改 `:430-431` | 2 行 | 违反文件头 "do not edit manually"; 文件头日期不变, 下次有人全量重生成时 CT 列的 627 格会一次冒出来 |

初步建议: 改法 2 或 1 都可以, 取决于索引的 CT 列想不想跟 spec 一样带短名 — 这是口径选择, 留给协调方 / 主人。不建议改法 3。

### 4.5 影响面

- 知识库内: 只有 `VARIABLE_INDEX.md` 一个文件; `ROUTING.md`、`INDEX.md` 不含 Type。
- 已发布的平台包: `releases/v1.6/self_deploy/` 四个包里都带着旧值 (`claude_skill/…/kb/VARIABLE_INDEX.md:430-431`、`notebooklm/uploads/41_variable_index.md:445-446`、`chatgpt/uploads/01_navigation.md:841-842`、`gemini/…/01_navigation_and_quick_reference.md:5195-5196`)。本次不动 `releases/`; 索引改了之后要不要重生四包, 属于下一次发版的事。
- 网站: 读 `releases/v1.6/`, 同上。
- 下游 sdtm-rag: 钉在 `kb-2026.11.28`, 那个 tag 里索引就是 DateTime、spec 是 Char (`git show kb-2026.11.28:knowledge_base/VARIABLE_INDEX.md | sed -n '430,431p'`), 所以它抽检看到的出入是真实的, 改索引并发新 KB tag 之后才会消失。知识库自该 tag 以来没有改动 (`git diff --shortstat kb-2026.11.28 HEAD -- knowledge_base` 为空)。

## 5. 下一版知识库的候选清单 (只列, 没改)

来源: `.work/10_tier_b_repair/RETROSPECTIVE.md` "已知局限 · 记为后续的"、`HANDOFF.md` 最后一节、`work/out_of_scope_findings.md`。位置与现状都按今天的文件重新看过, 不是抄旧记录。

每个标 "改" 的项除了表里写的行数, 都还有一笔固定开销: `HANDOFF.md` 最后一节规定以后改知识库要走正常批流程 (writer → reviewer) 和 Chain D, 之后重建 Tier B 的 T0 变异基线; 发版时再加 KB tag、Release、通知 sdtm-rag。几项攒在一批里做, 这笔开销只付一次。"估计改动" 一栏另外写明了会不会牵动 PDF 笔误登记表 (登记表按 `kb_text_span` 和 `kb_line_now` 定位知识库, 文字或行号变了要同步改登记行)。

| # | 位置 | 现状 | 初步判断 | 估计改动 |
|---|---|---|---|---|
| K-3 | `VARIABLE_INDEX.md:430-431` | 见 §4 | 改 (改法待定) | 3 行或 630 行, 1 文件; 登记表里没有这个文件的条目 |
| K-1 note | `domains/SUPPQUAL/examples.md:16`、`chapters/ch08_relationships.md:239` | 见 §2 选项 B | 看主人选 | 2 文件各加 1 行 (连空行各 2 行); 会让后面的行号下移, 要同步登记表里 `SUPPQUAL/examples.md` 的 2 条 (`B-SUPPQUAL T-1` / `T-2`) 和 `ch08` 第 239 行之后的 6 条 (`B-ch08 T-5` ~ `T-9`、`N-2`) 的 `kb_line_now` |
| MK en dash | `domains/MK/examples.md:52`、`:57` | 这两格写 `76-95%` (连字符); PDF p293 是 `76–95%` (en dash)。同表 `:51` / `:55` / `:60` 已经是 en dash, 现在是半改状态 (旧记录说 "全表连字符" 已过期) | 改 (按 U1 "排版字符照 PDF"; 代裁 Q3 当时只是 "本次不改, 记后续") | 2 格, 1 文件, **外加登记表 1 行**: `B-MK T-1` 的 `kb_text_span` 是 `MODERATE-SEVERE; 76-95% LOSS OF JOINT SPACE` (含连字符), 改成 en dash 后这个片段在知识库里就找不到了, 登记行要一起改, 并按 HANDOFF 走台账那套流程 |
| O67 | `model/06_relationship_datasets.md:190` | KB 自写汇总表写 "AP Related Subjects", 同文件 6.6 标题是 "Associated Persons Relationships" | 改 (KB 自写内容, 与自己的标题不一致) | 1 格; 登记表里没有这个文件的条目 |
| O64 | `domains/CE/examples.md:7`、`:70` | `**CRF: CE Example 1 — Prespecified Clinical Events**`、`**CRF: CE Example 3 — Bone Fracture Assessment**` 是 KB 自拟标签; PDF p151 的标签只有 "CRF", p153 是表单内标题 "Bone Fracture Assessment"; 同型的 `:39` 已改成 `**CRF**` | 改 (与已改的 :39 统一) | 2 行原位改, 行号不动; 同文件的 3 条登记 (`B-CE T-1` / `T-2` / `T-3`) 片段不在这两行上 |
| O65 | `domains/PP/examples.md:110` 与 `:112` | 两行指向同一处 (PC examples), 内容重叠 | **暂不改** (2026-12-23 协调方裁定, 原判断是「改」): 6 条 `relrec.xpt` 原子的目标文件在台账里记成了 PP/examples.md, 真正的表在 PC/examples.md, 只有 :110 这句碰巧带这个词, 一删就回退。等哪次本来就要改台账时, 和目标文件的更正一起做。见 `.work/16_kb_next/evidence/failures/step_05_attempt_1.md` | 删 1 行 (连空行 2 行); 同文件 4 条登记都在第 16-92 行, 在删除点之前, 行号不受影响 |
| O66 / O71 ③ | `domains/TA/assumptions.md:80` / `:90` / `:94` | `### §7.2.1 Trial Arms (TA) – Description/Overview` / `– Specification` / `– Example 2` 是 KB 自拟或合并两级的标题 | 可改可不改: 改了更贴 PDF, 但标题是检索锚点, 改前要通知 sdtm-rag (上一轮标题变动影响过 8 个文件) | 3 个标题 |
| O63 | `chapters/ch02_fundamentals.md:133` / `:158` / `:167` / `:178` | 4 个 KB 自拟 `###` 标题 (PDF §2.7 同位置只有正文句) | 不改 (规格 §2.15 认可为导航标题); 可以补一条 KB note 说明是自拟 | 0, 或加 1 行 note |
| O71 ① | `domains/CP/examples.md:305` | "at runtime to for measuring", PDF p220 原文如此, 疑似多一个词, 没进登记表 | 不改 (照录); 是否补登记与 K-1 同一个问题 (§6 第 3 点) | 0 |
| O71 ② | `domains/TS/assumptions.md:73` 起的 NullFlavor 表 | 表头是 KB 自拟 (PDF p424 没有列标题) | 不改 (Markdown 表必须有表头); 可以补 KB note | 0, 或加 1 行 note |
| O68 | `domains/DI/assumptions.md:10` | `## DI – Description/Overview (§9.1)` 是 KB 自拟标题 | **不改** — 主人 2026-11-27 已定 (问题 6 = A: 补登记, 不改 KB) | 0 |
| O69 | 域文件首行 `# 域代码 — 域名` | 不带 PDF 节号, 用 em dash | **不改** — 主人已定为认可的 KB 写法 | 0 |
| O70 | `domains/EG/examples.md` 25 行、`domains/RE/examples.md` 1 行 | 省略列写 `...`, PDF 是 `…` | **不改** — 主人 2026-11-27 已定 (问题 8 = A: 接受现状) | 0 |
| TT / TP 的 DOMAIN 格 | `model/05_study_level_data.md:102`、`:122` | DOMAIN 行第 6 格写 `"TT"` / `"TP"`, 挂在 `Usage Restrictions` 列下 (PDF 该格为空; 表上 KB note 已写明是例外) | 可改 (清空这 2 格并改 note), 但 sdtm-rag 读这一格是否为空, **改前必须先与 sdtm-rag 协调** (主控决定 M-2 的原话) | 2 格 + 2 行 note |

不属于知识库内容、所以不进这张表的两项:

- **D1 的折行边界**: 是判定口径问题 (代码值内部的空格恰好落在 PDF 折行处时, "空白归一" 与 "值类逐字符" 哪条优先), 等主人补一句话; 涉及的是台账标签, 不是知识库文字。同一类歧义在知识库里的实例: `MK/examples.md:52` 写 `MODERATE-SEVERE;`, PDF p293 第 2 行在连字符后折行 (`MODERATE- SEVERE;`), 折行处有没有空格判不了; 已登记 (`B-MK T-1` / `B-MK T-2`), 对应原子 `ig34_p0293_a038` 主人已定 "维持 PDF_TYPO 并写明无法判定" (B1), 知识库两种读法下都对。
- **约 80 条 "标签级别" 项**: 是台账里 EXACT / EQUIVALENT / ATOM_ERR 之间的级别, 内容都成立, 不涉及知识库文字。

## 6. 需要裁定的点

1. **K-1 抽检怎么办** (主人): §2.2 的 A / B / C。
   - **主人已定 (2026-12-22): A, 知识库不动。** 渠道: 协调方 (bot「sdtm-rag开发」) 的待办项「知识库三处疑点对照 PDF 核对」上的选项回复, 经协调方消息转达; 登记者没有在别处看到原文, 照消息所引登记, 登记时间 2026-12-22T08:47:46Z。
     - 问题 (逐字): 「SUPPQUAL 示例与规则字面不合（CDISC 原文如此），抽检和知识库怎么处理？」
     - 主人的回答 (逐字): 「A 知识库不动，抽检口径写明原文如此」
     - 协调方给主人看的选项 A 原文 (逐字): 「知识库不动。抽检口径写明「原文如此」：按规则答「留空」和按示例答「可以填 SPONSOR」都算有依据；回答自己加的定性照旧从严。这和第二处的处理一致。」
     - 另两个选项 (协调方消息所述): C 先按 A，下一版知识库在这个示例旁加一句事实性说明；B 现在就为这一句说明发一版知识库。
     - 落实: 知识库正文未动, 没有加 KB note。抽检口径由下游 sdtm-rag 在重抽之前登记 (协调方说明; 不在本仓)。
2. **K-3 用哪个改法** (协调方 / 主人): §4.4 的 1 / 2 / 3; 以及索引改了之后 `releases/v1.6` 四包要不要跟着重生。
   - **下游 sdtm-rag 的回答 (2026-12-22)**: 经协调方消息转达, 登记时间 2026-12-22T08:51:21Z。协调方说明: 由 sdtm-rag 检索修复那条线的 worker 读代码后给出, 依据在 sdtm-rag 分支 `fix/retrieval-gaps-f1-f2` 的 `.work/13_retrieval_gaps/evidence/checkpoints/stage1_report.md` 第 11 节, 该分支尚未推送。登记者没有看到那份报告, 以下四条照协调方消息登记 (2026-12-23 补记: 该分支已合入 sdtm-rag 公开的 main, 报告可在 `https://github.com/hakupao/sdtm-rag/blob/main/.work/13_retrieval_gaps/evidence/checkpoints/stage1_report.md` 第 11 节看到; 对照过, 下面四条与它一致):
     - sdtm-rag 没有任何代码解析 `VARIABLE_INDEX.md` 第 2 节的 Type 列或 CT 列。第 2 节每个域的小节被整段切成一块, 这两列只作为 63 个域表块的正文进入 embedding 和 BM25。
     - 它的元数据、结构化事实段、映射表都来自各域的 `spec.md`, 不读这个文件; 两种 CT 写法它的规格解析器都认。
     - 两种改法都不会让它的解析或元数据出错, 代码都不用改。但只要文件有字节变化, 知识库指纹就变, 都要走一遍「KB 更新」。
     - 全量重新生成会让 63 个域表块的正文和向量都变, 对检索的影响没有实测, 要建候选库跑闸才知道; 归一后再生成只有 DM 的域表块变化。
   - **K-3 改法的裁定 (2026-12-22): 改法 1, 全量重新生成索引; 现在不执行。** 裁定人是协调方 (bot 受托代裁), **不是主人**; 主人可推翻。以下照协调方消息登记:
     - 选改法 1, 让索引如实跟随各域规格。理由: 规格已按「以 PDF 为准」改过, 索引是它的派生文件; 改法 2 会让索引的 CT 列继续停在旧写法上 (包括 107 格本该是 `*` 却写成 `—`), 等于有意保留一处已知的过期内容。
     - 现在不执行。放进下一版知识库的那一批里做, 和候选清单 (§5) 里的其他小改一起走一次批流程、Chain D 和基线重建。
     - 验证办法: 下一版发版时, sdtm-rag 的「KB 更新」会建候选库并跑检索闸。如果闸因为域表块的变化而退步, 再退回改法 2 (Type 两格照改, CT 列归一)。
     - 手改两格 (改法 3) 不采用。
     - 索引改了之后 `releases/` 里的平台包要不要重生, 属于下一版发版时的事, 届时由主人定。
     - 另外建议 (只记录, 这次不做): 以后凡是改 `spec.md` 的批次, 收尾清单里加一步「重跑索引生成器并比对」。
     - 现状: 知识库正文与 `VARIABLE_INDEX.md` 都没有动, 索引第 430-431 行的 Type 仍是 DateTime。
3. **K-1 (以及同类的 O71 ①) 要不要进 `t2_pdf_typo_registry.jsonl`** (协调方): 现在只记了观察项 O72; 进登记表要走 Tier B 的 writer → reviewer 并重建 T0 基线。
   - 补记 (2026-12-22; 协调方裁定, bot 受托代裁): 第 2 点 K-3 的改法由协调方定, 先等 sdtm-rag 确认它是否读索引的 Type / CT 列, 确认之前不重新生成索引、不发版; 第 3 点与下面第 4 点留到真要出下一版知识库时再定。(同日稍后 sdtm-rag 已回答, 协调方已就第 2 点裁定, 见第 2 条后的登记。)
   - 补记 (2026-12-23; 协调方裁定, bot 受托代裁): 第 3 点 = 进登记表, K-1 与 O71 ① 各一行, 知识库正文不动。
4. **§5 候选清单里哪些进下一版** (主人): 标 "改" 的 5 项 (K-3、MK、O67、O64、O65) 合计约 1 个索引文件 + 6 处小改 + 登记表 1 行, 外加一次批流程 / Chain D / T0 基线重建; 标 "可改" 的 2 项 (TA 标题、TT / TP 格) 要先和 sdtm-rag 协调。
   - 补记 (2026-12-23; 协调方裁定, bot 受托代裁, 不是主人逐条选定): 标 "改" 的 5 项都收 (O65 同日稍后撤回, 见 §5 该行), 另加 `ROUTING.md` / `INDEX.md` 的错误指针; TA 标题、TT / TP 格、SUPPQUAL 旁加说明、标 "不改" 的都不收。执行记录 `.work/16_kb_next/PLAN.md`。O64 的 `:70` 按 PDF p153 改成表单标题 `**Bone Fracture Assessment**`, 不是 `**CRF**`。

## 7. 独立复核 (规则 D)

- 复核者: subagent_type `verifier` (opus), 与写本记录的会话不同角色、不同上下文。原文: `evidence/review_verifier.md`。
- 给它的: 三处的 PDF 页码 / xlsx 表名 / 知识库 file:line / 生成器路径 / 已有记录的 4 个文件路径, 以及四个问题 (知识库是否等于原文、原文是否自洽、归哪一类、有没有已有记录)。**没给**: 本记录的任何结论、归类、取证结果。它自己渲染并看了 p63 / p430 / p432 / p433。
- 结论对照:

| # | 本记录 | 复核者 | 是否一致 |
|---|---|---|---|
| K-1 | 原文如此, 不改; 此前未登记 | 甲 (知识库照录正确, 原文规则与示例字面不合); 未找到登记或裁定 | 一致 |
| K-2 | 原文如此, 不改; 已裁定 | 甲; 已登记并经代裁 "A4 = A" | 一致 |
| K-3 | 派生文件过期, 先不改 | 丙 (索引过期, 生成器逻辑没错); 630 行差异的分类与 §4.3 逐项相同, 无模式外的行 | 一致 |

- 复核者多查到、已并入正文的 (下面前三条本会话都对原文复跑过, 命令在 §8 末尾; 第四条是复核者自己的实验, 本会话没有重做):
  - K-1: §4.5.4 (p56) 的 "is not required"; v3.2 规则正文的括注 "(when QORIG="ASSIGNED")" 与 suppdm 的两行 DERIVED / SPONSOR; p57 的 CRF + ADJUDICATION COMMITTEE。→ §2.2
  - K-2: A4-7 / A4-8 的 "用户选" 栏为空, 裁定层级是整组代裁 + 主人整体追认。→ §3
  - K-3: 本机 xlsx 另存过, 不能断言 DateTime 出自 CDISC 原件; `*` 在索引里会有两种含义。→ §4.1 / §4.4
  - K-3: 它用各历史提交的 spec 重跑生成器, 确认索引与 spec 的差异是 2026-11-26 两个 Tier B 提交 (`3a3b7240`、`44fb0421`) 带来的, 2026-08-07 时两者只差日期行。
- 分歧 (1 处, 属建议不属事实): K-3 的改法, 复核者倾向全量重生成 (§4.4 改法 1), 本记录没有在改法 1 / 2 之间替裁定方选。
- 复核者自述没核到的: CDISC 是否发过勘误或后续版本是否改过 (三处都没查); CDISC 原始 xlsx (本机没有); 索引重生成后平台包脚本 `.work/14_platforms_kb_refresh/work/regen.sh` 是否照常 (没试跑); sdtm-rag 是否解析索引第 2 节的 CT 列 (不在本仓)。
- 独立性说明: 复核期间本会话已在工作区写了 O72 和本目录, 复核者报告它的一次检索带出了 O72 被截断的位置栏, 没有打开这两处内容; 它的 K-1 "未登记" 指 O72 之前的状态。

## 8. 复跑命令

在仓库根目录执行; `$S` 是任意临时目录。

```bash
PDF="source/cdisc/SDTMIG v3.4 (no header footer).pdf"

# K-1 规则 (p432) 与示例 (p433)
pdftotext -layout -f 432 -l 432 "$PDF" - | grep -n -A2 "For objective data"
pdftotext -layout -f 432 -l 432 "$PDF" - | grep -n -A4 "QORIG \|QEVAL "
pdftotext -layout -f 433 -l 433 "$PDF" - | grep -n -B4 -A1 "AETRTEM Treatment"
sed -n '16p' knowledge_base/domains/SUPPQUAL/examples.md
sed -n '239p' knowledge_base/chapters/ch08_relationships.md
# K-1 旁证: v3.2 同一示例; v2.0 同一规则
pdftotext -layout -f 679 -l 679 "source/cdisc/SDTM_IG_3_2 _JPN_Final.pdf" - | grep -n "AETRTEM"
pdftotext -layout source/cdisc/SDTM_v2.0.pdf - | grep -n -A3 "QEVAL  *Evaluator"

# K-2 (p430)
pdftotext -layout -f 430 -l 430 "$PDF" - | grep -n "COMBO"
grep -n "COMBO 1\|COMBO1" knowledge_base/chapters/ch08_relationships.md knowledge_base/domains/RELREC/examples.md
grep -n '"B-ch08 N-1"\|"B-REL N-1' .work/10_tier_b_repair/work/t2_pdf_typo_registry.jsonl
grep -n "A4-7\|A4-8\|A4 = A" .work/10_tier_b_repair/evidence/checkpoints/t4_user_decisions.md

# K-3: PDF p63; KB 两处; 生成器输出到临时文件后比对 (不带参数会覆盖 KB 文件, 不要那样跑)
pdftotext -layout -f 63 -l 63 "$PDF" - | grep -n "^RFSTDTC\|^RFENDTC"
sed -n '430,431p' knowledge_base/VARIABLE_INDEX.md
grep -n -A3 "^### RFSTDTC\|^### RFENDTC" knowledge_base/domains/DM/spec.md
python3 .work/04_optimization/scripts/generate_variable_index.py "$S/VARIABLE_INDEX.candidate.md"
diff knowledge_base/VARIABLE_INDEX.md "$S/VARIABLE_INDEX.candidate.md" | grep -c '^<'    # 630
git log -S'**Type:** DateTime' --oneline -- knowledge_base/domains/DM/spec.md            # 3a3b7240 (改成 Char) 与 8a885388 (初始提交)

# MK en dash (p293)
pdftotext -layout -f 293 -l 293 "$PDF" - | grep -n "76.95%\|51.75%"
grep -n "76-95%\|51–75%\|26–50%" knowledge_base/domains/MK/examples.md | cut -c1-120
```

xlsx 的两行 (本机 python3 没有 openpyxl, 用标准库读):

```bash
mkdir -p "$S/x" && (cd "$S/x" && unzip -o -q "$OLDPWD/source/cdisc/SDTMIG_v3.4.xlsx") && python3 -I - "$S/x" <<'EOF'
import sys, collections, xml.etree.ElementTree as ET
d = sys.argv[1]; M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
ss = [''.join(t.text or '' for t in si.iter(M + 't')) for si in ET.parse(d + '/xl/sharedStrings.xml').getroot().findall(M + 'si')]
rows = []
for r in ET.parse(d + '/xl/worksheets/sheet2.xml').getroot().iter(M + 'row'):
    vals = []
    for c in r.findall(M + 'c'):
        v = c.find(M + 'v')
        vals.append('' if v is None else (ss[int(v.text)] if c.get('t') == 's' else v.text))
    rows.append(vals)
h = rows[0]; t = h.index('Type'); n = h.index('Variable Name')
print(collections.Counter(r[t] for r in rows[1:] if len(r) > t))   # Char 1579 / Num 336 / DateTime 2
print([(r[n], r[t]) for r in rows[1:] if len(r) > t and r[t] == 'DateTime'])
EOF
```

复核后并入的几条事实:

```bash
PDF="source/cdisc/SDTMIG v3.4 (no header footer).pdf"; J="source/cdisc/SDTM_IG_3_2 _JPN_Final.pdf"
pdftotext -layout -f 56 -l 56 "$PDF" - | grep -n "not required when"          # §4.5.4
pdftotext -layout -f 57 -l 57 "$PDF" - | grep -n "ADJUDICATION"               # 3 行 QORIG CRF + QEVAL ADJUDICATION COMMITTEE
pdftotext -layout -f 673 -l 673 "$J" - | grep -n "ASSIGNED"                   # v3.2 规则正文的括注
pdftotext -layout -f 678 -l 678 "$J" - | grep -n "DERIVED"                    # v3.2 suppdm 两行 DERIVED / SPONSOR
grep -o '<dcterms:modified[^>]*>[^<]*' "$S/x/docProps/core.xml"               # xlsx 另存时间 2026-04-13 (先跑上面的 unzip)
grep -n '"B-MK T-1"' .work/10_tier_b_repair/work/t2_pdf_typo_registry.jsonl | cut -c1-260   # kb_text_span 含 76-95%
```

xlsx Variables 表 D1 表头: 上面那段 python 里加一行 `print(h[:5])`, 第 4 个是 `CM`。

K-1 的 "孤例" 计数 (知识库里同时带 QORIG、QEVAL 两列的示例表):

```bash
python3 -I - <<'EOF'
import glob, collections
tot = collections.Counter()
for f in sorted(glob.glob('knowledge_base/domains/*/examples.md') + glob.glob('knowledge_base/chapters/*.md')):
    hdr = None
    for l in open(f, encoding='utf-8'):
        if not l.startswith('|'): hdr = None; continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if 'QORIG' in cells and 'QEVAL' in cells: hdr = cells; continue
        if hdr and not set(l.strip()) <= set('|-: ') and len(cells) == len(hdr):
            d = dict(zip(hdr, cells)); tot[(d['QORIG'], d['QEVAL'] or '(空)')] += 1
for k, v in sorted(tot.items()): print(v, k)
EOF
```

## 9. 这条分支没有做的

- 没有改 `knowledge_base/`、`releases/`、`web/`。
- 新目录 `.work/15_kb_spot_check/` 合并进 main 时要按 Chain C 注册 (worklog 新文件 + INDEX、PROGRESS、MANIFEST 目录表)。
- 没有更新 `docs/PROGRESS.md`、`.work/meta/worklog/`、`.work/MANIFEST.md` (新目录 `15_kb_spot_check/` 尚未注册)、`CLAUDE.md`: 这些文件 main 上当天还在改, 分支合并时再按 Chain B / Chain C 补, 免得冲突。
- 没有写 `RETROSPECTIVE.md`: 本次是 Tier 1 体量 (只读核对, 不到 5 步), 复盘一段放在汇报里。

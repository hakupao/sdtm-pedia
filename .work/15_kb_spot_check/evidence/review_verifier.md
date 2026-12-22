# 三处疑点独立复核报告 (规则 D; 复核者输出原文)

> 复核者: subagent_type `verifier` (opus), 2026-12-22; 只读, 未改仓库文件。
> 给它的输入只有位置与问题, 没有结论 (见 `../CHECK_RECORD.md` §7)。
> 下文为复核者输出原文, 只做了两处处理: 本机绝对路径换成仓库相对路径或占位符; 删去文末说明临时目录位置的半句。 `<PDF>` = `source/cdisc/SDTMIG v3.4 (no header footer).pdf`, `<R>` = 复核者自己的临时目录 (会话结束后不保留)。

## Verification Report

### Verdict
**Status**: PASS。这里指三处都有明确结论，不表示知识库无需改动：K-3 有真实偏差。
**Confidence**: K-1 中高，K-2 高，K-3 高（xlsx 来源除外）
**Blockers**: 0

| 位置 | 归类 | 结论 |
|---|---|---|
| K-1 | 甲 | 知识库照录正确。原文的 QEVAL 规则与示例 Row 2 有张力，不该改知识库。 |
| K-2 | 甲 | 知识库照录正确。原文正文 `COMBO 1` 与表格 `COMBO1` 差一个空格，不该改知识库。 |
| K-3 | 丙 | `DM/spec.md` 正确。`VARIABLE_INDEX.md` 是过期的派生文件，两格应为 Char。 |

### Evidence
| Check | Result | Command/Source | Output |
|---|---|---|---|
| Tests / Types / Build | 不适用 | 只读核对 | 无代码改动 |
| 渲染页 | 已看 | p63、p430、p432、p433（150 dpi） | 与文本层一致 |
| 文字逐字比对 | 通过 | `pdftotext -raw` 归一空白后做子串匹配 | K-1、K-2 正文句均命中 |
| 索引重生成 | 通过 | 脚本输出到 scratchpad | C1-C5 断言全过，630 行不同 |

### Acceptance Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | K-1 四问 | VERIFIED | 见 K-1 |
| 2 | K-2 四问 | VERIFIED | 见 K-2 |
| 3 | K-3 四问 | VERIFIED | 见 K-3 |
| 4 | K-3 全量 diff 分类 | VERIFIED | 见 K-3 的 diff 表 |

以下命令都在仓库根目录下执行。

---

## K-1 SUPPQUAL 的 QEVAL

### 1. 知识库与原文是否一致
一致，没有发现内容字符差异。

- **示例表**：p433 渲染页 Row 2 为 `AETRTEM | Treatment Emergent Flag | N | Derived | SPONSOR`。`SUPPQUAL/examples.md:16` 与 `ch08_relationships.md:239` 逐格相同。Row 1 的 QEVAL 在三处都为空。
- **规则正文**：`SUPPQUAL/assumptions.md:9` 和 `ch08:189` 与 p432 逐字一致。
- **规格表**：`SUPPQUAL/spec.md` 的 QORIG、QEVAL 两段 CDISC Notes 与 p432 逐字一致。
- **唯一的添加**：QEVAL 的 Controlled Terms，知识库写 `(EVAL) C78735`，PDF 只有 `(EVAL)`。文件底部的 KB note 已声明 C-code 是知识库加的，不算错误。
- **§4.1.8**：在 PDF p26。`ch04:186` 逐字一致。`ch04:190` 只差 PDF 在 `Define-` 后的折行。

命令：`pdftotext -layout -f 432 -l 433 "<PDF>" -`，以及 `sed -n '16p' knowledge_base/domains/SUPPQUAL/examples.md`

### 2. 原文是否自洽
按字面读不自洽。

- **p432 正文**：客观数据包括 "collected or derived algorithmically"，并且 "For objective data, the value in QEVAL will be null"。
- **p432 QEVAL Notes**："Should be null for records that contain objectively collected or derived data"。
- **p433 Row 2**：QORIG = `Derived`，QEVAL 却是 `SPONSOR`。

有几条能缓和矛盾的读法，但都不能完全消除它：

- **两列说的不是同一件事**。QORIG 说值从哪来，QEVAL 说谁作的判断。p57 的 suppae 示例就是 QORIG = `CRF`、QEVAL = `ADJUDICATION COMMITTEE`，说明来源不是 Assigned 也可以填 QEVAL。
- **把 AETRTEM 看成主观归因**。p432 用"事件是否 treatment-emergent"举例，说可由研究者和独立裁定者分别给出判断。照此填 SPONSOR 说得通，但 QORIG 写 `Derived` 就别扭，`Assigned` 更顺。这是我的推断，原文没有解释 Row 2。
- **§4.5.4（p56）措辞较松**。它说 QEVAL "is not required when the data are objective"，是"不要求"，不是"必须为空"。这也说明原文各处的强度不统一。

旧版旁证：v3.2 日英对照版 p679 的同一行已是 `DERIVED / SPONSOR`，p678 的 suppdm 示例两行也是这个组合。当时正文（p673）写的是 "For subjective data (when QORIG="ASSIGNED")"，v3.4 没有这个括注。所以这不是 v3.4 新出的笔误，更像沿用的旧示例。

**把握**：字面有出入，高。具体是示例错、规则过严还是默认主观归因，不能确定。

### 3. 归类
**甲**。知识库照录正确，原文自身有出入。原文给不出唯一改法（清空 QEVAL 或把 Derived 改成 Assigned 都说得通），所以不该改格值。

### 4. 已有记录
没有找到对这处不一致的登记或裁定。

- 笔误登记表里 B-SUPPQUAL 只有 T-1（llustrate）、T-2（Example 编号）、T-3（右括号）。全表搜 `AETRTEM`、`SPONSOR` 为 0 条。
- `t4_user_decisions.md` 搜 `QEVAL`、`AETRTEM` 为 0 条。
- `t2_B-SUPPQUAL_audit.md:56` 核过这一行并判"全一致"，但只核了格值与 PDF 相同，没有指出规则冲突。
- `out_of_scope_findings.md:5`（O2）涉及同一张表，讲的是旧知识库把 AESOSP 等抄错，已修，与 QEVAL 无关。

---

## K-2 RELREC Example 3 的 CMGRPID

### 1. 知识库与原文是否一致
一致，四个位置都对。

| 位置 | 值 | PDF p430 |
|---|---|---|
| `ch08:135`、`RELREC/examples.md:42` | `“COMBO 1”`（有空格、弯引号） | 相同，整句逐字命中 |
| `ch08:142`、`RELREC/examples.md:49` | `COMBO1`（码位 43 4F 4D 42 4F 31，无空格） | 相同 |

命令：`pdftotext -raw -f 430 -l 430 "<PDF>" - | grep -n COMBO`

### 2. 原文是否自洽
不自洽，差一个空格（U+0020）。

- 正文说 CM 域里 CMGRPID = `“COMBO 1”`，而 relrec Row 2 的 IDVARVAL 是 `COMBO1`。
- IDVARVAL 应当是 IDVAR 所指变量的值，两者按字面匹配不上。渲染页上空格清晰可见，不是文本层造成的。
- 没有找到能让两者同时成立的解释，最可能是编辑笔误。
- 哪个是本意无法确定。p61-62 的 CO 示例写 `COMBO1`，p428 的 CM 示例写 `COMBO THPY 1`（带空格），两种写法都有先例。
- v3.2 日英对照版 p670 已有同样的不一致。

**把握**：有出入，高。哪个写法正确，不确定。

### 3. 归类
**甲**。知识库忠实照录，不该改。

### 4. 已有记录
已登记，也裁定过。

- **登记**：`t2_pdf_typo_registry.jsonl:150`（B-REL N-1，RELREC 副本）和 `:229`（B-ch08 N-1），处理为"照录+T4"，依据"PDF 自相矛盾"。
- **裁定表**：`t4_user_decisions.md:195-196`（A4-7、A4-8），建议 A = 维持照录。
- **裁定层级**：这两行的"用户选"列是空的。生效依据是同文件第 38 行 U-7 的"A4 = A"，属委托代裁。`t4_owner_confirmation.md` 记录主人随后勾选确认了"委托代裁全部"，并自述局限：不是逐条复述，也没有截图。

---

## K-3 DM 的 RFSTDTC / RFENDTC 的 Type

### 1. 知识库与原文是否一致
两个文件答案不同：

| 来源 | RFSTDTC | RFENDTC |
|---|---|---|
| PDF p63 渲染页 | Char | Char |
| `knowledge_base/domains/DM/spec.md:44`、`:53` | Char | Char |
| `knowledge_base/VARIABLE_INDEX.md:430`、`:431` | **DateTime** | **DateTime** |
| 本机 xlsx 第 1758、1759 行 | DateTime | DateTime |

`spec.md` 与 PDF 一致。索引的 Type 格与 PDF、spec 都不一致，同两行的其他列与新生成结果相同。

### 2. 原文是否自洽
- **PDF 自洽**：p63 上所有 `--DTC` 变量都是 Char，CDISC Notes 也写 "ISO 8601 character format"。
- **xlsx 与 PDF 冲突，也与自己的说明冲突**：ReadMe 写 Type 只有 "Char" 或 "Num"，全表 1917 行里只有这两格是 `DateTime`。DM 的其他 `--DTC` 变量都是 Char。
- **判断**：以 PDF 为准，把握高。
- **来源存疑**：本机 xlsx 不是原封文件，元数据显示 2026-04-13 被本机用户另存过，Variables 表 D1 表头是 `CM`，而 ReadMe 说该列是 Dataset Name。所以不能断言 `DateTime` 出自 CDISC 发布的原始文件。

### 3. 归类
**丙**。准确说是派生文件过期，脚本取 Type 的逻辑没有错。

**数据来源**：脚本只读 `knowledge_base/domains/*/spec.md`，不读 xlsx 或 PDF。

**为什么成了现在这样**：我在 scratchpad 里用各历史提交的 spec 重跑了脚本。

| 提交 | 与当时索引的差异行 |
|---|---|
| `adcf108a`（2026-08-07，索引最后一次内容更新） | 1（仅日期） |
| `3a3b7240^` → `3a3b7240`（2026-11-26，DM Type 改为 Char） | 74 → 88 |
| `44fb0421^` → `44fb0421`（2026-11-26，570 个 CT 格加短名） | 110 → 630 |
| HEAD | 630 |

也就是说，2026-11-26 的 Tier B 改了 spec，之后没有重新生成索引。S-CT 批的范围断言还规定，动到非 `spec.md` 文件即失败（`t2_S-CT.md:213`）。

**全量 diff**：共 **630 行**不同（`diff` 的 `<` 630 行、`>` 630 行，合计 1260），两边都是 2017 行。

| 节 | 列 | 模式 | 行数 |
|---|---|---|---|
| 文件头 | Generated 日期 | `2026-08-07` → `2026-12-22` | 1 |
| §1 公共变量 | 无 | 无差异（此节没有 CT 列） | 0 |
| §2 域专属变量 | Type | `DateTime` → `Char` | 2 |
| §2 | CT | 单码加短名，如 `C66742` → `(NY) C66742` | 510 |
| §2 | CT | 多码加短名，如 `(SPECTYPE) C78734; (GENSMP) C111114` | 10 |
| §2 | CT | `—` → `*` | 107 |
| §3 码表交叉引用 | 无 | 无差异 | 0 |
| **合计** | | | **630** |

没有落在这些模式之外的行。

复跑（必须带输出参数）：
```
python3 .work/04_optimization/scripts/generate_variable_index.py <R>/VI_new.md
diff knowledge_base/VARIABLE_INDEX.md <R>/VI_new.md | grep -c '^<'
```

**修法**：

| 修法 | 改动行数 | 得失 |
|---|---|---|
| A. 整体重新生成 | 630 | 与 spec 完全同步，符合"Auto-generated — do not edit manually"。会连带改 627 个 CT 格。 |
| B. 只手改两格 | 2 | 改动最小，两格的值与脚本输出相同。但违反"不要手改"，CT 列仍过期。 |
| C. 改脚本让 CT 维持旧样式再生成 | 3（2 格 Type + 日期） | 索引改动小，但要改脚本，且 §2 会继续隐藏 spec 已有的短名和 `*`。 |

我倾向 A，它一次解决全部过期。做 A 前要决定一件事：`*` 在 §1 表示"各域取值不一致"，在 §2 的 CT 列则表示"可能受控术语约束"。同一文件里两种含义，最好在脚本里加一句说明。

**会影响的其他文件**：
- `releases/v1.6/self_deploy/` 下 4 个文件带同样的错值，每个 2 行，共 8 行：
  - `chatgpt/uploads/01_navigation.md`
  - `claude_skill/sdtm-pedia/kb/VARIABLE_INDEX.md`（与知识库现有文件逐字节相同）
  - `gemini/sdtm-pedia/01_navigation_and_quick_reference.md`
  - `notebooklm/uploads/41_variable_index.md`
- v1.0-v1.5 和 `archive/` 也有旧值，但属冻结或只读。
- 改 `knowledge_base/` 会触发项目的「KB 更新」流程（Chain D、打 tag、sdtm-rag 更新 submodule）。

### 4. 已有记录
**spec 的修正已记录，索引没跟着改这一点没有找到记录。**

- `t2_S-SPEC1.md:39`：`DM/spec.md:44 / :53`，DateTime → Char。
- `t2_S-SPEC1_review.md:37`：判"成立"，"xlsx 与 PDF 不一致, 以 PDF 为准"。
- `t4_downstream_notes.md:17` 和"第 4 点"一节：确认 spec 里 `DateTime` 已为 0 处。它的检查命令只搜 `domains/*/spec.md`，所以没发现索引里的两处。
- 笔误登记表和 `t4_user_decisions.md` 里没有这两个变量的条目。这合理，因为 PDF 本身没错。

---

## 我没有核到 / 把握不足的地方

- **CDISC 勘误**：三处都没有查 CDISC 是否发过勘误或在后续版本改过。
- **K-1 的原意**：Row 2 填 SPONSOR 是有意还是沿用旧例，原文没有说明。
- **K-3 的 xlsx 原件**：没有 CDISC 原始 xlsx 可比，`DateTime` 可能来自原件，也可能是本机改动。
- **重新生成后的下游脚本**：我没有试跑 `.work/14_platforms_kb_refresh/work/regen.sh`。只读了 NotebookLM 的 `extract_req_vars.py`，它原样带过 CT 列，看不出会因新格式报错。其他合并脚本没有逐个核。
- **sdtm-rag 仓**：不在本仓，没有核它是否解析 §2 的 CT 列。
- **已有记录的检索范围**：靠关键词搜 `.work/`、`docs/`、`archive/`，换了说法的记录可能漏掉。
- **独立性说明**：复核期间工作区出现了不是我做的改动：`.work/10_tier_b_repair/work/out_of_scope_findings.md` 被修改，并新增 `.work/15_kb_spot_check/`。我最后一次检索带出了新条目 O72 被截断的标题（只有位置，没有结论），我没有打开这两处的新内容。上面 K-1"未登记"指的是这条新增之前的状态。

### Recommendation
**APPROVE**（指复核结论可以采用）。K-1、K-2 不改知识库，K-1 建议补登记为"原文自身不一致、照录"。K-3 建议重新生成 `knowledge_base/VARIABLE_INDEX.md`，改之前先由主人确认接受 630 行的改动范围。

我没有修改仓库文件，也没有 commit 或 push。

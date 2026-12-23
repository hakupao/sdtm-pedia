# step 04 抽检 (规则 A) — 报告原文

> 状态: **PASS** (2026-12-23) — 抽检方 `verifier` (opus), 只读; 派单 `subagent_prompts/step_04_auditor.md`; 样本 `evidence/step_04_sample.md` (N = 40, 种子 20261223). 以下为原文, 主控未改.

## Verification Report

### Verdict
**Status**: PASS（A：40 行 0 错；B：9 行改动 0 错）
**Confidence**: high
**Blockers**: 0

- **核验对象**：HEAD `223a185d` 加未提交改动。`ROUTING.md` 的 sha1 是 `cce68120…`，`VARIABLE_INDEX.md` 是 `083caaf9…`，抽检头尾两次相同。
- **隔离**：没读 `evidence/checkpoints/` 和 `PLAN.md` §3，没跑 `10_tier_b_repair/scripts/`，没改仓库文件。

### Evidence
| Check | Result | Command/Source | Output |
|---|---|---|---|
| Tests / Types / Build | 不适用 | 只读内容抽检 | 没跑，不算通过项 |
| A 逐行判定 | pass | 逐块读 40 个 `### <变量>` 规格块 | 40/40 六格全等 |
| 样本与索引现文、域唯一性 | pass | 脚本比对行号、所属域标题、全部 spec 的标题 | 40/40 一致，每个变量只在一个域有标题 |
| PDF：RFSTDTC / RFENDTC | pass | 物理页 63，看页面图像 | 两行 Type 都是 Char，其余各格也与索引一致 |
| PDF：CT 为 `*` | pass | `pdftotext -layout` | 抽中的 3 行都是 `*`；其余 5 行也顺带查了，同样是 `*` |
| B 改动范围 | pass | 与 `cd9b3bd0` 逐行字节比对 | `ROUTING.md` 只有 49、54、61、76、77、78、79、112、116 行不同；`INDEX.md` 无改动 |
| B 路线走查 | pass | 随机 5 个 CT code | 5/5 走到值列表 |

**抽样方法**：种子都是 `20261223`，用 Python 的 `random.Random(种子).sample`。
- `*` 行：从样本号 [3,7,18,19,20,31,33,40] 抽 3 个，得 #7（p136）、#20（p93）、#31（p324）。
- CT code：从第 3 节 147 行（按文件顺序）抽 5 个。

**补充检查（脚本，不作为逐行判定的依据）**
- 第 2 节全部 1499 行与规格六格比对，0 处不符，也没有漏收的单域变量。
- 第 3 节 147 个 code 的每个引用变量都走了一遍路线，全部能到对应的 terminology 小节。
- 规格 Controlled Terms 字段里的 code 集合与第 3 节的 147 个完全相同。

### Acceptance Criteria

**A. 索引抽检（错误数：0）**

| # | 变量 | 6 格是否全等 | 备注 |
|---|---|---|---|
| 1 | AG.AGDOSU | 是 | |
| 2 | EX.EXROUTE | 是 | |
| 3 | SU.SUCAT | 是 | PDF p129 为 `*` |
| 4 | EG.EGTESTCD | 是 | 2 个 codelist，顺序一致 |
| 5 | MI.MIEVAL | 是 | |
| 6 | AE.AESMIE | 是 | |
| 7 | AE.AETOXGR | 是 | 抽中；PDF p136 为 `*` |
| 8 | TU.TULAT | 是 | |
| 9 | DS.DSDECOD | 是 | 3 个 codelist，顺序一致 |
| 10 | FA.FABLFL | 是 | |
| 11 | FA.FASTRESU | 是 | |
| 12 | RE.RELAT | 是 | |
| 13 | OE.OEEVAL | 是 | |
| 14 | AE.AEUNANT | 是 | |
| 15 | AG.AGPRESP | 是 | |
| 16 | BS.BSSPCCND | 是 | |
| 17 | MK.MKPOS | 是 | |
| 18 | MS.MSSCAT | 是 | PDF p253 为 `*` |
| 19 | UR.URTSTDTL | 是 | PDF p313 为 `*` |
| 20 | AG.AGCLASCD | 是 | 抽中；PDF p93 为 `*` |
| 21 | EG.EGSTRESC | 是 | 3 个 codelist，顺序一致 |
| 22 | UR.URTESTCD | 是 | |
| 23 | GF.GFBLFL | 是 | |
| 24 | PR.PRROUTE | 是 | |
| 25 | MK.MKDRVFL | 是 | |
| 26 | MI.MISTAT | 是 | |
| 27 | OE.OEDIR | 是 | |
| 28 | DM.RFSTDTC | 是 | PDF p63：Char / ISO 8601 datetime or interval / Exp |
| 29 | OI.OIPARMCD | 是 | |
| 30 | GF.GFANMETH | 是 | |
| 31 | QS.QSTESTCD | 是 | 抽中；PDF p324 为 `*` |
| 32 | MK.MKSTRESU | 是 | |
| 33 | OE.OETSTDTL | 是 | PDF p299 为 `*` |
| 34 | DM.RFENDTC | 是 | PDF p63：Char / ISO 8601 datetime or interval / Exp |
| 35 | SU.SUDOSU | 是 | |
| 36 | UR.UREVALID | 是 | |
| 37 | SR.SRBLFL | 是 | |
| 38 | MK.MKTEST | 是 | |
| 39 | RS.RSCAT | 是 | 2 个 codelist，顺序一致 |
| 40 | MK.MKCAT | 是 | PDF p290 为 `*` |

**B. ROUTING / INDEX 改动逐行**

| 行 | 所列主题 → 实际位置 | 判定 |
|---|---|---|
| 49 | §三只列引用变量；该域 spec 末尾 Cross References → Controlled Terminology 确有 terminology 链接 | VERIFIED |
| 54 | 同上路线，能读到值列表 | VERIFIED |
| 61 | ch04 §4.3 标题为 Coding and Controlled Terminology Assumptions，与括号内容相符 | VERIFIED |
| 76 | §4.1：拆分域 4.1.7；命名 4.1.6；Core 4.1.5；Origin metadata 4.1.8；EPOCH 4.1.3.1 | VERIFIED |
| 77 | §4.2：文本大小写 4.2.4；自由文本 4.2.7；多值处理 4.2.8；--OBJ 4.2.7.4；--CAT 4.2.6；result qualifiers 4.2.7.2、4.2.8.2 | VERIFIED |
| 78 | §4.3：编码 4.3.4、4.3.5 等 | VERIFIED |
| 79 | §4.4：--DTC 4.4.1；--DY 4.4.4；--DUR 4.4.3；reference time points 4.4.7。移走 EPOCH 正确，它的规则在 4.1.3.1 | VERIFIED |
| 112 | ch08 §8.8 = Related Specimens (RELSPEC)，含 PARENT / LEVEL 和标本谱系图 | VERIFIED |
| 116 | ch08 §8.7 = Related Subjects (RELSUB)，含 POOLID / POOLDEF 规则 | VERIFIED |
| `INDEX.md` | 逐字节未变 | VERIFIED |

**第 49、54 行路线走查**

| CT code | 起点变量 | 终点（`knowledge_base/terminology/core/` 下） | 有值列表 |
|---|---|---|---|
| C96783 | TU.TUTEST | `oncology_part2.md:71` | 是 |
| C85492 | BS.BSMETHOD（19 个引用中的第一个） | `general_part3.md:5` | 是 |
| C112024 | SR.SRTESTCD | `findings_about.md:423` | 是 |
| C96785 | RS.RSSTRESC | `oncology_part1.md:177` | 是 |
| C118971 | RS.RSCAT | `oncology_part1.md:5` | 是 |

### Gaps
- **样本没覆盖两类情形**：40 行全是 Char 且 CT 非空，测不到「CT 为空写 `—`」和 Num 类型。我另抽 7 行（同一种子）对照规格块，全部相符：BSSTRESN、OESTNRHI、REGRPID、RSREFID、SESTDY、URREASND、URTPTNUM。— Risk: low — Suggestion: 以后按 CT 是否为空、Type 分层抽样。
- **第 60 行「extensible 含义」没有落点**：这行本次没改。它指向的 ch04 §4.3 和 ch10 附录 C 都没有解释 extensible；`Extensible: Yes` 这类标记在 terminology 文件里。改动前就是这样。— Risk: low — Suggestion: 列入下一版候选，补一个指向 terminology 文件的说明。
- **第 74 行的两个主题没在 76–80 行列出**：Natural Key 在 4.1.9，变量命名在 4.2.1。这是漏列，不是指错。— Risk: low — Suggestion: 可在第 76、77 行各补一词。
- **不在本次范围内，没查**：第 1 节通用变量的内容、CE / MK / PP 的 `examples.md`、`model/06_relationship_datasets.md`。

派单要求的项目没有查不了的。

### Recommendation
APPROVE
40 行样本和 9 行 ROUTING 改动都与原文一致，改动行以外逐字节未变，剩下的都是不阻塞的小问题。

> 补记 (2026-12-23, 主控): 本次抽检核的是当时 `ROUTING.md` 的 9 行. 之后又改了 4 行 (`ROUTING.md:56`、`:60`, `INDEX.md:167`、`:178`), 由审查方全量复核 (`step_03_review.md` 的增量复核), 又由本抽检方独立核了一遍 (下面原文). `VARIABLE_INDEX.md` 抽检之后没有再变.

---

## Verification Report（增量）

### Verdict
**Status**: PASS，4 行全部 VERIFIED，0 错
**Confidence**: high
**Blockers**: 0

核验对象是 HEAD `7bee9935`，`knowledge_base/` 无未提交改动。没读 `evidence/` 的文件内容和 `NEXT_CANDIDATES.md`。Tests / Types / Build 不适用，没跑。

### Acceptance Criteria
下表路径省略 `knowledge_base/`；`qN` 指 `terminology/questionnaires/questionnaires_partN.md`，`oN` 指 `terminology/core/other_partN.md`。

| 行 | 判定 | 依据 |
|---|---|---|
| ROUTING 56 | VERIFIED | BPI：q4:5。ADAS-COG：q2:5。HAM-D：q20:477。BDI-II 删得对：`questionnaires/` 里没有它的码表，只在 `terminology/core/qs_part1.md:30` 有一个类别值 |
| ROUTING 60 | VERIFIED，有保留 | 「如何选择 codelist」由 `chapters/ch04_general_assumptions.md` §4.3 回答：655–664、672–674、691（有 CDISC 术语就用，没有则自定）。`chapters/ch10_appendices.md:145–155` 只讲术语的管理、发布和下载，**没讲怎么选**，只算补充。删「extensible 含义」正确 |
| INDEX 167 | VERIFIED | CV o1:96；MK o2:5；NV o2:113；OE o2:223；RP o4:103；RE o4:287；SC o5:5；SS o5:123；UR o5:141。PE、SR 删得对：o1–o5 里没有这两个域的专用码表，SR 的在 `terminology/core/findings_about.md:423` |
| INDEX 178 | VERIFIED | ADAS-COG、HAM-D、BPI 同上；EORTC q12:5；SF-36 q38:225、q39:5；UPDRS q41:124。「670」与 43 个文件里的码表标题数一致 |

### Evidence：已核内容没变

| 对象 | 结果 |
|---|---|
| `VARIABLE_INDEX.md` | sha1 仍是 `083caaf9f06b0cb34b67dfececf66bffc0142ca9`，与上次报告相同 |
| `ROUTING.md` 那 9 行 | 没变。现在的 sha1 是 `61a680bb…`；把 56、60 行还原成 `cd9b3bd0` 的原文后，算出的正是上次的 `cce6812029f9a4c5486cb7c92d478d8e2e7fb60e`，所以其余各行逐字节相同 |
| `INDEX.md` | 相对 `cd9b3bd0` 只有 167、178 两行不同 |

### Gaps
- **INDEX 167 的域清单不全**：o1–o5 里还有 BE、BS、CE、DA、DD、FT、HO、MH、PC、PP、RELREC、RELSUB 用的码表。列出的都对，但括号读起来像完整清单。改动前就这样。— Risk: low — Suggestion: 补全，或加「such as」。

### Recommendation
APPROVE
4 行改后的说法都属实，上次核过的内容没有变动。

# step 03 审查 (规则 D) — 报告原文

> 状态: **PASS** (2026-12-23): 首轮 CONDITIONAL, 条件是处理 M1; 改了 4 行之后增量复核 PASS
> 审查方 `code-reviewer` (opus), 只读; 派单 `subagent_prompts/step_03_reviewer.md`. 以下为原文, 主控未改; 主控的处理写在文末.

# 知识库批次审查报告（step 03，规则 D，只读）

## 判定：CONDITIONAL（对应本 agent 契约的 COMMENT）

- **本批改动没有发现内容错误。** MK、CE、model/06、ROUTING 9 行、VARIABLE_INDEX、登记表 3 行都与 PDF、同文件标题或生成器产物一致。
- **唯一条件是处理 M1。** `ROUTING.md:56` 仍然指错，`INDEX.md:178` 有同样的说法。请协调方决定现在改，还是登记后留到下一版。

| 项目 | 数量 |
|---|---|
| 审查文件 | 6（知识库 5 + 登记表 1） |
| CRITICAL / HIGH | 0 / 0 |
| MEDIUM | 1（原有问题） |
| LOW | 11（本批 2，原有 7，过程文档 2） |

**审查对象**
- 对象是当前工作树相对 `cd9b3bd0` 的改动。`git diff cd9b3bd0 -- knowledge_base <登记表> | shasum -a 256` 的结果以 `18451e04…` 开头。
- 审查途中 PP 的改动被撤回。`git show cd9b3bd0:knowledge_base/domains/PP/examples.md | cmp - knowledge_base/domains/PP/examples.md` 退出码为 0，确认逐字节相同。
- 撤回后，我在现在的树上重跑了索引、登记表、CT 链路和链接检查。

## 逐条回答

### 1. 正文改动：都对，没有丢 PDF 内容

| 位置 | 证据 |
|---|---|
| `MK/examples.md:52`、`:57` | 看图 p293 Row 2、p294 Row 7。PDF 文本层与知识库的 `76–95%` 字节都是 `3736e28093393525`（en dash）。同表的 51–75%、26–50% 原本就是 en dash，没有漏改。 |
| `CE/examples.md:7` | p151 的标签就是 "CRF"。Example 2 的 `:39` 对应 p152，也是 "CRF"。 |
| `CE/examples.md:70` | p153 表单首行是 "Bone Fracture Assessment"，页上没有 "CRF" 标签，不写成 `**CRF**` 是对的。 |
| `model/06:190` | 等于同文件 `:138` 的标题，也等于 SDTM v2.0 p68 §6.6 标题和目录。旧名在知识库里已无残留，同表其他行没有同类问题。 |
| PP（**已撤回**） | 原来的删除在内容上没有问题。那句话在 PDF 里 0 命中，是知识库自写；目标锚点在 `PC/examples.md:60`，Method A–D 都在。撤回后 `:110` 与 `:112` 是重复指针，无害。 |

别的文件里还有与 CE 同类的自拟标签，见 L7。

### 2. ROUTING：9 个改动行都对，改前都确实是错的

| 行 | 改后核对 |
|---|---|
| 49、54 | §3 只有"码 / 引用数 / 变量"三列，没有文件路径，所以旧说法是错的。新路线我自己写脚本核过：147 个码、588 条引用都能走到存在且含该码标题的文件，断链 0。 |
| 61 | ch04 `:651` 是 §4.3 Coding and Controlled Terminology Assumptions。 |
| 76 | 拆分域 §4.1.7；命名 §4.1.6；Core §4.1.5；Origin §4.1.8；EPOCH §4.1.3.1。 |
| 77 | 文本大小写 §4.2.4；自由文本 §4.2.7；多值 §4.2.8；--OBJ §4.2.7.4；--CAT §4.2.6；result qualifiers §4.2.7.2。 |
| 78 | "编码"对应 §4.3。旧标签"观察类特定假设"在 ch04 里不存在。 |
| 79 | --DTC §4.4.1；--DY §4.4.4；--DUR §4.4.3；reference time points §4.4.7。EPOCH 在 §4.4 只被顺带提到（`:1223`），移走是对的。 |
| 112、116 | RELSPEC 在 ch08 `:417` §8.8，RELSUB 在 `:343` §8.7。旧的 §8.5 是 Comments，§8.6 是数据归属。 |

**是否越界：** 没有。`:76` 本身没指错，但它是承接从 `:79` 移出的 EPOCH；`:78` 换标签是因为旧标签指向不存在的内容。没有增删条目，也没有重排。

**没改但仍指错的：** 见 M1、L1–L3、L5。`:179` 的 "Changes from v3.3" 内容确实在 §1.3，不算错。

### 3. INDEX：链接没有断，有几处说法不准
- `check_links.py` 对 `knowledge_base/` 报 0 条断链。
- 63 个域名和分组已逐个对过 `spec.md`。只有 SUPPQUAL 的名称是缩写，不算错。
- 说法不准的是 `:178`（M1）、`:167`（L6）、`:4`（L8）。

### 4. VARIABLE_INDEX：与生成器产物逐字节相同
- 重跑两次，`cmp` 都相同，含日期行（两边都是 2026-12-23）。
- 与旧版差 630 行：1 行日期、627 行 CT 列、2 行 Type 列。CT 码本身没有增减，§1 和 §3 没有变化。
- 我另写脚本用 `spec.md` 核对 §2：1499 行 × 6 列，不符 0。
- `spec.md` 和生成器在本批都没有改动，所以差异只来自旧索引过期。

### 5. 登记表：3 行属实
- **`B-MK T-1`**：片段在 `:52`、`:57`，共 2 次。`note` 已写明 p293 和 p294。
- **`KB16 SUPPQUAL N-1`**：看图 p433 Row 2 是 Derived / SPONSOR。p432 正文写 "For objective data, the value in QEVAL will be null"，规格表同义。`:16` 出现 1 次，副本 `ch08:239` 属实。
- **`KB16 CP N-1`**：看图 p220，原文就是 "at runtime to for measuring"。`:305` 出现 1 次。
- **其余行**：274 行变 276 行，旧行只有第 119 行变了。
- **用法**：字段和 `照录` + `cat: obs` 与旧行一致，`other_kb_lines` 也有先例（`B-SUPPQUAL T-1`）。
- **因本批变坏的片段：0。** 按子串计数，有 34 行与登记的次数对不上，改前改后完全一样，可能只是计数口径不同。

### 6. 范围外改动：没有发现
- 没有 CR、BOM、制表符、nbsp、零宽字符或行尾空格变化，文件末尾换行不变，`git diff --check` 无输出。
- `.work/` 下其他改动按要求没有审。

## 发现

### MEDIUM

**M1. `ROUTING.md:56-57`、`INDEX.md:178`：BDI-II 不在所指目录**（原有问题，置信度 HIGH）
- **问题：** 两处都说 BDI-II 的编码在 `terminology/questionnaires/`，实际没有。
- **证据：**
  - `grep -rlE 'Beck Depression|BDI-II' knowledge_base/terminology` 只命中 `core/qs_part1.md`，其中 `:30` 是一个问卷类别值。
  - 源 xlsx 的 1005 个码表里也没有 Beck 的码表。
  - 该目录里的 "BDI" 是 Baseline Dyspnea Index（`questionnaires_part3.md:555`），下游可能因此答错量表。
- **建议：** 把两处的 BDI-II 换成确实存在的例子，如 BPI（`questionnaires_part4.md:5`）。ADAS-COG 和 HAM-D 的码表都在，不用动。

### LOW：本批引入

- **L4. `ROUTING.md:49`**（置信度 HIGH）：方法 1 改后的终点就是 `:50` 方法 2 的位置，多绕了一步。内容正确，可以不改；下次可考虑合并。
- **L9. `VARIABLE_INDEX.md` §2 的 CT 列**（置信度 HIGH）：107 格从 `—` 变成 `*`，但文件里只有 §1 对 Core 星号的说明，读者可能误解。PLAN D7 已知此事。建议下次在生成器里加一句图例。

### LOW：原有问题

- **L1. `ROUTING.md:60-62`**（置信度 HIGH）：说 "extensible 含义" 在 ch04 §4.3 和 ch10 附录 C，两处都是 0 命中。按 PLAN D1 的口径属于 ROUTE 类。建议与 M1 一起裁定。
- **L2. `ROUTING.md:58`**（置信度 HIGH）：让人去 INDEX 的 Questionnaires 小节"确认范围"，但那里没有量表到分片的对照。建议改为直接搜索 `questionnaires/` 的标题。
- **L3. `ROUTING.md:53-54`**（置信度 HIGH）：§3 只覆盖 1005 个码表中的 147 个。questionnaires 的 670 个和 supplementary 的 188 个走不通。建议下次加一条后备路线。
- **L5. `ROUTING.md:100`**（置信度 HIGH）：`OI/spec.md` 没有 Related Domains 段，其余 62 个域都有。
- **L6. `INDEX.md:167`**（置信度 HIGH）：
  - 说 `other_part*` 含 PE 和 SR 的码表。SR 实际在 `findings_about.md:423`，PE 没有找到专属码表。
  - PK 单位码表 C85494 在 `other_part3.md`，这一行没有写。
- **L7. 自拟 CRF 标签**（置信度：ML 为 HIGH，EX 为 MEDIUM）：
  - `ML/examples.md:10`、`:21` 多了 "CRF: " 前缀，p123 的标签是 "Meal Log CRF" 和 "DILI Meal CRF"。
  - `EX/examples.md:171`、`:241`、`:337`、`:422` 的 `**CRF:**` 在 p114–120 文本层里没有对应标签，这几页我没有看图。
- **L8. `INDEX.md:4`**（置信度 HIGH）：写 293 个文件，磁盘上是 296 个。没算进去的是 ROUTING、VARIABLE_INDEX 和 `DI/assumptions.md`，DI 目录也没有列入 INDEX。

### LOW：过程文档

- **L10. `step_02_writer.md`**（置信度 HIGH）：仍写 `B-MK T-1` 的 note 只有 p293，也仍列着 PP 的删除，两处都已过时。建议加一行补记。
- **L11. `PLAN.md` §3 D4**（置信度 HIGH）：把 `B-ch08 N-1` 当作 `cat: obs` 的先例，它实际是 `unnum`（登记表第 229 行）。结论不受影响，因为 `T4R2 RELSPEC N-1` 是真先例。

## Open Questions（不影响判定）
- `ROUTING.md:114` 用 "pooled subjects" 指 RELSUB（置信度 LOW）。§8.7 确实有 POOLID，但池的定义在 `model/06` §6.3 POOLDEF。是否补充由协调方决定。

## 做得好的地方
- CE `:70` 按 PDF 写成表单标题，没有机械套用 `**CRF**`，避免了丢内容。
- 改 `:49`、`:54` 之前先核了 147 个码，我独立复核的结果一致。
- 索引用生成器产物原样落盘，没有手改。

## 没有查的
- Tier B 脚本、`gates.sh` 和沙箱整链都没有跑。`step_05_attempt_1.md` 里的数字我只读过，没有复验。
- INDEX 的术语总条数 37,939 和 PDF 总页数没有核。
- 类型检查不适用，本批没有代码改动。
- `step_02_writer.md` 和 PLAN §3 是在主要结论形成后才看的。

---

# 增量复核：ROUTING 第 56、60 行，INDEX 第 167、178 行

## 判定：PASS

四行改后的说法都属实，没有丢掉正确信息，也没有改出新的错。上次的条件 M1 已解决，L1 和 L6 里"指错"的部分也已解决。

## 1. 四行逐条核对

**`ROUTING.md:56`（BPI, ADAS-COG, HAM-D）：属实。** 三个量表在 `terminology/questionnaires/` 里都有码表，见下表前三行。

**`INDEX.md:178`（六个量表）：属实。** 标题都用全称，所以搜缩写不一定能命中。

| 量表 | 码表位置（`questionnaires_part*`） |
|---|---|
| BPI | `part4:5`（C100162），短表 `part4:157` |
| ADAS-COG | `part2:5`（C100132） |
| HAM-D | `part20:477`（C100138，17 项），另有 6、21、24 项版 |
| EORTC | `part12:5`（C161619，Core 30），另有 `part11:455` 等 |
| SF-36 | `part38:225`（C101823），另有 `part39` |
| UPDRS | `part41:124`（C100148），MDS 版 `part24:229` |

同一行的"670 个码表"也属实，上次已数过。

**`INDEX.md:167`（9 个域）：属实。** 每个域 `spec.md` 里的 TESTCD 码都落在 `other_part1–5`：

| 域 | 码表位置 |
|---|---|
| CV | `other_part1:96` |
| MK / NV / OE | `other_part2:5` / `:113` / `:223` |
| RE / RP | `other_part4:287` / `:103` |
| SC / SS / UR | `other_part5:5` / `:123` / `:141` |

删掉的两个域也删得对：
- **SR**：码表在 `findings_about.md:423`、`:443`。
- **PE**：`spec.md` 里没有指向 `other_part*` 的码，全库也没有 Physical Exam 码表。

**`ROUTING.md:60`（如何选择 codelist）：属实，两处的详略不同。**
- **ch04 §4.3 直接讲到：** §4.3.1 讲码表怎么标注，§4.3.3 讲取哪些值，§4.3.6 讲有 CDISC 术语就用、没有就自定。
- **ch10 附录 C 只是补充：** 讲术语由谁维护、去哪里查，以及 QNAM 名称码，没有讲怎么选。它不会把人带错，不必改。

## 2. 其余内容没有动
- **INDEX.md**：去掉第 167、178 行后与 `cd9b3bd0` 逐字节相同，仍是 195 行，没有 CR 或空白问题。
- **ROUTING.md**：上次审过的 9 行没有再动，这 9 行新增内容的 shasum 与上次相同（`a909bbb5…`）。现在共 11 行改动，等于 9 + 2。
- **链接**：`knowledge_base/` 断链仍为 0。

## 3. 有没有丢信息或改出新错
- **BDI-II**：删掉的是错误说法。它的类别值仍在 `core/qs_part1.md:30`，`INDEX.md:170` 也仍列着这个文件。
- **extensible**：所指两处原本就没讲，没有损失。各码表标题下的 "Extensible: Yes/No" 仍在。
- **SR**：INDEX 里不再写它的码表在哪个文件，但从 `SR/spec.md` 末尾的链接仍能走到。

## 4. 范围外的发现（只列出）

| 位置 | 情况 | 会带到错误内容吗 |
|---|---|---|
| `ROUTING.md:56-57` | 问 BDI-II 时仍会按"问卷类"去 `questionnaires/`，那里的 "BDI" 是 Baseline Dyspnea Index（`part3:555`）。KB 里没有 BDI-II 的条目码表。 | **有可能**，只按缩写搜索时会；例子去掉后风险已降低 |
| `INDEX.md:157` | `findings_about.md` 只写 "Findings About codelists"，没提里面有 SR | 不会，只是不好找 |
| `INDEX.md:167` | `other_part*` 还含 BE、BS、DA、DD、FT、HO、MH、RELREC、RELSUB 的码表和 PK 单位（C85494），没有列出 | 不会，只是没列全 |

上次报告的 L2、L3、L5、L8 仍在，都是找不到或没列全，不会带到错误内容。

## 5. 可复跑命令（仓库根，zsh 或 bash）

```
git diff cd9b3bd0 -- knowledge_base/ROUTING.md knowledge_base/INDEX.md

# INDEX 其余行逐字节相同
cmp <(git show cd9b3bd0:knowledge_base/INDEX.md | sed '167d;178d') <(sed '167d;178d' knowledge_base/INDEX.md) && echo same

# ROUTING 那 9 行没动，应为 a909bbb5…
git diff cd9b3bd0 -- knowledge_base/ROUTING.md | grep '^+' | grep -vE '^\+问(问卷类编码|编码规范)' | shasum

# 量表码表
grep -nE "^## .*(Alzheimer's Disease Assessment Scale|Hamilton Depression|Brief Pain|Research and Treatment|Short Form 36|Unified Parkinson)" knowledge_base/terminology/questionnaires/*.md

# 各域码表，以及 SR / PE 的去向
grep -nE '^## ' knowledge_base/terminology/core/other_part[1-5].md
grep -nE '^## .*(Skin Response|Physical Exam)' knowledge_base/terminology/core/*.md

# 第 60 行所指的两处
sed -n '651,712p' knowledge_base/chapters/ch04_general_assumptions.md
sed -n '145,168p' knowledge_base/chapters/ch10_appendices.md

python3 tools/check_links.py 2>&1 | grep '^knowledge_base/'   # 应无输出
```

**没有查的：** 这次只看了这 4 行和两个文件的其余字节，没有重跑 Tier B 脚本或沙箱整链。

---

## 主控的处理 (不是审查方的话)

| 发现 | 处理 |
|---|---|
| M1 (`ROUTING.md:56`、`INDEX.md:178`)、L1 (`ROUTING.md:60`)、L6 里 PE / SR 的部分 (`INDEX.md:167`) | 已改. 协调方裁定 (bot 受托代裁) 按主控列的写法改这 4 行, 并定为这一版对这两份文件的最后一批改动 |
| L10 | `step_02_writer.md` 顶部加了补记 |
| L11 | PLAN D4 的先例已更正 |
| L2-L5、L7-L9, 以及 L6 / 增量复核里「没列全」的部分 | 只登记, 见 `NEXT_CANDIDATES.md` |

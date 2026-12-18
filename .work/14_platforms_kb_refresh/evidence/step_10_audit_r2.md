# S10 attempt 2: Gemini 04 独立复核 (critic, 第二轮)

> 日期: 2026-12-18 · 复核方: oh-my-claudecode:critic (独立 lane, 只读; 只写本文件) · brief: `subagent_prompts/step_10_verifier_r2.md`
> 对象: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` (工作区未提交版, 2831 行)
> 权威: `knowledge_base/`。`git diff --quiet kb-2026.11.28 -- knowledge_base` 为真。
> 行号说明: "04 L" 指当前工作区文件的行号 (第二轮修订不改行数, 所以等于第一轮产物的行号); KB 行号以 kb-2026.11.28 为准。

## 1. 结论

**总判定: FAIL**

- 第二轮 64 条 (#77-140): **CORRECT 63 / PARTLY 1 (#125) / WRONG 0**。每条原文确实有误; 新文本没有引入新错误。另有 2 条推断表述 (#102、#82 所在小节) 在 §2 备注里标出。
- 复现: 按 brief 的命令重跑, `cmp` 一致 (`applied 75 edits + §8 regenerated (64 rows)` / `applied 64 round-2 edits`)。
- diff 范围: a1→a2 共改动 65 行, 清单列了 64 个行号。多出来的 L489 是 #83 (L488 那张两行表) 的第二行。**清单之外没有任何改动。**
- 第一轮的 PARTLY 2 条、O1-O22、FYI 4 条: **全部已处理** (对应关系见 §3)。旧错误模式在全文 grep 命中数为 0。
- **全文同类再扫: 仍有 13 处 5 类内遗漏** (见 §4.1, 编号 R1-R10、R12-R14; R11、R15、R16 降入 §4.2), 其中 3 处为高严重度:
  L1703 AEDECOD 可以为空、L2384/L2408-2411 SUPP-- 的 USUBJID 可以为空、L2374/2376/2795 合并 SUPPQUAL 数据集。
  按 brief 规定 "有遗漏即 FAIL", 本轮判 FAIL。
- 关于口径: brief 第 3 步列了 5 类, 第 4 步却写 "4 类内遗漏"。本报告把 5 类 (含来源指针) 都算在范围内。即使只算前 4 类 (去掉指针类 R12、R13), 仍有 11 处遗漏, 判定不变。

## 2. 逐条表 (#77-140)

| # | 判定 | KB 依据 (文件:行) | 备注 |
|---|---|---|---|
| 77 | CORRECT | terminology/core/oncology_part1.md:294 (NEWLPROG = equivocality of progression based on new lesion); domains/RS/examples.md:39,43 (EQUIVOCAL / UNEQUIVOCAL) | |
| 78 | CORRECT | chapters/ch04_general_assumptions.md:373 (--LNKID/--LNKGRP "link records in separate domains"); ch08_relationships.md:26 §8.1 (--GRPID 在域内); ch08:76 §8.2.1 | |
| 79 | CORRECT | domains/DI/ 下只有 assumptions.md, 没有 spec | |
| 80 | CORRECT | domains/RELREC/spec.md:58-59 (RELTYPE Exp, "Used only when identifying a relationship between datasets"); ch08:110-117 (Example 1 RELTYPE 为空) | |
| 81 | CORRECT | 同上 | |
| 82 | CORRECT | RELREC/spec.md IDVAR Core=Req; ch08:160 ("USUBJID and IDVARVAL are null"), ch08:166-167 (TULNKID ONE / TRLNKID MANY) | 小节标题行 L1294 "整个 FA 数据集和某 QS 关联" 是原文自带的场景, KB 里没有这样的例子, 和新补的 TU/TR 合并键示例对不上。建议把场景改成 KB 的 TU↔TR (见 §4.3) |
| 83 | CORRECT | ch08:110-117 (AE↔CM 记录级关系, RELTYPE 为空) | |
| 84 | CORRECT | RELREC/spec.md:59; ch08:150-167 §8.3 | |
| 85 | CORRECT | domains/SUPPQUAL/spec.md:13,22,31,58,67,76,85 (Req ×7), :40,49,94 (Exp ×3) | |
| 86 | CORRECT | SUPPQUAL/spec.md:85 QORIG Req | |
| 87 | CORRECT | SUPPQUAL/spec.md:94 QEVAL Exp | |
| 88 | CORRECT | domains/AE/spec.md Core=Exp 的变量正好 16 个 (L101-227, 254, 263, 290, 479, 488) | |
| 89 | CORRECT | AE/spec.md:479,488 (AESTDTC / AEENDTC 为 Exp) | |
| 90 | CORRECT | 同 #88 | |
| 91 | CORRECT | domains/AE/assumptions.md:78 (第 10 条, 只针对 AE) | |
| 92 | CORRECT | CE/spec.md:113,122,131; HO/spec.md:113,122,131; MH/spec.md:131,140,149 (都是 Perm); DS、DV、BE 的 spec 里没有这 3 个变量 | |
| 93 | CORRECT | AG/CM/EC/EX/ML/PR/SU 的 spec 中 Role=Topic 都是 --TRT | |
| 94 | CORRECT | 同上 | |
| 95 | CORRECT | LB/spec.md 的 Exp 变量 = 列出的 14 个 (LBLOBXFL:356, VISITNUM:419, LBDTC:464) | |
| 96 | CORRECT | VS/spec.md 的 Exp 变量 = 列出的 8 个 (VSLOBXFL:185, VISITNUM:239, VSDTC:284) | |
| 97 | CORRECT | SUPPQUAL/spec.md:59 (QNAM ≤8、不能以数字开头、只含字母/数字/下划线); RASHAREA 符合 | |
| 98 | CORRECT | ch04:64 §4.1.7 Splitting Domains | |
| 99 | CORRECT | ch04:68 (按 --CAT 拆分时 --CAT 不能为空); ch04:78 (QS36) | |
| 100 | CORRECT | ch04:69, 78 (FACM; 名称最长 4 个字符) | |
| 101 | CORRECT | ch04:79 (SUPPQS36 / SUPPFACM; SUPP-- 的 RDOMAIN 填 2 字符域代码) | |
| 102 | CORRECT | ch04:80 (第 8 条) | **推断标注**: KB 只说拆分 FA 的数据集级关系 "may" 填 4 字符名。"只有…才可" 是从第 1、7 条推出来的更严格说法, KB 没有明文, 风险低 |
| 103 | CORRECT | ch04:64 | |
| 104 | CORRECT | ch04:78 | |
| 105 | CORRECT | ch04:78 | |
| 106 | CORRECT | ch04:79 | |
| 107 | CORRECT | ch04:64, 78 | |
| 108 | CORRECT | ch04:27 §4.1.3.1 EPOCH Variable Guidance | |
| 109 | CORRECT | ch08:1 (Representing Relationships and Data) | |
| 110 | CORRECT | 同上 | |
| 111 | CORRECT | 同上 | |
| 112 | CORRECT | 同上 | |
| 113 | CORRECT | ch04:871 §4.4.4 Use of the Study Day Variables | |
| 114 | CORRECT | ch04:871; ch04:719 §4.4.1 Formats for Date/Time Variables | |
| 115 | CORRECT | ch04:871 | |
| 116 | CORRECT | ch04:871 | |
| 117 | CORRECT | ch04:871 | |
| 118 | CORRECT | ch04:871 | |
| 119 | CORRECT | ch08:288 §8.6.1 Guidelines for Determining the General Observation Class | |
| 120 | CORRECT | ch04:1564 §4.5.9 Baseline Values | 指针本身正确。但同节 L774 "LBBLFL 标记在**分析定义**的 baseline" 与 §4.5.9 表格矛盾: 表格里 --BLFL 是 sponsor 定义的, ABLFL 才是分析用的, LBLOBXFL (Exp) 是标准的给药前参考值。见 §4.3 |
| 121 | CORRECT | 同上 | |
| 122 | CORRECT | ch04:896 §4.4.5 Clinical Encounters and Visits | |
| 123 | CORRECT | ch04:318 §4.2.5 Convention for Missing Values | |
| 124 | CORRECT | 同上 | |
| 125 | **PARTLY** | ch02_fundamentals.md:35 §2.2 Datasets and Domains; ch02:61-68 §2.4 | 原文的 "ch04 §3" 确实不存在, 改掉是对的。但 L1955 所在小节讲的是 "研究层级 vs 受试者层级"。§2.2 没有讲这个区别; ch02 §2.4 (Datasets Other than General Observation Class Domains) 明确写了 TDM datasets "do not contain subject data"。建议改为或补上 §2.4 |
| 126 | CORRECT | model/02_observation_classes.md:35 §3.1.1 The Interventions Observation Class | |
| 127 | CORRECT | ch04:243 §4.2.1, ch04:275 §4.2.2, ch02:89 §2.6 | |
| 128 | CORRECT | domains/EG/spec.md:1 ECG Test Results | |
| 129 | CORRECT | 同上 | |
| 130 | CORRECT | domains/QS/spec.md:1 Questionnaires | |
| 131 | CORRECT | 同上 | |
| 132 | CORRECT | domains/RS/spec.md:1 Disease Response and Clin Classification | |
| 133 | CORRECT | 同上 | |
| 134 | CORRECT | 同上 | |
| 135 | CORRECT | domains/MI/spec.md:1 Microscopic Findings | |
| 136 | CORRECT | domains/OE/spec.md:1 Ophthalmic Examinations | |
| 137 | CORRECT | domains/DS/spec.md:77 起 (DSDECOD: (NCOMPLT) C66727 …); terminology/core/disposition.md:15 (C66727), :29 (SCREEN FAILURE) | |
| 138 | CORRECT | disposition.md:29 | |
| 139 | CORRECT | disposition.md:22 (C49634 WITHDRAWAL BY SUBJECT) | |
| 140 | CORRECT | disposition.md:29 | |

## 3. 第一轮 PARTLY / O1-O22 / FYI 的处理情况

| 第一轮项目 | 第二轮条目 | 状态 |
|---|---|---|
| PARTLY #36 NEWLPROG 释义 | #77 | 已处理 |
| PARTLY #37 同一域内误用 --LNKID | #78 | 已处理 |
| §8 DI 行 Topic | #79 | 已处理 |
| O1 / O2 / O3 / O4 | #80 / #81 / #82 / #83-84 | 已处理 |
| O5 / O6 | #86-87 / #85 | 已处理 |
| O7 / O8 / O9 | #88 / #89 / #90 | 已处理 |
| O10 | #91-92 | 已处理 |
| O11 / O12 / O13 / O14 | #99, 101, 102 / #100, 104 / #105-106 / #107 | 已处理 |
| O15 / O16 / O17 / O18 | #108 / #109-112 / #113-118 / #98, 103, 119-122 | 已处理 (所列行号全覆盖) |
| O19 | #128-136 | 已处理 (所列 9 个行号全覆盖) |
| O20 / O21 / O22 | #97 / #93-94 / #95-96 | 已处理 |
| FYI (C66731、SCREENING FAILURE、WITHDRAWN BY SUBJECT) | #137-140 | 已处理 |

旧错误模式残留 grep (§6 命令 3) 的命中数为 0。

## 4. 全文同类再扫结果

扫描方法: 自写脚本 (§6), 外加通读全文。§8 用第一轮的 sec8 全量比对脚本重跑, 64 行一致, 只有 SC 少一个句点。

### 4.1 5 类内遗漏 (计入判定)

| # | 类 | 04 L | 原文 | 应为 | KB 出处 | 严重度 |
|---|---|---|---|---|---|---|
| R1 | Core | 1703 | "原则 AEDECOD Core=Req 不能空. 但 AE assumptions §2.c 允许: 若 AETERM 未在字典中, AEDECOD 可空" | AEDECOD 是 Req, 必须有值。§2.c 没有任何允许为空的说法 (指针所指的内容恰好相反) | domains/AE/assumptions.md:30 ("It is a required variable and must have a value"); AE/spec.md AEDECOD Core=Req | 高 |
| R2 | Core | 2384, 2385, 2408-2410 | SUPP-- 字段表: USUBJID "dataset-level 可空"; IDVAR "null (dataset-level)"; 场景 3 "Dataset-level supplement … USUBJID 空" | SUPP-- 的 USUBJID 是 Req, 不能为空。KB 中 IDVAR/IDVARVAL 为空的唯一情况是父记录在 DM。KB 没有 "数据集级 SUPP--" 这种用法 (数据集级关系属于 RELREC)。这里还和本文件 L432 (#85, "Req 7 个 … USUBJID") 自相矛盾 | SUPPQUAL/spec.md:31 (USUBJID Req); ch08 §8.4.1 表格, 以及表后一段 (DM 例外) | 高 |
| R3 | 命名 / 数据集 | 2374, 2376, 2795 | "SUPPQUAL = 可选的合并形式, sponsor 可将所有 SUPP-- 合并成一个 SUPPQUAL 数据集提交 (FDA 允许两种形式)"; "SUPP-- (per-domain) 或 SUPPQUAL (合并)" | 单一 SUPPQUAL 数据集的做法已废止, 每个域对应一个 SUPP-- 数据集 | ch08:224 §8.4.2 ("The single SUPPQUAL dataset option … was deprecated") | 高 |
| R4 | 命名 | 2411 | QNAM="STUDYGROUP" | 10 个字符, 超过 QNAM ≤8 的上限 (与 O20 同类)。随 R2 一起删掉或改写 | SUPPQUAL/spec.md:59; ch04:249 | 中 |
| R5 | 命名 | 2255 | RSTESTCD="BASELINE TUMOR BURDEN" | 21 个字符且含空格, 违反 --TESTCD 规则。KB CT 中也没有这个代码 | ch04:247 (--TESTCD ≤8, 只含字母/数字/下划线) | 中 |
| R6 | 命名 | 2639 | MBTESTCD="ORG" / "ORGNM" / "ORGCOLONY" | ORGCOLONY 有 9 个字符, 违反 ≤8。3 个代码在 KB 中都查不到 | ch04:247 | 中 |
| R7 | 命名 | 845 | QSTESTCD="EQ5-3M" | 含连字符, 违反 --TESTCD 字符规则。KB 中 EQ-5D-5L Mobility 的代码是 EQ5D0201 (QSTEST "EQ5D02-Mobility") | ch04:247; terminology/questionnaires/questionnaires_part12.md:203 | 中 |
| R8 | 命名 | 2671 | URTESTCD 示例 "SPEC_GRAV" | 9 个字符, 违反 ≤8。KB 中没有这个代码 (LB CT 里有 SPGRAV) | ch04:247; terminology/core/lb_part2.md (SPGRAV) | 低 |
| R9 | 命名 | 897 | 长文本拆分 "第 1 个后缀 QNAM 不带 numeric suffix (QNAM 直接等于父变量)" | 对标准变量, SUPP 的第一条 QNAM 就是父变量名加 "1" (如 AETERM1, 与本文件 L894 一致)。"不带数字后缀" 只适用于本身就是 SUPP 变量的长文本。QNAM 直接等于父变量会和标准变量重名 | ch04:1409-1410 §4.5.3.2; ch04 Example 1 (MHTERM1/MHTERM2) | 中 |
| R10 | 计数 | 1872 | "`TI/spec.md` (7 变量全)" | TI 有 8 个变量 (STUDYID, DOMAIN, IETESTCD, IETEST, IECAT, IESCAT, TIRL, TIVERS)。上方表格只列了其中 6 个 | domains/TI/spec.md:5-68 | 中 |
| R12 | 指针 | 239 | "`PC/assumptions.md` (§3: Controlled Terminology Rules for Pharmacokinetics)" | CT 规则在第 2 条; 第 3 条讲的是 "Any Identifiers … may be added" | domains/PC/assumptions.md:19 (#2), :21 (#3) | 中 |
| R13 | 指针 | 2540, 2622 | "对照 LB/assumptions §3" / "`LB/assumptions.md` §3 (unit conversion)" | LB 第 3 条讲 LBNRIND, 不讲单位换算。原始结果与标准化结果应指 ch04 §4.5.1.1 (可另加 LB 第 7 条 LBORRESU 用 UNIT codelist) | domains/LB/assumptions.md:68 (#3); ch04:1245 §4.5.1.1 | 中 |
| R14 | 计数 (与 04 自身不符) | 282 | "C142179 (… 见 04 §3.1 第 20 条" | §3.1 第 20 条是 C66729 Route; C142179 是第 18 条 | 本文件 L1237 / L1239 | 低 |

### 4.2 判断项 (口径问题或置信度较低; 不计入判定, 建议一并处理)

| 04 L | 问题 | KB | 说明 |
|---|---|---|---|
| 1055, 2514 | "每域 / 全域 STUDYID / DOMAIN / USUBJID / --SEQ 必 Req" | RELREC/spec.md:31、RELSUB/spec.md:22 中 USUBJID 是 Exp (本文件 L1301 也写 Exp) | 属于 "全部" 类概括。--SEQ 和 Topic 在 KB 中确实全是 Req (程序核验 0 例外) |
| 1374 | "VISITNUM (Num, Exp in Findings)" | CP/spec.md:461、IE/spec.md:110、SC/spec.md:164 中是 Perm (本文件 L1980 也写 IE Perm) | 概括。改成 "多数 Findings 域为 Exp" 即可 |
| 1034-1035 | DM 的 Req 列表少了 SITEID, SITEID 被放在 "Exp:" 那一行并注 "(Req)" | DM/spec.md:137 SITEID Req (DM 实际有 7 个 Req) | 单个变量的值没写错, 但分组写法容易误读 |
| 2291 | "§18.1 Events Class 六域分工总览" | Events 类有 7 个域 (含 BE; 本文件 §8.3 也写 7) | 如果意思是 "本节比较的 6 个域", 措辞应改清楚 |
| 833, 908, 1324, 2417, 2586 | "Findings About (FA)" / "FA (Findings About)" | FA/spec.md:1 Findings About Events or Interventions | 按 O19 的标准 (ECG→ECG Test Results) 应写全称。但 "Findings About" 同时也是 Class 名, 所以列为口径问题 |
| 2654 | "OELAT … 必填" | OE/spec.md:272 OELAT Exp | "必填" 说过头了, 实际是 Exp |
| 1460 | §5 Q3 摘要 "LBNRIND 三档"; 同一行与 §1.3 写的是四档 (general_part4.md:69-72, C78736 共 4 个 term) | — | 该列是 smoke 原题摘要, 可能只是复述原题, 所以不计分。建议统一写四档 |
| 1844 | "C66738 / C67152 / C66788 见 04 §3.1", 但 §3.1 (L1220-1245) 没有收录这 3 个代码 | — | 04 内部交叉引用, 不属于 brief 规定的 `chNN §X` / `knowledge_base/… §X` 指针类 |
| 2767 | "§9.4 问 DTHDTC", 但 §9.4 (L1736-1745) 没有关于 DTHDTC 的问答 | — | 同上 |
| 449-451, 2395 | "QNAM 开头通常不用父域前缀 … AE** 是 AE 域 reserved" / "大多 sponsor 不加前缀" | KB 示例普遍带父域前缀: AESOSP、AETRTEM (ch08 §8.4.3), EXADJDSC (ch04 §4.2.7.1), AELOC1 (ch04 §4.2.8.3) | KB 没有 "reserved" 这条规则, 是无出处的推断, 而且与 L450 自相矛盾 |

### 4.3 5 类外的实质问题 (不计入判定, 建议修)

| 04 L | 问题 | KB |
|---|---|---|
| 1756 | "RELID 在 study 内 unique" (与 #57 同源的残留) | RELREC/spec.md:68 "Unique value within USUBJID" |
| 2640 | "MSTESTCD 填抗生素名" | 药名应放 MSAGENT (Exp, MS/spec.md:110; MS/examples.md:13) |
| 2406 | "或直接在 CMINDC 里用多值分隔" | ch04:568 §4.2.8.3: 每个 qualifier 只能有 1 个值; 有多个值时父变量填 "MULTIPLE", 各个值放 SUPP-- |
| 881 vs 1308 | DV 关联 Visit 时 "用 RELREC 记", 与 §4.1 "Visit 关联用 VISITNUM/VISIT, 避免 RELREC" 自相矛盾 | ch04 §4.4.5 |
| 774-775 | LBBLFL "分析定义的 baseline / 首次给药前最后一次测量" | ch04:1564-1576 §4.5.9: --BLFL 由 sponsor 定义; 给药前最后一次是 --LOBXFL; 分析用基线是 ADaM 的 ABLFL |
| 2586 | "FA (Findings About) for PD: 药效学结果 (biomarker 变化)" | FA 是关于 Events / Interventions 的发现 (FA/assumptions.md §6.4.1)。PD biomarker 通常放 LB 等 Findings 域 |
| 1294, 496 | 数据集级关系的示例 "整个 FA 数据集和某 QS 关联" | KB 中数据集级关系的示例是 TU↔TR (ch08:156-167) 和拆分 FA (FACM↔CM, ch04:84-87) |
| 1905, 2789 | milestone 实例写成 "走 Events 类或 MIDS 变量" / "TM (定义) + MIDS", 漏了 SM (与 #42 同源) | SM/spec.md (Subject Disease Milestones) |

### 4.4 范围外: CT 取值 (仅列出明显错误)

- §3.1 L1238: `C66726` 写成 "Unit of Drug Dispensed or Returned", KB 为 **Pharmaceutical Dosage Form**。L1226: `C66789` 写成 "Completion Status", KB 为 **Not Done**。
  另有名称近似但不完全一致的: C66768 Outcome of Event, C85492 Method, C78734 Specimen Type, C66729 Route of Administration Response, C111110 Device Events Action Taken with Device, C181175 / C177908 / C177910 / C179588 (KB 名称都带 "Response")。
- L1832: TSPARMCD `TRT` 被解释为 "Trial type"。KB 中 TRT = Investigational Therapy or Treatment, 试验类型是 `TTYPE` (terminology/core/trial_design.md:151-152)。
- KB 中查不到的代码: RPTESTCD "PREG" (L2615; KB 的 RP 示例用 PREGST / PREGNN), MBTESTCD "ORG" / "ORGNM", OETESTCD "VACUITY" (L2654), QSTEST "EQ-5D-5L Mobility" (KB 为 EQ5D02-Mobility)。

## 5. 复核方自检

- 高严重度的 R1-R3 都有 KB 原文直接支撑, 写作方没有可以推翻的上下文: R1 的 KB 原句与 04 的说法正好相反; R2 与 04 自己第二轮新写的 L432 矛盾; R3 的 KB 原文就是 "deprecated"。
- §4.2 中的几项属于口径问题, 已降为不计分, 以免因严苛判断影响判定。去掉它们后, 仍有 13 处 5 类内遗漏。
- 第一轮扫描器的盲区在本轮也得到确认: 变量 token 的正则在 8 个字符处截断, 看不到超长的 QNAM / TESTCD 取值; "assumptions §N" 形式的指针也没有被校验。

## 6. 可复跑命令 (仓库根目录)

```bash
G=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md; W=.work/14_platforms_kb_refresh
# 1. KB = tag; 复现两轮产物; 取第一轮产物
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ_TAG
git show HEAD:$G > /tmp/a.md && python3 $W/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md && python3 $W/work/fix_gemini04_r2.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md $G && echo REPRO_OK
git show HEAD:$G > /tmp/a1.md && python3 $W/work/fix_gemini04.py /tmp/a1.md knowledge_base /tmp/e1.md
# 2. 第二轮 diff 与清单行号比对 (应只多出 L489 = #83 第二行)
diff /tmp/a1.md $G | grep -E '^[0-9]' | python3 -c "
import sys,re
ch=set()
for l in sys.stdin:
    a=l.split('c')[0]; s,e=(list(map(int,a.split(',')))+[None])[:2]; ch|=set(range(s,(e or s)+1))
lst=set(int(x) for x in re.findall(r'^\| (?:7[7-9]|8\d|9\d|1[0-3]\d|140) \|[^|]*\|[^|]*\| L(\d+)',open('$W/evidence/step_10_g04_edits.md').read(),re.M))
print('changed-not-listed',sorted(ch-lst),'listed-not-changed',sorted(lst-ch))"
# 3. 旧错误模式残留 (应无输出)
grep -n -E 'RELTYPE = "ONE" \(一对一\)|常用 RELTYPE|IDVAR 可为空|必填 6 字段|约 10 个|10 个左右|CE, DS, DV 类似|QSHAMA|2-4 字符|§4\.1\.4\.10|ch04 §8|§4\.4\.3|§4\.2\.7|§3\.x|ch04 §3|AERASHARE|或 `--TERM`|各种 timing|DSDECOD="SCREENING|C66731/|LBLNKID|Disease Response\)|EG \(ECG\)|Questionnaire \(QS\)' $G
# 4. QNAM / --TESTCD 取值的命名规则 (≤8, 只含字母/数字/下划线, 不以数字开头)
python3 - $G <<'PY'
import re,sys
for i,l in enumerate(open(sys.argv[1]),1):
    for m in re.finditer(r'\b(QNAM|[A-Z]{2}TESTCD)\b[^|\n]{0,25}?"([^"]+)"((?:\s*/\s*"[^"]+")*)',l):
        for v in [m.group(2)]+re.findall(r'"([^"]+)"',m.group(3)):
            if len(v)>8 or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',v): print(f'L{i} {m.group(1)} "{v}"')
PY
grep -n '"EQ5-3M"\|SPEC_GRAV' $G   # 上面会打印 L2650 GFTESTCD "突变类型", 那是中文说明文字, 属预期误报
# 5. KB 事实
sed -n 30p knowledge_base/domains/AE/assumptions.md                      # R1
grep -n -A7 '^### USUBJID' knowledge_base/domains/SUPPQUAL/spec.md | grep Core   # R2
sed -n 222,224p knowledge_base/chapters/ch08_relationships.md            # R3
sed -n 247,249p knowledge_base/chapters/ch04_general_assumptions.md      # R4-R8
sed -n 1405,1411p knowledge_base/chapters/ch04_general_assumptions.md    # R9
grep -c '^### [A-Z]' knowledge_base/domains/TI/spec.md   # 12 = 8 个变量 + 4 个附录小节 (Controlled/Related/General/Model)
sed -n 19,21p knowledge_base/domains/PC/assumptions.md; sed -n 68p knowledge_base/domains/LB/assumptions.md   # R12 R13
sed -n 1216,1246p $G | grep -n '^- `'                                     # R14 R15 (第 18 条 = C142179)
# 6. 带 Core 值的行逐个与 KB 比对 (按变量前缀确定所属域; 无输出或只有 L1546 提问句 / L1983 IE.TAETORD 前缀误判 = 一致)
python3 - $G <<'PY'
import re,glob,sys
D={}
for f in glob.glob('knowledge_base/domains/*/spec.md'):
    d=f.split('/')[2]; v=None; D[d]={}
    for l in open(f):
        m=re.match(r'### (\S+)',l); v=m.group(1) if m else v
        m=re.match(r'- \*\*Core:\*\* (\S+)',l)
        if m and v: D[d][v]=m.group(1)
allv={}
for d in D:
    for v,c in D[d].items(): allv.setdefault(v,{})[d]=c
C=r'\*{0,2}(Req|Exp|Perm)\*{0,2}'
for i,l in enumerate(open(sys.argv[1]),1):
    if 1579<i<1690: continue
    P=[]
    if l.startswith('|'):
        cs=[c.strip() for c in l.strip().strip('|').split('|')]
        vs=re.findall(r'[A-Z][A-Z0-9]{2,7}',re.sub(r'[`*]','',cs[0]))
        for c in cs[1:]:
            m=re.fullmatch(C,c)
            if m: P+=[(v,m.group(1)) for v in vs]; break
    P+=re.findall(r'\b([A-Z][A-Z0-9]{2,7})\b\**\s*\((Req|Exp|Perm)\b',l)
    P+=re.findall(r'\b([A-Z][A-Z0-9]{2,7})\b\**\s*(?:Core\s*=|=)\s*\**(Req|Exp|Perm)\b',l)
    for v,c in set(P):
        if v not in allv: print(f'L{i} NOVAR {v}'); continue
        dom=v[:2] if v[:2] in D and v in D[v[:2]] else None
        if (dom and allv[v][dom]!=c) or (not dom and c not in allv[v].values()): print(f'L{i} MISMATCH {v} doc={c} KB={allv[v]}')
PY
# 7. 域名: "XX (Name)" / "Name (XX)" 与 spec 第 1 行比对
python3 - $G <<'PY'
import re,glob,sys
N={f.split('/')[2]:re.match(r'# \S+ — (.*)',open(f).readline()).group(1) for f in glob.glob('knowledge_base/domains/*/spec.md')}
for i,l in enumerate(open(sys.argv[1]),1):
    if 1579<i<1690: continue
    for d,n in re.findall(r'\b([A-Z]{2})\b\*{0,2}\s*\(([A-Z][^()]{2,60})\)',l)+[(b,a) for a,b in re.findall(r'([A-Z][A-Za-z/ -]{3,60}?)\s*\(\*{0,2}([A-Z]{2})\*{0,2}\)',l)]:
        if d in N and n.strip()!=N[d]: print(f'L{i} {d} ({n}) KB={N[d]}')
PY
# 8. 所有来源指针 (人工对照 grep -n '^#' 得到的章节标题)
grep -n '§' $G | grep -E 'ch0[0-9]|chapters/|model/|assumptions|04 §|§9\.' | cut -c1-200
grep -n '^#' knowledge_base/chapters/ch04_general_assumptions.md knowledge_base/chapters/ch08_relationships.md knowledge_base/chapters/ch02_fundamentals.md
# 9. §8 全量比对: 从第一轮报告中抽出 sec8 脚本重跑 (64 行, issues=1 为 DI 行无 spec, 属预期)
awk '/^```python$/{n++;f=(n==1);next} /^```$/{f=0} f' $W/evidence/step_10_audit.md > /tmp/sec8.py && python3 /tmp/sec8.py | grep -v ' OK$'
```

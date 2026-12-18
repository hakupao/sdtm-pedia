# S10 Gemini 04 全文修订 — 独立逐处复核 (verifier)

> 日期: 2026-12-18 · 复核方: verifier (独立 lane, 只读) · brief: `subagent_prompts/step_10_verifier.md`
> 对象: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` (工作区, 未提交; diff 185+/160-)
> 权威: `knowledge_base/` — `git diff --quiet kb-2026.11.28 -- knowledge_base` 为真 (KB 与标签一致, 工作区无改动)
> 下文 "04 L" = 修订后行号; "旧 L" = HEAD 行号; KB 行号来自 kb-2026.11.28.

## 1. 结论

**PARTLY (不能 PASS)**

- 76 条修订: **CORRECT 74 / PARTLY 2 (#36, #37) / WRONG 0**. 每条原文都确实有误 (没有"原文正确但被改错"的情况).
- §8 域速查表: 程序比对了 64 行全部 (不止 12 行抽样). 名称、Class 小节、Structure、Topic 与 KB 一致; 小节计数 5+7+7+30+2+7+2+4=64; DI 行与 `DI/assumptions.md` 一致. 唯一差异: SC 的 Structure 句末少了 KB 原文的句点, 可忽略.
- diff 范围: 全部 70 个 hunk 都能对应到清单中的某一条或 §8, 没有清单外改动.
- **同类遗漏: 22 行 (见 §5), 涉及约 40 个行号**, 其中 O11-O14 是写作方扫描结果里被误判为误报的 (QSHAMA 等). 有遗漏, 按 brief 规定不能判 PASS.

## 2. 逐条表 (76 条)

| # | 判定 | 依据 (KB 文件:行) | 备注 |
|---|---|---|---|
| 1 | CORRECT | domains/AE/spec.md:194 AEBODSYS Core=Exp | 原文 Perm 错 |
| 2 | CORRECT | domains/DM/spec.md:59 RFXSTDTC=Exp | |
| 3 | CORRECT | domains/DM/spec.md:68 RFXENDTC=Exp | |
| 4 | CORRECT | domains/DM/spec.md:95 RFICDTC=Exp | |
| 5 | CORRECT | domains/DM/spec.md:104 RFPENDTC=Exp | |
| 6 | CORRECT | domains/EG/spec.md:140 EGORRESU=Perm | |
| 7 | CORRECT | domains/EG/spec.md:158 EGSTRESN=Perm | |
| 8 | CORRECT | domains/EG/spec.md:167 EGSTRESU=Perm | |
| 9 | CORRECT | domains/EX/spec.md:149 EXDOSFRQ=Perm | |
| 10 | CORRECT | domains/EX/spec.md:167 EXROUTE=Perm | |
| 11 | CORRECT | domains/CO/spec.md:32 USUBJID=Req | |
| 12 | CORRECT | domains/CO/spec.md:68 COREF=Perm | |
| 13 | CORRECT | domains/CO/spec.md:77 COVAL=Req | |
| 14 | CORRECT | domains/CO/spec.md:23 RDOMAIN=Perm | |
| 15 | CORRECT | domains/CO/spec.md:50 IDVAR=Perm | |
| 16 | CORRECT | domains/CO/spec.md:59 IDVARVAL=Perm | |
| 17 | CORRECT | domains/QS/spec.md:77 QSCAT=Req | |
| 18 | CORRECT | domains/QS/spec.md:122 QSSTRESN=Perm | |
| 19 | CORRECT | domains/DV/spec.md:68 DVDECOD=Perm | |
| 20 | CORRECT | domains/DV/spec.md:77 DVCAT=Perm | |
| 21 | CORRECT | domains/DV/spec.md:113 DVSTDTC=Perm | |
| 22 | CORRECT | domains/RELREC/spec.md:25,34,43,52,59 (USUBJID Exp / IDVAR Req / IDVARVAL Exp / RELTYPE Exp, "Used only when identifying a relationship between datasets") | 但同节 04 L1288/1292/1295 未同步, 见遗漏 O1 |
| 23 | CORRECT | domains/AE/spec.md 全部 Core: Exp 恰为 16 个 (AESOCCD:221, AESTDTC/AEENDTC=Exp); KB 无 AESOCD | |
| 24 | CORRECT | AE/spec.md: AEBODSYS=Exp; KB 无 AELAT; 所列其余变量均为 Perm | |
| 25 | CORRECT | DM/spec.md:59 | |
| 26 | CORRECT | VS/spec.md 无 VSMETHOD; VSPOS:95 / VSLOC:167 / VSLAT:176 均为 Perm | |
| 27 | CORRECT | DM/spec.md:59 | |
| 28 | CORRECT | DM/spec.md:230,239 ACTARMCD/ACTARM=Exp | |
| 29 | CORRECT | chapters/ch04_general_assumptions.md:44 (§4.1.5 Expected 定义: 允许部分为空, 未收集时也要保留空列) | |
| 30 | CORRECT | DM/spec.md:230-246 | |
| 31 | CORRECT | DM/spec.md:230-246 | |
| 32 | CORRECT | DM/spec.md:230,239 | |
| 33 | CORRECT | DM/spec.md:230,239 | |
| 34 | CORRECT | FA/spec.md、FA/assumptions.md 都无 FAREF; FA/assumptions.md:91 (FAOBJ 与 --TERM/--TRT 对应), :117 (FAOBJ 本身不足以建立关系, 需用 RELREC) | |
| 35 | CORRECT | terminology/core/oncology_part1.md:293 NEWLIND (C142362); KB 中无 NEWLRESP | |
| 36 | **PARTLY** | oncology_part1.md:294 NEWLPROG = "An assessment of the equivocality of disease progression based on a newly identified lesion"; RS/examples.md:39,43 中取值为 EQUIVOCAL / UNEQUIVOCAL | 代码和名称都对 (KB 中也无 PROGR). 但中文释义"新病灶是否提示进展"写成了是非判断, KB 的含义是"基于新病灶的进展是否明确", 应改为"新病灶所示进展是否明确 (EQUIVOCAL / UNEQUIVOCAL)" |
| 37 | **PARTLY** | ch04:373-376 (--LNKID/--LNKGRP 用于关联**不同域**的记录); ch08:28 §8.1 (同一域内的记录用 --GRPID 分组); ch08 §8.2.1 (RELREC 可用于同域或跨域); SDTM 中没有 "SUPPLB.RELREC" | 去掉 SUPPLB.RELREC 是对的. 但本场景是同一 LB 域内的两条记录, KB 中 --LNKID 的定义是跨域链接, 应改为"用 LBGRPID 或 RELREC 关联两条" (LBLNKID 本身按 ch04:45 允许使用, 但用在这里不合适) |
| 38 | CORRECT | CM/spec.md:248-250 CMRSDISC "Reason the Intervention Was Discontinued", Perm; KB 无 CMREAS | |
| 39 | CORRECT | model/02_observation_classes.md:387-389 MIDS / RELMIDS / MIDSDTC, 不带域前缀 | |
| 40 | CORRECT | 同上 | |
| 41 | CORRECT | 同上; MIDSTYPE 只在 TM/spec.md:23、SM/spec.md:50 中; ch04:1191 "MIDSTYPE in TM and SM" | ML/spec.md:318 只在 Notes 中提到 MIDSTYPE, 不是 ML 的变量 |
| 42 | CORRECT | ch04:1183 §4.4.11; ch04 §4.4.11 正文 (~L1234-1238) MIDS vs RELREC | §4.4.10 实为 Representing Time Points (ch04:1070) |
| 43 | CORRECT | CM/spec.md:1 | |
| 44 | CORRECT | DV/spec.md:3 Class: Events | |
| 45 | CORRECT | FA/spec.md:1 | |
| 46 | CORRECT | PP/spec.md:1 | |
| 47 | CORRECT | PP/spec.md:1 | |
| 48 | CORRECT | TU/spec.md:1 | |
| 49 | CORRECT | PC/spec.md:1 | |
| 50 | CORRECT | PP/spec.md:1 | |
| 51 | CORRECT | GF/spec.md:1 | |
| 52 | CORRECT | BE/spec.md:1-3; BE/assumptions.md:3,7; MB/MS spec 中无 MBPOS / MSORG (grep 为 0); MS/assumptions.md 第 3、4 条; MB/examples.md:22-29 | |
| 53 | CORRECT | ch04:39 §4.1.5 (Core 取值为 Req/Exp/Perm) | |
| 54 | CORRECT | 实数 04 §1 下的 `###` 条目共 32 个 (awk 计数) | |
| 55 | CORRECT | PC/assumptions.md:44 | |
| 56 | CORRECT | PC/assumptions.md:109; PC/examples.md:68,200,282,398 (Example 1-4 都有 Method A) | |
| 57 | CORRECT | RELREC/spec.md:68 "Unique value within USUBJID" | |
| 58 | CORRECT | PC/assumptions.md:35-36 (数据集级 RELREC, RELID "A"), :107, :109 | |
| 59 | CORRECT | PC/assumptions.md:25 | |
| 60 | CORRECT | ch08:28 (--GRPID 在 USUBJID 内); ch04:369 | |
| 61 | CORRECT | PC/spec.md:32 PCSEQ=Req; PC/examples.md:429; PC/assumptions.md:109 (hybrid) | 原文"应择一"有误. 新文中"重复引用"这一反例是写作方的推断, KB 无明文, 风险低 |
| 62 | CORRECT | ch08:183 §8.4 | |
| 63 | CORRECT | ch08:183 标题原文一致 | |
| 64 | CORRECT | ch08:26/63/150; ch04:1183 | |
| 65 | CORRECT | ch04:1183 | |
| 66 | CORRECT | ch04:1183 | |
| 67 | CORRECT | FA/assumptions.md:3 §6.4; ch04 无 §6.4 | |
| 68 | CORRECT | ch04:373 "often used in IDVAR in a RELREC relationship" (位于 §4.2.6, 起于 ch04:322); ch04 无 §4.4.15 | |
| 69 | CORRECT | ch08:150 §8.3 | |
| 70 | CORRECT | ch08 | |
| 71 | CORRECT | ch08:183 | |
| 72 | CORRECT | ch08:183; ch04:1401 标题原文一致 | |
| 73 | CORRECT | ch04:27 §4.1.3.1 EPOCH Variable Guidance; ch04 无 §4.1.4.10 | 同类的 04 L1369 漏改, 见 O15 |
| 74 | CORRECT | 同上 | |
| 75 | CORRECT | 同上 | |
| 76 (§8) | CORRECT | 见 §3 | DI 行 Topic 列写的 "SPDEVID (被标识的变量)" 在 KB 中无法核实 (DI 没有 spec, 只说明 DI 的标识符用于填 SPDEVID), 建议改为 "— (KB 无 spec)" |

## 3. §8 复核

用程序把 64 行全部与 `domains/*/spec.md` 第 1 行 (名称) 和第 3 行 (Class | Structure) 比对, Topic 取 spec 中 Role=Topic 的变量. 下表列出人工抽查的 14 行 (每个 Class 小节至少 1 行).

| 04 L | Domain | 小节 | KB 名称 / Class | Structure | Topic | 判定 |
|---|---|---|---|---|---|---|
| 1589 | DM | Special-Purpose | Demographics / Special-Purpose | 一致 | SUBJID (Role=Topic) | OK |
| 1591 | SM | Special-Purpose | Subject Disease Milestones / Special-Purpose | 一致 | MIDS | OK |
| 1599 | CM | Interventions | Concomitant/Prior Medications / Interventions | 一致 | CMTRT | OK |
| 1602 | ML | Interventions | Meal Data / Interventions | 一致 | MLTRT | OK |
| 1611 | BE | Events | Biospecimen Events / Events | 一致 | BETERM | OK |
| 1614 | DV | Events | Protocol Deviations / Events | 一致 | DVTERM | OK |
| 1632 | LB | Findings | Laboratory Test Results / Findings | 一致 | LBTESTCD | OK |
| 1645 | RS | Findings | Disease Response and Clin Classification / Findings | 一致 | RSTESTCD | OK |
| 1646 | SC | Findings | Subject Characteristics / Findings | KB 原文句末有 "." | SCTESTCD | OK (仅标点) |
| 1650 | UR | Findings | Urinary System Findings / Findings | 一致 ("per per visit" 是 KB 原文) | URTESTCD | OK |
| 1657 | FA | Findings About | Findings About Events or Interventions / Findings About | 一致 | FATESTCD | OK |
| 1665 | TD | Trial Design | Trial Disease Assessments / Trial Design | 一致 | — (无 Topic) | OK |
| 1676 | OI | Study Reference | Non-host Organism Identifiers / Study Reference | 一致 | OIPARMCD | OK |
| 1686 | SUPPQUAL | Relationship | Supplemental Qualifiers for [domain name] / Relationship | 一致 | QNAM | OK |

- 计数: KB 中各 Class 的 spec 数为 Findings 30 / Events 7 / Interventions 7 / Trial Design 7 / Special-Purpose 5 / Relationship 4 / Findings About 2 / Study Reference 1, 合计 63. 加上 DI 为 64, 与小节标题和行数一致. KB 中没有任何 spec 域在 §8 里缺失.
- DI 行 (04 L1677): 与 `domains/DI/assumptions.md:12` 一致: 用于填 SPDEVID; 原为 special-purpose; 自 SDTM v1.7 起归为 study reference dataset; 规格见 SDTMIG-MD. `DI/` 下只有 assumptions.md. 通过.

## 4. diff 范围核对

`git diff -U0` 共 70 个 hunk (`grep -c '^@@'`), 旧行号依次为: 36, 92, 275, 281, 284, 293, 326, 452, 463, 508, 510, 554, 566-569, 663, 665-666, 688-689, 799, 801-805, 847, 850, 854, 875-877, 914, 923, 944, 948, 973, 977, 984, 988, 993-995, 1001/1004-1006/1009-1011/1013/1015 (#52), 1025-1026, 1035, 1037, 1053, 1097, 1202, 1296, 1301-1304, 1312, 1335, 1364-1365, 1579-1662 (§8), 1893, 1895, 2003, 2072, 2075, 2406, 2487, 2555, 2560-2561, 2626, 2710, 2714, 2738, 2746, 2783-2785, 2792. 每一处都能对上清单中的某一条, 没有清单外改动. (同一工作区里另有 5 个文件有改动, 不属本次复核范围.)

## 5. 遗漏清单 (修订后文件中仍有的同类错误)

| # | 类别 | 04 L | 原文 | 应为 | KB 出处 |
|---|---|---|---|---|---|
| O1 | Core / 变量 | 1288 | 记录级跨域关系 "RELTYPE = "ONE" (一对一) 或 "MANY"" | 记录级关系中 RELTYPE 为空. RELTYPE 只在数据集级关系中使用. 这条与修订后的 L1304 矛盾 | RELREC/spec.md:59; ch08 §8.2.2 示例 RELTYPE 列为空 (ch08 ~L100-130) |
| O2 | Core / 变量 | 1292 | 同域记录关系 "常用 RELTYPE = "MANY"" | 同上, 应为空 | 同上 |
| O3 | Core | 1295 | 数据集级关系 "IDVAR 可为空, 只填 RDOMAIN + RELID" | IDVAR 是 Req, 应填合并键 (如 TULNKID); 为空的是 USUBJID 和 IDVARVAL; RELTYPE 要填 ONE/MANY. 这条与修订后的 L1302 矛盾 | RELREC/spec.md:34; ch08 §8.3.1 (L156-167, "USUBJID and IDVARVAL are null") |
| O4 | Core / 变量 | 489-492 (§1.10, smoke Q10 主答案) | 记录级 AE↔CM 示例中 RELTYPE 填了 ONE, 并解释为"一对一" | 两行的 RELTYPE 都应为空; 删除对 ONE/MANY 的说明 (或改为"仅数据集级关系使用") | RELREC/spec.md:59; ch08 §8.2.2 示例 1 (AE↔CM, RELTYPE 为空) |
| O5 | Core | 444 | QORIG "来源 (可选)" | QORIG Core=Req (QEVAL=Exp, 写成"可选"也不准确) | SUPPQUAL/spec.md (QORIG=Req, QEVAL=Exp) |
| O6 | 计数 | 432 | "SUPPAE 结构变量 (必填 6 字段)" (表中列了 10 个) | Req 有 7 个: STUDYID / RDOMAIN / USUBJID / QNAM / QLABEL / QVAL / QORIG; IDVAR / IDVARVAL / QEVAL 为 Exp | SUPPQUAL/spec.md |
| O7 | 计数 / Core | 106 | "Exp (约 10 个): AESER, … AEHLGTCD" | Exp 有 16 个 (与修订后的 L1025 相同, 漏了 AEBODSYS / AEBDSYCD / AESOC / AESOCCD / AESTDTC / AEENDTC) | AE/spec.md (与 #23 同源) |
| O8 | Core | 107 | Perm 列表末尾写"所有 timing 变量" | 应为"AESTDTC / AEENDTC 以外的 timing 变量" (这两个是 Exp) | AE/spec.md (与 #24 同源) |
| O9 | 计数 / Core | 1543 (§6.3 标准回答模板) | "Exp (10 个左右): AESER / … / AEHLGTCD" | Exp 有 16 个, 同 O7 | AE/spec.md |
| O10 | 变量存在 | 1192 | §2.19 "CE, DS, DV 类似" (即不使用 --OCCUR/--STAT) | CE 有 CEOCCUR / CESTAT / CEREASND (均为 Perm), HO、MH 也有这三个变量; DS、DV、BE 的 spec 中没有. L1188 标题"Events Class 不用 --OCCUR/--STAT"也以偏概全 | CE/spec.md (CEOCCUR/CESTAT/CEREASND=Perm); AE/assumptions.md:78 只针对 AE |
| O11 | 命名 / 计数 (扫描误判) | 1391, 1393, 1394 | 拆分数据集名 QSHAMA / QSHAMD, SUPPQSHAMA; "RDOMAIN 可填完整 dataset name (如 QSHAMA)" | 拆分数据集名最多 4 个字符, 即域代码后最多加 2 个字符 (如 QS36); SUPP 同步为 SUPPQS36; RDOMAIN 只有在拆分 FA 的数据集级关系中才可填 4 字符数据集名, SUPP-- 中仍填 2 字符域代码 | ch04 §4.1.7 (ch04:64), 第 6、7、8 条 (ch04:78-80) |
| O12 | 命名 / 计数 (扫描误判) | 1392, 1426 | "原 domain + 2-4 字符 suffix" | "最多加 2 个字符, 总长不超过 4" | ch04 §4.1.7 第 6 条 |
| O13 | 命名 (扫描误判) | 1427, 1428 | 示例 QSHAMA / QSHAMD / QSEQ5D、SUPPQSHAMA / SUPPQSHAMD | 改为合法示例, 如 QS36 / SUPPQS36、FACM / SUPPFACM | ch04 §4.1.7 第 6、7 条 |
| O14 | 命名 (扫描误判) | 2562 | "拆成 QSHAMD / QSHAMA 等 (ch04 §3 Dataset Splitting)" | 同 O13; 章节号改为 ch04 §4.1.7 | ch04:64 |
| O15 | 指针 (与 #73-75 同源) | 1369 | `ch04 … §4.1.4.10 (EPOCH)` | §4.1.3.1 | ch04:27 |
| O16 | 指针 (与 #62-72 同源) | 419, 473, 494, 1284 | "ch04 §8" / "ch04_general_assumptions.md §8 Representing Relationships and Data" | ch08 (`chapters/ch08_relationships.md`) | ch08:1 |
| O17 | 指针 | 386, 411, 571, 585, 1355, 1764 | Study Day 写成 "ch04 §4.4.3"; L411 还写了 "§4.4.4 (ISO 8601 format)" | Study Day 在 §4.4.4 (ch04:871); ISO 8601 在 §4.4.1 (ch04:719); §4.4.3 是 --DUR / Intervals | ch04:719/800/871 |
| O18 | 指针 | 557, 773/783, 1384, 1390/1401 | §4.1.2 (General Observation Classes) / §4.2.7 (Baseline) / §4.4.2 (Visit) / §3, §3.x (Dataset Splitting) | §4.1.2 实为 Relationship to Analysis Datasets, 应改指 ch08 §8.6.1 Guidelines for Determining the General Observation Class (ch08:288); Baseline 在 §4.5.9 (ch04:1564); Visit 在 §4.4.5 (ch04:896); 拆分在 §4.1.7 (ch04:64) | ch04 标题行 |
| O19 | 域名全称 (与 #46-51 同一标准) | 2022, 2076, 2700; 2643; 2652; 648/652; 833/2552 | RS (Disease Response); MI (Microscopic Finding); OE (Ophthalmic Exam); EG (ECG); QS (Questionnaire) | Disease Response and Clin Classification; Microscopic Findings; Ophthalmic Examinations; ECG Test Results; Questionnaires | RS/MI/OE/EG/QS spec.md:1 |
| O20 | 变量命名 | 913 | SUPPAE QNAM="AERASHARE" | 共 9 个字符, 超过 QNAM ≤ 8 的上限; 应改为不超过 8 个字符的名字 (如 "AERASHAR" 或 "RASHAREA") | SUPPQUAL/spec.md:59 (QNAM 不得超过 8 个字符) |
| O21 | 变量存在 (Topic) | 544, 1132 | Interventions 的 Topic 为 "`--TRT` 或 `--TERM` (某些域)" | KB 中 7 个 Interventions 域的 Topic 都是 --TRT, 没有用 --TERM 的 | §3 / sec8 比对 (AG/CM/EC/EX/ML/PR/SU 的 Role=Topic 均为 --TRT) |
| O22 | Core | 1042, 1052 | LB / VS 的 Exp 列表中写"各种 timing" | timing 变量中只有 VISITNUM 和 LBDTC / VSDTC 是 Exp, 其余 (VISIT、--DY、--TPT 等) 都是 Perm | LB/spec.md, VS/spec.md (与 O8 同源) |

说明:
- O1-O14 和 O20-O22 属于 brief 规定的 4 类 (Core / 变量是否存在 / 名称与 Class / 计数). O15-O18 是指针错误, 与写作方 #62-75 修过的是同一类. O19 是写作方在 #46-51 中修过的同类缩写.
- 范围外、仅供参考 (CT 取值, 不在 4 类内): L1998 把 DSDECOD 的 codelist 写成 "C66731" (KB 中 C66731 是 Sex, terminology/core/dm.md:54); L1998/2344/2773 中 DSDECOD 写成 "SCREENING FAILURE", 而 CT 原文是 "SCREEN FAILURE" (terminology/core/disposition.md:29).

### 写作方扫描剩余命中 (step_10_scan_after.tsv) 的理由判断

| 理由 | 判断 |
|---|---|
| ADaM 变量作为反例引用 (TRTA / TRTP / TRTACD) | 成立 |
| QNAM 是 sponsor 自定义示例 (AERESPPD / AEAREA / CMINDC2 / AETERM1 / AESOSP) | 成立. AETERM1 符合 ch04 §4.5.3.2 (ch04:1410); AESOSP 是 AE/assumptions.md:67 中的标准 QNAM |
| QSHAMA 等是拆分数据集名示例 | **不成立**. 这些名字违反 ch04 §4.1.7 第 6 条的 4 字符上限, 是错误示例 → O11-O14 |
| BESYLATE / PROPOFOL / PREG 是 CT 或取值 | 成立 |
| LBLNKID 是 --LNKID 的合法实例 | 成立 (ch04:45, 通用 Identifier 允许使用) |
| DS (DSDECOD=...) 等是取值描述; L553-555、L1963 的 Class 判定 | 成立. CM=Interventions、DV=Events、LB/IE=Findings 均与 KB 一致. 取值本身另有问题, 见上方"范围外" |
| COUNT review 命中 | 扫描**没有**命中 L106 / L1543 的 "约 10 个", 这是扫描规则的漏洞 → O7 / O9 |

### 独立通读范围
修订 diff 中 §8 以外的全部 hunk 都已逐行查看. §1.1-§1.26 全部 (L36-1058, 包括 L470-480 和 §1.24/§1.24b L945-1001; Method B/C/D 行与 PP/PC/assumptions.md:46-49 一致, PPRFTDTC=Exp、PC/PPGRPID=Perm 也与 KB 一致)、§2 全部 (L1059-1207)、§4 全部 (L1280-1451); §9 之后读了 §12.3 (TA 表)、§13、§18、§23.3-23.4、§24.3. 另外用程序扫描了全文所有带 Core 值的表格行和行内写法 (变量 + Req/Exp/Perm), 逐一与 KB spec 比对. 除 O5 外没有发现新的 Core 不一致 (AESER=Req 的命中出现在 L1536 的提问句中, 不算错误).

## 6. 可复跑命令 (在仓库根目录执行)

```bash
# KB 与标签一致
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ_TAG
# hunk 列表
git diff -U0 -- releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md | grep '^@@'
# 某个变量在所有 spec 中的 Core 值
python3 - AEBODSYS QORIG <<'PY'
import re,glob,sys
for f in sorted(glob.glob('knowledge_base/domains/*/spec.md')):
    v=None
    for i,l in enumerate(open(f),1):
        m=re.match(r'### (\S+)',l); v=m.group(1) if m else v
        m=re.match(r'- \*\*Core:\*\* (\S+)',l)
        if m and v in sys.argv[1:]: print(f.split('/')[2],v,m.group(1))
PY
# §1 条目数
awk '/^## §1\./{f=1;next} /^## /{f=0} f&&/^### /' releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md | wc -l
# §8 每个 Class 的 spec 数
for f in knowledge_base/domains/*/spec.md; do sed -n 3p $f | sed 's/> Class: \(.*\) |.*/\1/'; done | sort | uniq -c
# 遗漏定位
grep -n -E 'RELTYPE = "ONE" \(一对一\)|常用 RELTYPE|IDVAR 可为空|必填 6 字段|QORIG \| 来源|约 10 个|10 个左右|CE, DS, DV 类似|QSHAMA|2-4 字符|§4\.1\.4\.10|ch04 §8|ch04 §4\.4\.3|§4\.2\.7|§3\.x|ch04 §3' releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md
sed -n 98,130p knowledge_base/chapters/ch08_relationships.md   # 记录级 RELREC 示例: RELTYPE 为空
sed -n 64,92p knowledge_base/chapters/ch04_general_assumptions.md  # §4.1.7 拆分命名规则
python3 -c "import re;t=open('knowledge_base/domains/CE/spec.md').read();print([v for v in ('CEOCCUR','CESTAT','CEREASND') if '### '+v in t])"
```

### 附: §8 全量比对脚本 (`python3 sec8.py`, 在仓库根目录执行)

```python
import re,glob,collections
F='releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md'
L=open(F).read().split('\n')
s=next(i for i,l in enumerate(L) if l.startswith('## §8.')); e=next(i for i,l in enumerate(L) if l.startswith('## §9.'))
kb={}
for f in sorted(glob.glob('knowledge_base/domains/*/spec.md')):
    d=f.split('/')[2]; t=open(f).read().split('\n')
    name=re.match(r'# (\S+) — (.*)',t[0]).group(2)
    cs=next((x for x in t[:6] if x.startswith('> Class')),'')
    m=re.match(r'> Class: (.*?) \| Structure: (.*)',cs)
    topics=[];var=None
    for x in t:
        mm=re.match(r'### (\S+)',x)
        if mm: var=mm.group(1)
        if x.strip()=='- **Role:** Topic' and var: topics.append(var)
    kb[d]=(name,m.group(1) if m else cs,m.group(2) if m else '',topics)
sec=None;cnt=collections.Counter();seen=set();bad=0
for i in range(s,e):
    l=L[i]
    if l.startswith('### '): sec=l; print(l)
    m=re.match(r'\| (\w+) \| (.*?) \| (.*?) \| (.*) \|$',l)
    if m and m.group(1) not in('Domain',) and not m.group(1).startswith(':'):
        d,n,tp,st=m.groups(); cnt[sec]+=1; seen.add(d)
        if d not in kb: print(f'  L{i+1} {d}: not in KB spec (row: {n} | {tp})'); continue
        kn,kc,ks,kt=kb[d]; issues=[]
        if n!=kn: issues.append(f'name KB={kn!r}')
        if st!=ks: issues.append(f'struct KB={ks!r}')
        tpv=tp.split()[0]
        if (kt and tpv not in kt) or (not kt and tpv!='—'): issues.append(f'topic KB={kt}')
        print(f'  L{i+1} {d} class={kc} {"OK" if not issues else "; ".join(issues)}')
        bad+=bool(issues)
print('rows',sum(cnt.values()),dict((k[:30],v) for k,v in cnt.items()))
print('KB spec domains not in §8:',sorted(set(kb)-seen),'| total spec',len(kb),'| issues',bad)
print('class values:',collections.Counter(v[1] for v in kb.values()))
```

### 附: 全文 Core 扫描脚本 (`python3 corescan.py | grep -v AMBIG`; AMBIG 行要按所在域人工核对)

```python
import re,glob,collections,sys
F='releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md'
core=collections.defaultdict(dict)  # var -> {dom:core}
for f in sorted(glob.glob('knowledge_base/domains/*/spec.md')):
    d=f.split('/')[2]; var=None
    for l in open(f):
        m=re.match(r'### (\S+)',l)
        if m: var=m.group(1)
        m=re.match(r'- \*\*Core:\*\* (\S+)',l)
        if m and var: core[var][d]=m.group(1)
L=open(F).read().split('\n')
CORE=r'\*{0,2}(Req|Exp|Perm)\*{0,2}'
hdr=''
for i,l in enumerate(L,1):
    if l.startswith('#'): hdr=l[:60]
    found=[]
    if l.startswith('|'):
        cells=[c.strip() for c in l.strip('|').split('|')]
        v=re.sub(r'[`*]','',cells[0]).split('.')[-1]
        for c in cells[1:]:
            m=re.fullmatch(CORE,c)
            if m: found.append((v,m.group(1)));break
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{2,7})\b\s*(?:\(|=|: ?Core=|Core=)\s*'+CORE+r'\b',l):
        found.append((m.group(1),m.group(2)))
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{2,7})\*{0,2}[^|\n]{0,40}?Core=\*{0,2}(Req|Exp|Perm)',l):
        found.append((m.group(1),m.group(2)))
    for v,c in set(found):
        if v not in core: 
            print(f'L{i}\tNOVAR\t{v}\t{c}\t{hdr}'); continue
        vals=core[v]
        if c not in vals.values():
            print(f'L{i}\tMISMATCH\t{v}\tdoc={c}\tKB={vals}\t{hdr}')
        elif len(set(vals.values()))>1:
            print(f'L{i}\tAMBIG\t{v}\tdoc={c}\tKB={vals}\t{hdr}')
```

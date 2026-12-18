# Gemini 04 全文专项修订清单 (2026-12-18)

> bot 受托代裁第 1 条。生成: `python3 .work/14_platforms_kb_refresh/work/fix_gemini04.py <04> knowledge_base <本文件>`。
> 行号为修订前 v1.6 (commit 9b29d49c) 的行号; KB 出处相对 `knowledge_base/`。

| # | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|
| 1 | Core | L92 | \| AEBODSYS \| Body System \| Perm \| | \| AEBODSYS \| Body System \| Exp \| | domains/AE/spec.md §AEBODSYS Core=Exp |
| 2 | Core | L566 | - **RFXSTDTC**: Reference Start Date for Study Treatment (详细首给药). Core=Perm. | - **RFXSTDTC**: Reference Start Date for Study Treatment (详细首给药). Core=Exp. | domains/DM/spec.md §RFXSTDTC Core=Exp |
| 3 | Core | L567 | - **RFXENDTC**: Reference End Date for Study Treatment. Core=Perm. | - **RFXENDTC**: Reference End Date for Study Treatment. Core=Exp. | domains/DM/spec.md §RFXENDTC Core=Exp |
| 4 | Core | L568 | - **RFICDTC**: Informed Consent Date. Core=Perm. | - **RFICDTC**: Informed Consent Date. Core=Exp. | domains/DM/spec.md §RFICDTC Core=Exp |
| 5 | Core | L569 | - **RFPENDTC**: End of Participation Date. Core=Perm. | - **RFPENDTC**: End of Participation Date. Core=Exp. | domains/DM/spec.md §RFPENDTC Core=Exp |
| 6 | Core | L663 | \| EGORRESU \| Exp \| | \| EGORRESU \| Perm \| | domains/EG/spec.md §EGORRESU Core=Perm |
| 7 | Core | L665 | \| EGSTRESN \| Exp \| | \| EGSTRESN \| Perm \| | domains/EG/spec.md §EGSTRESN Core=Perm |
| 8 | Core | L666 | \| EGSTRESU \| Exp \| | \| EGSTRESU \| Perm \| | domains/EG/spec.md §EGSTRESU Core=Perm |
| 9 | Core | L688 | \| EXDOSFRQ \| Exp \| | \| EXDOSFRQ \| Perm \| | domains/EX/spec.md §EXDOSFRQ Core=Perm |
| 10 | Core | L689 | \| EXROUTE \| Exp \| | \| EXROUTE \| Perm \| | domains/EX/spec.md §EXROUTE Core=Perm |
| 11 | Core | L799 | \| USUBJID \| Exp \| (若 dataset 级关系可空) \| | \| USUBJID \| **Req** \| \| | domains/CO/spec.md §USUBJID Core=Req |
| 12 | Core | L801 | \| COREF \| Exp \| | \| COREF \| Perm \| | domains/CO/spec.md §COREF Core=Perm |
| 13 | Core | L802 | \| COVAL \| Exp \| | \| COVAL \| **Req** \| | domains/CO/spec.md §COVAL Core=Req |
| 14 | Core | L803 | \| RDOMAIN \| Exp \| 父域代码 (如 "AE") \| | \| RDOMAIN \| Perm \| 父域代码 (如 "AE") \| | domains/CO/spec.md §RDOMAIN Core=Perm |
| 15 | Core | L804 | \| IDVAR \| Exp \| 父域 join 字段 (如 "AESEQ") \| | \| IDVAR \| Perm \| 父域 join 字段 (如 "AESEQ") \| | domains/CO/spec.md §IDVAR Core=Perm |
| 16 | Core | L805 | \| IDVARVAL \| Exp \| 父域对应值 \| | \| IDVARVAL \| Perm \| 父域对应值 \| | domains/CO/spec.md §IDVARVAL Core=Perm |
| 17 | Core | L847 | \| QSCAT \| Exp \| | \| QSCAT \| **Req** \| | domains/QS/spec.md §QSCAT Core=Req |
| 18 | Core | L850 | \| QSSTRESN \| Exp \| | \| QSSTRESN \| Perm \| | domains/QS/spec.md §QSSTRESN Core=Perm |
| 19 | Core | L875 | \| DVDECOD \| Exp \| | \| DVDECOD \| Perm \| | domains/DV/spec.md §DVDECOD Core=Perm |
| 20 | Core | L876 | \| DVCAT \| Exp \| | \| DVCAT \| Perm \| | domains/DV/spec.md §DVCAT Core=Perm |
| 21 | Core | L877 | \| DVSTDTC \| Exp \| | \| DVSTDTC \| Perm \| | domains/DV/spec.md §DVSTDTC Core=Perm |
| 22 | Core | L1301 | - USUBJID (可空, dataset 级时)<br>- IDVAR (可空) — 父域中 join 字段名, 通常 --SEQ<br>- IDVARVAL (可空) — 父域对应值 (**Char**)<br>- RELTYPE (Req) — ONE / MANY<br> | - USUBJID (Exp; 数据集级关系时为空)<br>- IDVAR (Req) — 父域中用来识别相关记录的变量名, 如 --SEQ / --GRPID<br>- IDVARVAL (Exp; 数据集级关系时为空) — 父域对应值 (**Char**)<br>- RELTYPE (Exp) — ONE / MANY, 只在数据集级关系 (§8.3) 中填写<br> | domains/RELREC/spec.md §USUBJID=Exp, §IDVAR=Req, §IDVARVAL=Exp, §RELTYPE=Exp (Notes: Used only when identifying a relationship between datasets) |
| 23 | Core | L1025 | - Exp (~10): AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD, AEBDSYCD, AESOC, AESOCD, AESER, AEREL, AEACN | - Exp (16): AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD, AEBODSYS, AEBDSYCD, AESOC, AESOCCD, AESER, AEACN, AEREL, AESTDTC, AEENDTC | domains/AE/spec.md: Core=Exp 共 16 个 (含 AEBODSYS、AESOCCD、AESTDTC、AEENDTC); AESOCD 不存在, 应为 AESOCCD |
| 24 | Core | L1026 | - Perm (其余): AESEV, AEBODSYS, AESCAT, AECAT, AESHOSP, AESLIFE, AESDTH, AESDISAB, AESCONG, AESMIE, AESCAN, AESOD, AESINTV, AEUNANT, AEACNOTH, AEACNDEV, AEOUT, AECONTRT, AETOXGR, AEPATT, AERELNST, AELAT, AELOC, 所有 timing | - Perm (其余): AESEV, AESCAT, AECAT, AESHOSP, AESLIFE, AESDTH, AESDISAB, AESCONG, AESMIE, AESCAN, AESOD, AESINTV, AEUNANT, AEACNOTH, AEACNDEV, AEOUT, AECONTRT, AETOXGR, AEPATT, AERELNST, AELOC, 以及 AESTDTC / AEENDTC 以外的 timing 变量 | domains/AE/spec.md: AEBODSYS=Exp; AELAT 不存在; AESTDTC/AEENDTC=Exp |
| 25 | Core | L1035 | RFICDTC, RFPENDTC, RFXSTDTC(Perm), DTHDTC | RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC | domains/DM/spec.md §RFXSTDTC Core=Exp |
| 26 | Core | L1053 | - Perm: VSPOS, VSLOC, VSLAT, VSMETHOD | - Perm: VSPOS, VSLOC, VSLAT | domains/VS/spec.md 无 VSMETHOD |
| 27 | Core | L2738 | DM.RFXSTDTC (Perm, 若 RFSTDTC 不等于 first dose) | DM.RFXSTDTC (Exp, 若 RFSTDTC 不等于 first dose) | domains/DM/spec.md §RFXSTDTC Core=Exp |
| 28 | Core | L275 | - **ACTARMCD / ACTARM 都在 SDTM DM 域 Permissible slot** (对照 | - **ACTARMCD / ACTARM 都是 SDTM DM 域的 Expected 变量** (对照 | domains/DM/spec.md §ACTARMCD/§ACTARM Core=Exp |
| 29 | Core | L281 | **全部 Permissible 集合里, 但 Core=Exp** (非 Req), 实际几乎必填. | **全部 Core=Exp (Expected, 非 Req)**: 变量必须出现在数据集中, 个别值可以为空. | domains/DM/spec.md; chapters/ch04_general_assumptions.md §4.1.5 (Expected variables) |
| 30 | Core | L284 | 1. 明确 ACTARM/ACTARMCD 是 DM 域变量 (Permissible slot, 对照 DM/spec.md L230-246) | 1. 明确 ACTARM/ACTARMCD 是 DM 域变量 (Core=Exp, 对照 DM/spec.md L230-246) | domains/DM/spec.md L230-246 |
| 31 | Core | L293 | ACTARM/ACTARMCD 本身就在 SDTM DM 域 Permissible 变量 slot (DM/spec.md L230-246) | ACTARM/ACTARMCD 本身就是 SDTM DM 域的 Expected 变量 (DM/spec.md L230-246) | domains/DM/spec.md L230-246 |
| 32 | Core | L1037 | ACTARM / ACTARMCD **在 SDTM DM 域 Permissible 变量集合** (Order 26, 27, Core=Exp) | ACTARM / ACTARMCD **是 SDTM DM 域的 Expected 变量** (Order 26, 27, Core=Exp) | domains/DM/spec.md §ACTARMCD Order 26 / §ACTARM Order 27 |
| 33 | Core | L2746 | DM.ACTARMCD / DM.ACTARM (DM 域 Permissible slot, Core=Exp) | DM.ACTARMCD / DM.ACTARM (DM 域 Expected 变量, Core=Exp) | domains/DM/spec.md |
| 34 | 变量 | L914 | - **选项 B**: FA 域 1 record, FAOBJ="AE" + FAREF 指向 AE 记录 | - **选项 B**: FA 域 1 record, FAOBJ 填事件名 (如 "RASH"), 需要时用 RELREC 关联 AE 父记录 | domains/FA/spec.md (无 FAREF); domains/FA/assumptions.md §6.4 (--OBJ 为事件/干预名) |
| 35 | 变量 | L2072 | - `NEWLRESP` — New Lesion Response (是否有新病灶) | - `NEWLIND` — New Lesion Indicator (是否有新病灶) | terminology/core/oncology_part1.md C96782: NEWLIND (C142362); KB 无 NEWLRESP |
| 36 | 变量 | L2075 | - `PROGR` — Progression indicator<br> | - `NEWLPROG` — New Lesion Progression (新病灶是否提示进展)<br> | terminology/core/oncology_part1.md C96782: NEWLPROG (C103420); KB 无 PROGR |
| 37 | 变量 | L2555 | - 用 LBLNKID 或 SUPPLB.RELREC 关联两条 | - 用 LBLNKID (--LNKID) 或 RELREC 关联两条 | chapters/ch04_general_assumptions.md §4.2.6 (--LNKID); chapters/ch08_relationships.md §8.2 (RELREC); "SUPPLB.RELREC" 不是 SDTM 结构 |
| 38 | 变量 | L2710 | AE.AEACN="DRUG WITHDRAWN" + CM.CMREAS="AE-related" (若 CM 因 AE 停药) | CM.CMRSDISC 填停药原因 (若 CM 因 AE 停用; AE.AEACN 只描述对研究治疗采取的措施) | domains/CM/spec.md §CMRSDISC (Reason the Intervention Was Discontinued, Perm; 无 CMREAS); domains/AE/spec.md §AEACN Notes |
| 39 | 变量 | L1893 | 通过 **`--MIDS`** 变量 (引 SM 的 MIDS 实例名) + **`--RELMIDS`** (相对时序) 关联到该 milestone | 通过 **`MIDS`** 变量 (引 SM 的 MIDS 实例名, 不带域前缀) + **`RELMIDS`** (相对时序) / **`MIDSDTC`** 关联到该 milestone | model/02_observation_classes.md §3.1.5 Timing: MIDS / RELMIDS / MIDSDTC (无 -- 前缀); chapters/ch04 §4.4.11 |
| 40 | 变量 | L1895 | general observation 的 `--MIDS` 值找不到 target | general observation 的 `MIDS` 值找不到 target | model/02_observation_classes.md (MIDS 无前缀) |
| 41 | 变量 | L2783 | - `--MIDS` (直接关联 Milestone, 域前缀)<br>- `--MIDSTYPE` (冗余, 确认 milestone 类型)<br>- `--RELMIDS` (事件相对 milestone 的时序, 如 "AT MILESTONE" / "BEFORE") | - `MIDS` (Disease Milestone Instance Name, 直接关联 milestone 实例; 不带域前缀)<br>- `RELMIDS` (Temporal Relation to Milestone Instance, 观察相对 milestone 的时序)<br>- `MIDSDTC` (Disease Milestone Instance Date/Time)<br>- (`MIDSTYPE` 只在 TM / SM 中, 不在一般观察类域中) | model/02_observation_classes.md L387-389; domains/SM/spec.md, domains/TM/spec.md (MIDSTYPE) |
| 42 | 变量 | L2714 | 然后在相关 observation class 域用 MIDS / MIDSTYPE 变量回指. MIDS 优于 RELREC (更标准化, ch04 §4.4.10). | 然后在 SM 记录每个受试者的 milestone 实例, 相关 observation class 域用 MIDS / RELMIDS / MIDSDTC 回指. MIDS 优于 RELREC (更标准化, ch04 §4.4.11). | chapters/ch04_general_assumptions.md §4.4.11 (Linking and Disease Milestones); model/02 Timing |
| 43 | 域名 | L326 | #### CM (Concomitant Medication) 一条 | #### CM (Concomitant/Prior Medications) 一条 | domains/CM/spec.md 标题 |
| 44 | 域名 | L554 | - "Protocol Deviation" → Special Purpose (DV), 非标准三类. | - "Protocol Deviation" → Events (DV), 不是 Special-Purpose. | domains/DV/spec.md Class: Events |
| 45 | 域名 | L854 | - **FA** (Findings About Events/Interventions) = | - **FA** (Findings About Events or Interventions) = | domains/FA/spec.md 标题 |
| 46 | 域名 | L944 | ### §1.24 Non-Compartmental PK (PP) 域 | ### §1.24 Pharmacokinetics Parameters (PP) 域 | domains/PP/spec.md 标题 |
| 47 | 域名 | L948 | **SDTM 域**: PP (PK Parameters). Class: Findings. | **SDTM 域**: PP (Pharmacokinetics Parameters). Class: Findings. | domains/PP/spec.md 标题 |
| 48 | 域名 | L2003 | ### §14.2 TU (Tumor Identification) 核心变量 | ### §14.2 TU (Tumor/Lesion Identification) 核心变量 | domains/TU/spec.md 标题 |
| 49 | 域名 | L2560 | - **PC (PK Concentrations)**: | - **PC (Pharmacokinetics Concentrations)**: | domains/PC/spec.md 标题 |
| 50 | 域名 | L2561 | - **PP (PK Parameters)**: | - **PP (Pharmacokinetics Parameters)**: | domains/PP/spec.md 标题 |
| 51 | 域名 | L2626 | - **GF (Genomic Findings)**: | - **GF (Genomics Findings)**: | domains/GF/spec.md 标题 |
| 52 | 域名 | L1001 | ### §1.25 BE (Bulk Events / Genetics) 和 Microbiology (MB/MS)<br><br>**域简介**:<br>- **BE** (Bulk Events): 已废弃, 被 MB/MS 替代<br>- **MB** (Microbiology Specimen): 微生物采样<br>- **MS** (Microbiology Susceptibility): 抗生素敏感性<br><br>* … | ### §1.25 BE (Biospecimen Events) 和 Microbiology (MB/MS)<br><br>**域简介**:<br>- **BE** (Biospecimen Events): Events 类, 记录影响或可能影响标本的操作 (如采集、冻融、分装、运输); 与 BS、RELSPEC 一起由 SDTMIG-PGx 临时版迁入 v3.4. 不是 MB/MS 的前身, 也没有被替代<br>- **MB** (Microbiology Specimen): Findings 类, 微生物标本检测 (检出 /  … | domains/BE/spec.md 标题 Biospecimen Events, Class Events; BE/assumptions.md; MB/MS spec 无 MBPOS / MSORG; MS/assumptions.md 3-4 (NHOID, MSREFID↔BEREFID); MB/examples.md Example 1 relrec |
| 53 | 变量 | L2487 | ### §20.4 常见 --REQ/--EXP/--PERM Core 速查 | ### §20.4 常见 Req / Exp / Perm (Core) 速查 | --REQ / --EXP / --PERM 不是变量; Core 取值为 Req / Exp / Perm (chapters/ch04 §4.1.5) |
| 54 | 计数 | L36 | ## §1. 临床业务场景 → SDTM 映射 (15 条目, 覆盖 smoke v2 10 题) | ## §1. 临床业务场景 → SDTM 映射 (32 个条目 §1.1–§1.26, 覆盖 smoke v2 10 题) | 本文件 §1 下实有 32 个 ### 条目 |
| 55 | 表述 | L973 | **4 种 RELREC 方法** (按 --GRPID 使用情况, 选择取决于浓度↔参数关系基数): | **4 种 RELREC 方法** (按 RELREC 中 PC / PP 两侧用 --GRPID 还是 --SEQ 区分; 选哪种是 RELREC 行数与实现难度的取舍): | domains/PC/assumptions.md PC-PP Relating Records ("based on which linking variables are used in RELREC") + PC-PP Conclusions |
| 56 | 表述 | L977 | \| **A** (many-to-many) \| PCGRPID + PPGRPID \| 所有浓度记录共同计算所有参数 (相同 reference time point + analyte 共享一组浓度) \| 最少 \| | \| **A** (many-to-many) \| PCGRPID + PPGRPID \| PC、PP 两侧都按组引用; 需要在两侧分配 --GRPID (KB Example 1–4 都有示例) \| 最少 \| | domains/PC/assumptions.md PC-PP Conclusions; domains/PC/examples.md Examples 1-4 |
| 57 | 表述 | L984 | - **RELID** (RELREC.RELID): study 内 unique 标识每个 PC-PP 关系组 | - **RELID** (RELREC.RELID): 在 USUBJID 内唯一, 标识每个 PC-PP 关系组 | domains/RELREC/spec.md §RELID Notes: Unique value within USUBJID |
| 58 | 表述 | L988 | - 首选 Method A 当所有 PP 参数共用所有 PC 浓度 (最常见 NCA 场景, 记录数最少) | - 若所有受试者的所有参数都用全部浓度计算, 最简单的是数据集级 RELREC (USUBJID 为空, RELID 如 "A")<br>- 记录级关系中 Method A 的 RELREC 行数最少, 但 PC、PP 两侧都要分配 --GRPID | domains/PC/assumptions.md PC-PP Relating Datasets + PC-PP Conclusions |
| 59 | 表述 | L993 | - ❌ 只填 PPRFTDTC 不建 RELREC → 不满足 §6.3.5.9.3 文档要求 | - ❌ 只填 PPRFTDTC, 既不建 RELREC 也不在 analysis dataset metadata 中说明 → 不满足 §6.3.5.9.3 文档要求 | domains/PC/assumptions.md ("may be done in analysis dataset metadata or ... RELREC") |
| 60 | 表述 | L994 | - ❌ 跨 USUBJID 共用 PCGRPID/PPGRPID → 违反 --GRPID 同 subject scope | - ❌ 把不同受试者的记录当成同一组 → --GRPID 只在同一 USUBJID 内分组 (不同受试者可以使用相同的取值) | chapters/ch08_relationships.md §8.1 (--GRPID within USUBJID) |
| 61 | 表述 | L995 | - ❌ Method A 同时填 PCSEQ + PCGRPID → 应择一 (Method A 用 GRPID, Method D 用 SEQ) | - ❌ 在同一 RELID 下用 PCSEQ 和 PCGRPID 重复引用同一批 PC 记录 (注意: PCSEQ 是 Req, 必须有值; KB 也允许 GRPID 与 SEQ 混用的 hybrid 做法, 只是不要重复引用) | domains/PC/spec.md §PCSEQ Core=Req; domains/PC/examples.md Example 4 末尾 ("At least 2 other hybrid approaches would also be acceptable") |
| 62 | 指针 | L452 | **QNAM 命名规则 (ch04 §8.4)**: | **QNAM 命名规则 (ch08 §8.4)**: | chapters/ch08_relationships.md §8.4 |
| 63 | 指针 | L463 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.4 (Relating Non-Standard Variable Values)<br> | **源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.4 (Relating Non-standard Variable Values to a Parent Domain)<br> | chapters/ch08_relationships.md §8.4 |
| 64 | 指针 | L510 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.1-8.3 (RELREC 类型 + 示例), §4.4.10 (MIDS vs RELREC) | **源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.1-8.3 (RELREC 类型 + 示例), `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.11 (Disease Milestones; MIDS vs RELREC) | chapters/ch08_relationships.md §8.1-8.3; chapters/ch04 §4.4.11 (§4.4.10 是 Representing Time Points) |
| 65 | 指针 | L508 | - (5) 混淆 RELREC 和 Disease Milestone (ch04 §4.4.10 MIDS): Milestone 有专门 MIDS 变量, **优先用 MIDS 不用 RELREC**, 如 ch04 §4.4.10 明示. | - (5) 混淆 RELREC 和 Disease Milestone (ch04 §4.4.11 MIDS): Milestone 有专门 MIDS 变量, **优先用 MIDS 不用 RELREC**, 如 ch04 §4.4.11 明示. | chapters/ch04_general_assumptions.md §4.4.11 Linking and Disease Milestones |
| 66 | 指针 | L1097 | - Disease Milestone 关联 → **MIDS 优先**, 不 RELREC (ch04 §4.4.10). | - Disease Milestone 关联 → **MIDS 优先**, 不 RELREC (ch04 §4.4.11). | chapters/ch04 §4.4.11 |
| 67 | 指针 | L923 | **源路径**: `knowledge_base/domains/FA/spec.md`, `knowledge_base/chapters/ch04_general_assumptions.md` §6.4 | **源路径**: `knowledge_base/domains/FA/spec.md`, `knowledge_base/domains/FA/assumptions.md` §6.4 | domains/FA/assumptions.md §6.4 (ch04 无 §6.4) |
| 68 | 指针 | L1202 | - 用于 RELREC 的 IDVAR 替代 (ch04 §4.4.15). | - 可作为 RELREC 的 IDVAR 使用 (ch04 §4.2.6). | chapters/ch04 §4.2.6 Grouping Variables (--LNKID / --LNKGRP); ch04 无 §4.4.15 |
| 69 | 指针 | L1296 |    - ch04 §8.3 明示 |    - ch08 §8.3 明示 | chapters/ch08_relationships.md §8.3 |
| 70 | 指针 | L1312 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.1-8.3<br> | **源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.1-8.3<br> | chapters/ch08_relationships.md |
| 71 | 指针 | L1335 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.4<br> | **源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.4<br> | chapters/ch08_relationships.md §8.4 |
| 72 | 指针 | L2406 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.4 (Relating Non-Standard Variable Values), §4.5.3.2 (Long Text Truncation) | **源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.4 (Relating Non-standard Variable Values to a Parent Domain), `knowledge_base/chapters/ch04_general_assumptions.md` §4.5.3.2 (Text Strings Greater than 200 Characters) | chapters/ch08 §8.4; chapters/ch04 §4.5.3.2 |
| 73 | 指针 | L1364 | **EPOCH 变量** (ch04 §4.1.4.10): | **EPOCH 变量** (ch04 §4.1.3.1): | chapters/ch04 §4.1.3.1 EPOCH Variable Guidance |
| 74 | 指针 | L1365 | - EPOCH = ch04 §4.1.4.10 定义的 | - EPOCH = ch04 §4.1.3.1 定义的 | chapters/ch04 §4.1.3.1 |
| 75 | 指针 | L2792 | `knowledge_base/chapters/ch04_general_assumptions.md` §4.1.4.10 (EPOCH) | `knowledge_base/chapters/ch04_general_assumptions.md` §4.1.3.1 (EPOCH) | chapters/ch04 §4.1.3.1 |
| 76 | 计数 / 域名 / Class | L1579–§9 前 | §8 手写域速查表: 标题称 63 域实列 48 行; 含 KB 不存在的 SA (Clinical Safety); RS 名写成 Response Evaluations、UR 写成 Urinalysis、LB/EG/PC/PP/IE/FA/TU/TR/GF/TI/CM 名称缩写或不符; Special Purpose 漏 SM; SV/TV/TM/TD 等 Structure 与 KB 不符 | 整节按 KB 重新生成: 8 个 Class 小节, 64 行 (63 个 spec 域 + DI), 名称 / Class / Structure 取 KB 原文 | 各 `domains/*/spec.md` 标题与 Class/Structure 行; `domains/DI/assumptions.md` |

## 第二轮 (S10 attempt 2): 复核 PARTLY / 遗漏 O1-O22 / 写作方补扫

行号为第一轮修订后 (attempt 1 产物) 的行号. `复核#` 对应 `evidence/step_10_audit.md`.

| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|---|
| 77 | #36 | 变量含义 | L2099 | - `NEWLPROG` — New Lesion Progression (新病灶是否提示进展) | - `NEWLPROG` — New Lesion Progression (基于新病灶的进展是否明确: EQUIVOCAL / UNEQUIVOCAL) | terminology/core/oncology_part1.md:294; domains/RS/examples.md (EQUIVOCAL / UNEQUIVOCAL) |
| 78 | #37 | 变量用法 | L2579 | - 用 LBLNKID (--LNKID) 或 RELREC 关联两条 | - 用 LBGRPID 或 RELREC 关联两条 (同一 LB 域内; --LNKID 用于跨域关联) | chapters/ch04 §4.2.6 (--LNKID 关联不同域); chapters/ch08 §8.1 (--GRPID), §8.2.1 (RELREC) |
| 79 | #76 | §8 Topic | L1677 | \| DI \| Device Identifiers \| SPDEVID (被标识的变量) \| | \| DI \| Device Identifiers \| — (KB 无 spec) \| | domains/DI/ 只有 assumptions.md, 无 spec, 无 Role=Topic 变量 |
| 80 | O1 | Core / 变量 | L1288 |    - RELTYPE = "ONE" (一对一) 或 "MANY" (一对多) |    - RELTYPE 留空 (记录级关系不填; ONE / MANY 只在数据集级关系中填写) | domains/RELREC/spec.md §RELTYPE (Used only when identifying a relationship between datasets); chapters/ch08 §8.2.2 Example 1 (RELTYPE 列为空) |
| 81 | O2 | Core / 变量 | L1292 |    - 常用 RELTYPE = "MANY" (一对多) |    - RELTYPE 同样留空 | domains/RELREC/spec.md §RELTYPE; chapters/ch08 §8.2.2 |
| 82 | O3 | Core | L1295 |    - IDVAR 可为空 (dataset-level), 只填 RDOMAIN + RELID |    - USUBJID 和 IDVARVAL 为空; IDVAR (Req) 填两个数据集的合并键 (如 TULNKID / TRLNKID); RELTYPE 填 ONE / MANY | domains/RELREC/spec.md §IDVAR Core=Req; chapters/ch08 §8.3.1 (USUBJID and IDVARVAL are null; TU ONE / TR MANY) |
| 83 | O4 | Core / 变量 | L488 | \| 1 \| ABC-001 \| AE \| ABC-001-0001 \| AESEQ \| "5" \| ONE \| "R001" \|<br>\| 2 \| ABC-001 \| CM \| ABC-001-0001 \| CMSEQ \| "3" \| ONE \| "R001" \| | \| 1 \| ABC-001 \| AE \| ABC-001-0001 \| AESEQ \| "5" \| \| "R001" \|<br>\| 2 \| ABC-001 \| CM \| ABC-001-0001 \| CMSEQ \| "3" \| \| "R001" \| | chapters/ch08 §8.2.2 Example 1 (AE↔CM 记录级, RELTYPE 为空) |
| 84 | O4 | Core / 变量 | L492 | - `RELTYPE="ONE"` 表示 AE 一条 → CM 一条 (一对一关系); `"MANY"` 表示一对多. | - 记录级关系 `RELTYPE` 留空; `ONE` / `MANY` 只用于数据集级关系 (ch08 §8.3). | domains/RELREC/spec.md §RELTYPE; chapters/ch08 §8.3.1 |
| 85 | O6 | 计数 / Core | L432 | **SUPPAE 结构变量 (必填 6 字段)**: | **SUPPAE 结构变量 (Req 7 个: STUDYID / RDOMAIN / USUBJID / QNAM / QLABEL / QVAL / QORIG; IDVAR / IDVARVAL / QEVAL 为 Exp)**: | domains/SUPPQUAL/spec.md (Req ×7, Exp ×3) |
| 86 | O5 | Core | L444 | \| QORIG \| 来源 (可选) \| "CRF" \| | \| QORIG \| 来源 (Req) \| "CRF" \| | domains/SUPPQUAL/spec.md §QORIG Core=Req |
| 87 | O5 | Core | L445 | \| QEVAL \| 评价者 (可选) \| "INVESTIGATOR" \| | \| QEVAL \| 评价者 (Exp) \| "INVESTIGATOR" \| | domains/SUPPQUAL/spec.md §QEVAL Core=Exp |
| 88 | O7 | 计数 / Core | L106 | - **Exp** (约 10 个): AESER, AEREL, AEACN, AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD | - **Exp** (16 个): AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD, AEBODSYS, AEBDSYCD, AESOC, AESOCCD, AESER, AEACN, AEREL, AESTDTC, AEENDTC | domains/AE/spec.md (Core=Exp 恰 16 个) |
| 89 | O8 | Core | L107 | / AESCAN / AESOD / 所有 timing 变量) | / AESCAN / AESOD / AESTDTC 与 AEENDTC 以外的 timing 变量) | domains/AE/spec.md §AESTDTC, §AEENDTC Core=Exp |
| 90 | O9 | 计数 / Core | L1543 | - Exp (10 个左右): AESER / AEREL / AEACN / AELLT / AELLTCD / AEPTCD / AEHLT / AEHLTCD / AEHLGT / AEHLGTCD | - Exp (16 个): AELLT / AELLTCD / AEPTCD / AEHLT / AEHLTCD / AEHLGT / AEHLGTCD / AEBODSYS / AEBDSYCD / AESOC / AESOCCD / AESER / AEACN / AEREL / AESTDTC / AEENDTC | domains/AE/spec.md (Core=Exp 恰 16 个) |
| 91 | O10 | 变量存在 | L1188 | ### §2.19 Events Class 不用 --OCCUR/--STAT | ### §2.19 AE 不用 --OCCUR/--STAT/--REASND | domains/AE/assumptions.md 第 10 条 (只针对 AE) |
| 92 | O10 | 变量存在 | L1192 | - CE, DS, DV 类似, 但部分 Event 域允许 --OCCUR (如 MH 的 MHOCCUR). | - 其他 Events 域不能类推: DS、DV、BE 的 spec 中没有这三个变量; CE、HO、MH 则有 --OCCUR / --STAT / --REASND (均为 Perm). | domains/CE\|HO\|MH/spec.md (CEOCCUR/CESTAT/CEREASND 等 Core=Perm); DS/DV/BE spec 无此三变量 |
| 93 | O21 | 变量存在 (Topic) | L544 |    - Interventions 类: `--TRT` (e.g., CMTRT) 或 `--TERM` |    - Interventions 类: `--TRT` (e.g., CMTRT); 7 个 Interventions 域 (AG/CM/EC/EX/ML/PR/SU) 都用 --TRT | domains/{AG,CM,EC,EX,ML,PR,SU}/spec.md Role=Topic 均为 --TRT |
| 94 | O21 | 变量存在 (Topic) | L1132 |   - Interventions: `--TRT` (CMTRT / EXTRT / AGTRT / PRTRT) 或 `--TERM` 某些域 |   - Interventions: `--TRT` (CMTRT / EXTRT / AGTRT / PRTRT; 7 个 Interventions 域都用 --TRT) | 同上 |
| 95 | O22 | Core | L1042 | LBSTNRLO, LBSTNRHI, LBNRIND, 各种 timing | LBSTNRLO, LBSTNRHI, LBNRIND, LBLOBXFL, VISITNUM, LBDTC (其余 timing 变量为 Perm) | domains/LB/spec.md (Exp 含 LBLOBXFL / VISITNUM / LBDTC; VISIT / LBDY / LBTPT 等为 Perm) |
| 96 | O22 | Core | L1052 | - Exp: VSORRES, VSORRESU, VSSTRESC, VSSTRESN, VSSTRESU, 各种 timing | - Exp: VSORRES, VSORRESU, VSSTRESC, VSSTRESN, VSSTRESU, VSLOBXFL, VISITNUM, VSDTC (其余 timing 变量为 Perm) | domains/VS/spec.md (Exp 含 VSLOBXFL / VISITNUM / VSDTC) |
| 97 | O20 | 变量命名 | L913 | SUPPAE QNAM="AERASHARE" QVAL | SUPPAE QNAM="RASHAREA" QVAL | domains/SUPPQUAL/spec.md §QNAM (不超过 8 个字符) |
| 98 | O18 | 指针 | L1390 | **SDTM 规则 (ch04 §3)**: | **SDTM 规则 (ch04 §4.1.7)**: | chapters/ch04 §4.1.7 Splitting Domains |
| 99 | O11 | 命名 | L1391 | - 可按 **QSCAT** (questionnaire type) 拆分: QSHAMA (HAM-A), QSHAMD (HAM-D), ... | - 可按 **QSCAT** (questionnaire type) 拆分 (拆分时 QSCAT 不能为空): 如 QS36 (SF-36) | chapters/ch04 §4.1.7 (--CAT must not be null; 第 6 条示例 QS36) |
| 100 | O12 | 命名 / 计数 | L1392 | - dataset name 格式: 原 domain + 2-4 字符 suffix | - dataset name 格式: 2 字符 domain code 后最多加 2 个字符 (总长 ≤ 4); FA 也可按父域拆, 如 FACM | chapters/ch04 §4.1.7 第 6 条 |
| 101 | O11 | 命名 | L1393 | - 拆分后 SUPP-- 同步拆: SUPPQSHAMA, SUPPQSHAMD | - 拆分后 SUPP-- 同步拆: SUPPQS36, SUPPFACM; SUPP-- 中 RDOMAIN 仍填 2 字符 domain code | chapters/ch04 §4.1.7 第 7 条 |
| 102 | O11 | 命名 | L1394 | - RELREC RDOMAIN 可填完整 dataset name (如 "QSHAMA") 或仅 domain code ("QS") | - RELREC 中只有拆分 FA 的数据集级关系才可在 RDOMAIN 填 4 字符 dataset name (如 "FACM"); 其他情况填 domain code | chapters/ch04 §4.1.7 第 8 条 |
| 103 | O18 | 指针 | L1401 | ch04_general_assumptions.md` §3.x (Dataset Splitting) | ch04_general_assumptions.md` §4.1.7 (Splitting Domains) | chapters/ch04 §4.1.7 |
| 104 | O12 | 命名 / 计数 | L1426 | - 拆分 dataset name: 2-4 字符 suffix 接原 domain code | - 拆分 dataset name: 原 2 字符 domain code 后最多加 2 个字符 (总长 ≤ 4) | chapters/ch04 §4.1.7 第 6 条 |
| 105 | O13 | 命名 | L1427 |   - 示例: QS → QSHAMA, QSHAMD, QSEQ5D |   - 示例: QS → QS36 (SF-36); FA → FACM (按父域 CM 拆) | chapters/ch04 §4.1.7 第 6 条 |
| 106 | O13 | 命名 | L1428 |   - 示例: SUPPQS → SUPPQSHAMA, SUPPQSHAMD |   - 示例: SUPPQS → SUPPQS36; SUPPFA → SUPPFACM | chapters/ch04 §4.1.7 第 7 条 |
| 107 | O14 | 命名 / 指针 | L2562 | 按 QSCAT 拆成 QSHAMD / QSHAMA 等 (ch04 §3 Dataset Splitting). | 按 QSCAT 拆成 QS36 等 (数据集名 ≤ 4 字符; ch04 §4.1.7 Splitting Domains). | chapters/ch04 §4.1.7 第 6 条 |
| 108 | O15 | 指针 | L1369 | §4.4 (Timing), §4.1.4.10 (EPOCH) | §4.4 (Timing), §4.1.3.1 (EPOCH) | chapters/ch04 §4.1.3.1 EPOCH Variable Guidance |
| 109 | O16 | 指针 | L419 | (对照 chapters/ch04_general_assumptions.md §8 Representing Relationships and Data) | (对照 chapters/ch08_relationships.md, Representing Relationships and Data) | chapters/ch08 (标题) |
| 110 | O16 | 指针 | L473 | **对比 (对照 ch04 §8)**: | **对比 (对照 ch08)**: | chapters/ch08 |
| 111 | O16 | 指针 | L494 | **RELREC 用途 (ch04 §8)**: | **RELREC 用途 (ch08)**: | chapters/ch08 |
| 112 | O16 | 指针 | L1284 | **RELREC 三种用法 (对照 ch04 §8)**: | **RELREC 三种用法 (对照 ch08)**: | chapters/ch08 |
| 113 | O17 | 指针 | L386 | (对照 ch04 §4.4.3 Study Day) | (对照 ch04 §4.4.4 Study Day) | chapters/ch04 §4.4.4 Use of the Study Day Variables |
| 114 | O17 | 指针 | L411 | §4.4.3 (Study Day), §4.4.4 (ISO 8601 format) | §4.4.4 (Study Day), §4.4.1 (ISO 8601 format) | chapters/ch04 §4.4.4; §4.4.1 Formats for Date/Time Variables |
| 115 | O17 | 指针 | L571 | **Study Day 计算依据** (ch04 §4.4.3): | **Study Day 计算依据** (ch04 §4.4.4): | chapters/ch04 §4.4.4 |
| 116 | O17 | 指针 | L585 | (RFSTDTC §, RFENDTC §), `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.3 | (RFSTDTC §, RFENDTC §), `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.4 | chapters/ch04 §4.4.4 |
| 117 | O17 | 指针 | L1355 | **Study Day 黄金公式** (ch04 §4.4.3): | **Study Day 黄金公式** (ch04 §4.4.4): | chapters/ch04 §4.4.4 |
| 118 | O17 | 指针 | L1764 | Day -1 是前一日. 源: ch04 §4.4.3. | Day -1 是前一日. 源: ch04 §4.4.4. | chapters/ch04 §4.4.4 |
| 119 | O18 | 指针 | L557 | ch04_general_assumptions.md` §4.1.2 (General Observation Classes) | ch08_relationships.md` §8.6.1 (Guidelines for Determining the General Observation Class) | chapters/ch08 §8.6.1; ch04 §4.1.2 实为 Relationship to Analysis Datasets |
| 120 | O18 | 指针 | L773 | **判定规则 (ch04 §4.2.7)**: | **判定规则 (ch04 §4.5.9)**: | chapters/ch04 §4.5.9 Baseline Values |
| 121 | O18 | 指针 | L783 | §LBBLFL (若有), `knowledge_base/chapters/ch04_general_assumptions.md` §4.2.7 | §LBBLFL (若有), `knowledge_base/chapters/ch04_general_assumptions.md` §4.5.9 | chapters/ch04 §4.5.9 |
| 122 | O18 | 指针 | L1384 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.2 | **源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.5 | chapters/ch04 §4.4.5 Clinical Encounters and Visits |
| 123 | 补扫 | 指针 | L593 | **SDTM 约定 (对照 ch04 §4.2)**: | **SDTM 约定 (对照 ch04 §4.2.5)**: | chapters/ch04 §4.2.5 Convention for Missing Values |
| 124 | 补扫 | 指针 | L612 | §4.2 (handling of missing values) | §4.2.5 (Convention for Missing Values) | chapters/ch04 §4.2.5 |
| 125 | 补扫 | 指针 | L1955 | `knowledge_base/chapters/ch04_general_assumptions.md` §3 (Datasets and Domains) | `knowledge_base/chapters/ch02_fundamentals.md` §2.2 (Datasets and Domains) | chapters/ch02 §2.2; ch04 无 §3 |
| 126 | 补扫 | 指针 | L2237 | `knowledge_base/chapters/ch04_general_assumptions.md` §4.1.2 (Interventions class) | `knowledge_base/model/02_observation_classes.md` §3.1.1 (The Interventions Observation Class) | model/02_observation_classes.md §3.1.1 |
| 127 | 补扫 | 指针 | L2529 | `knowledge_base/chapters/ch04_general_assumptions.md` §4 (Variable Naming) | `knowledge_base/chapters/ch04_general_assumptions.md` §4.2.1 (Variable-naming Conventions), §4.2.2 (Two-character Domain Identifier); `knowledge_base/chapters/ch02_fundamentals.md` §2.6 (Creating a New Domain) | chapters/ch04 §4.2.1, §4.2.2; chapters/ch02 §2.6 |
| 128 | O19 | 域名 | L648 | ### §1.15b ECG (EG) 域和 Findings Class 模式 | ### §1.15b ECG Test Results (EG) 域和 Findings Class 模式 | domains/EG/spec.md:1 |
| 129 | O19 | 域名 | L652 | **SDTM 域**: EG (ECG). Class: Findings. | **SDTM 域**: EG (ECG Test Results). Class: Findings. | domains/EG/spec.md:1 |
| 130 | O19 | 域名 | L833 | ### §1.19 Questionnaire (QS) 和 | ### §1.19 Questionnaires (QS) 和 | domains/QS/spec.md:1 |
| 131 | O19 | 域名 | L2552 | ### §21.2 Questionnaire (QS) 域 | ### §21.2 Questionnaires (QS) 域 | domains/QS/spec.md:1 |
| 132 | O19 | 域名 | L2022 | RS (Disease Response) | RS (Disease Response and Clin Classification) | domains/RS/spec.md:1 |
| 133 | O19 | 域名 | L2076 | ### §14.4 RS (Disease Response) 核心变量 | ### §14.4 RS (Disease Response and Clin Classification) 核心变量 | domains/RS/spec.md:1 |
| 134 | O19 | 域名 | L2700 | 同时在 **RS (Disease Response)** 记 | 同时在 **RS (Disease Response and Clin Classification)** 记 | domains/RS/spec.md:1 |
| 135 | O19 | 域名 | L2643 | ### §22.2 MI (Microscopic Finding) 病理微观 | ### §22.2 MI (Microscopic Findings) 病理微观 | domains/MI/spec.md:1 |
| 136 | O19 | 域名 | L2652 | ### §22.4 OE (Ophthalmic Exam) 眼科检查 | ### §22.4 OE (Ophthalmic Examinations) 眼科检查 | domains/OE/spec.md:1 |
| 137 | FYI | CT | L1998 | → DS.DSDECOD (C66731/C99078 或 sponsor CT) 标准化 | → DS.DSDECOD 用 NCOMPLT codelist (C66727) 的 "SCREEN FAILURE" 标准化 | domains/DS/spec.md §DSDECOD (NCOMPLT C66727); terminology/core/disposition.md:29 (C66731 实为 Sex) |
| 138 | FYI | CT | L2344 | - DS.DSDECOD="SCREENING FAILURE" → DM.ARMNRS="SCREEN FAILURE" | - DS.DSDECOD="SCREEN FAILURE" → DM.ARMNRS="SCREEN FAILURE" | terminology/core/disposition.md:29 |
| 139 | FYI | CT | L2775 | DS (DSDECOD="ADVERSE EVENT" / "WITHDRAWN BY SUBJECT" 等) | DS (DSDECOD="ADVERSE EVENT" / "WITHDRAWAL BY SUBJECT" 等) | terminology/core/disposition.md:22 (C49634 WITHDRAWAL BY SUBJECT) |
| 140 | FYI | CT | L2773 | DS (DSDECOD="SCREENING FAILURE") | DS (DSDECOD="SCREEN FAILURE") | terminology/core/disposition.md:29 |

## 第三轮 (S10 attempt 3): 第二轮复核 PARTLY #125 / R1-R14 / §4.2-§4.4

行号为第二轮修订后 (attempt 2 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r2.md`.

| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|---|
| 141 | R1 | Core | L1703 | A: 原则 AEDECOD Core=Req 不能空. 但 AE assumptions §2.c 允许: 若 AETERM 未在字典中, AEDECOD 可空 (记在 sponsor 文档). 源: `knowledge_base/domains/AE/assumptions.md` §2.c. | A: 不能. AEDECOD Core=Req, 必须有值; AETERM 应用标准字典 (如 MedDRA) 编码, 字典名和版本写在 Define-XML 中. 源: `knowledge_base/domains/AE/assumptions.md` 第 2 条 c 款. | domains/AE/assumptions.md:30 (2.c: It is a required variable and must have a value); AE/spec.md AEDECOD Core=Req |
| 142 | R3 | 数据集 | L2374 | - **SUPPQUAL** = 可选的**合并形式**, sponsor 可将所有 SUPP-- 合并成一个 SUPPQUAL 数据集提交 (FDA 允许两种形式)<br><br>**提交惯例**: SDTMIG v3.4 推荐**按域拆分** (SUPPAE + SUPPCM + ...), 不推荐合并 SUPPQUAL. 但有些审查端偏好合并形式. | - **SUPPQUAL** = 这类数据集的通用规格名 (Supplemental Qualifiers for [domain name]). SDTMIG v3.1 引入的单一 SUPPQUAL 合并数据集做法**已废止**<br><br>**提交规则**: 每个域对应一个 SUPP-- 数据集 (如 DM 的放 suppdm.xpt); 拆分域时可用更长的名字 (如 SUPPFAMH). | chapters/ch08 §8.4.2 (ch08:224, The single SUPPQUAL dataset option ... was deprecated); domains/SUPPQUAL/spec.md:1 |
| 143 | R2 | Core | L2384 | \| USUBJID \| Unique Subject ID \| Char \| (subject-level 或 record-level 时必填; dataset-level 可空) \| | \| USUBJID \| Unique Subject ID \| Char \| **Req**, 不能为空 \| | domains/SUPPQUAL/spec.md:31 USUBJID Core=Req; ch08 §8.4.1 |
| 144 | R2 | Core | L2385 | \| IDVAR \| 父域 join 字段名 \| Char \| "AESEQ" (通常) / null (dataset-level) \| | \| IDVAR \| 父域 join 字段名 \| Char \| "AESEQ" (通常); 父记录在 DM 时 IDVAR / IDVARVAL 为空 \| | chapters/ch08 §8.4.1 表后说明 (DM 例外) |
| 145 | R2/R4 | Core / 命名 | L2408 | **场景 3**: Dataset-level supplement (罕见).<br>- IDVAR 和 IDVARVAL 都空<br>- USUBJID 空<br>- QNAM="STUDYGROUP", QVAL="Phase II Cohort A" | **场景 3**: DM 的补充字段 (SUPPDM).<br>- 父记录在 DM (每个受试者一条), 所以 IDVAR 和 IDVARVAL 都空; USUBJID 照常填写<br>- 研究层级的信息不放 SUPP--, 放 TS 等试验设计域 | chapters/ch08 §8.4.1 (DM 例外; STUDYID/RDOMAIN/USUBJID 足以定位 DM 记录); SUPPQUAL/spec.md:31, :59 (QNAM ≤ 8) |
| 146 | R3 | 数据集 | L2795 | \| Sponsor 自定义字段 \| SUPP-- (per-domain) 或 SUPPQUAL (合并) \| §19 \| | \| Sponsor 自定义字段 \| SUPP-- (每域一个; 单一 SUPPQUAL 合并数据集已废止) \| §19 \| | chapters/ch08 §8.4.2 |
| 147 | R5 | 命名 | L2255 | \| 或填 RSTESTCD="BASELINE TUMOR BURDEN" \| | \| baseline 肿瘤负荷用 TR 记录 (如 TRTESTCD="SUMDIAM") \| | chapters/ch04:247 (--TESTCD ≤ 8, 只含字母数字下划线); domains/TR/examples.md (SUMDIAM) |
| 148 | R6 | 命名 | L2639 | - **MB (Microbiology Specimen)**: MBTESTCD="ORG" / "ORGNM" / "ORGCOLONY", MBORRES 填病原体名 | - **MB (Microbiology Specimen)**: MBTESTCD="MCORGIDN" (Microbial Organism Identification), MBORRES 填病原体名 | chapters/ch04:247; domains/MB/examples.md (MCORGIDN) |
| 149 | R7 | 命名 | L845 | \| QSTESTCD \| **Req** \| "EQ5-3M" (Mobility dimension code) \| | \| QSTESTCD \| **Req** \| "EQ5D0201" (QSTEST "EQ5D02-Mobility") \| | chapters/ch04:247; terminology/questionnaires/questionnaires_part12.md:203 |
| 150 | R8 | 命名 | L2671 | 支持尿常规 ("pH" / "SPEC_GRAV" / "PROTEIN" / "BLOOD") + semi-quantitative 结果 (trace/+/++/+++) + 其他泌尿发现. 业务边界: Label "Urinary System Findings" 比 Urinalysis 更广, 但 urinalysis 场景是其最常用子集. | 示例 "COUNT" / "LENGTH" / "RBLDFLW" (Renal Blood Flow). 业务边界: UR 记录肾、输尿管、膀胱、尿道的生理和形态学发现; 尿常规 (urinalysis, 如 pH / 尿蛋白) 是实验室检查, 放 LB (LBCAT="URINALYSIS"). | domains/UR/assumptions.md:5; UR/spec.md §URTESTCD (Examples COUNT/LENGTH/RBLDFLW); LB/assumptions.md:56; LB/examples.md (LBCAT URINALYSIS) |
| 151 | R8 | 域名 / 计数 | L2671 | URTESTCD 绑 C129942 (Urinary System Test Code) | URTESTCD 用 URNSTSCD codelist (C129942) | domains/UR/spec.md §URTESTCD (URNSTSCD) C129942 |
| 152 | R9 | 命名 | L897 | - 第 1 个后缀 QNAM 不带 numeric suffix (QNAM 直接等于父变量)<br>- 追加 1-digit 累加 (QNAM1, QNAM2, ...) | - 标准变量 (如 AETERM) 的超长部分: 每 200 字符一条 SUPP 记录, QNAM = 父变量名加 1 位数字 (AETERM1, AETERM2, ...)<br>- 本身就是 SUPP 变量的长文本: 第 1 个 QNAM 不带数字后缀, 其余加 1, 2, ... | chapters/ch04 §4.5.3.2 (ch04:1409-1410) |
| 153 | R10 | 计数 | L1872 | `knowledge_base/domains/TI/spec.md` (7 变量全) | `knowledge_base/domains/TI/spec.md` (共 8 个变量) | domains/TI/spec.md (STUDYID, DOMAIN, IETESTCD, IETEST, IECAT, IESCAT, TIRL, TIVERS) |
| 154 | R12 | 指针 | L239 | `knowledge_base/domains/PC/assumptions.md` (§3: Controlled Terminology Rules for Pharmacokinetics) | `knowledge_base/domains/PC/assumptions.md` (第 2 条: CDISC Controlled Terminology Rules for Pharmacokinetics) | domains/PC/assumptions.md:19 |
| 155 | R13 | 指针 | L2540 | **做法 (对照 LB/assumptions §3)**: | **做法 (对照 ch04 §4.5.1.1; LB assumptions 第 7 条)**: | chapters/ch04 §4.5.1.1 Original and Standardized Results; domains/LB/assumptions.md:76 (#7 LBORRESU 用 UNIT codelist) |
| 156 | R13 | 指针 | L2622 | `knowledge_base/domains/LB/assumptions.md` §3 (unit conversion) | `knowledge_base/chapters/ch04_general_assumptions.md` §4.5.1.1 (Original and Standardized Results); `knowledge_base/domains/LB/assumptions.md` 第 7 条 (LBORRESU 用 UNIT codelist) | 同上 |
| 157 | R14 | 计数 | L282 | 见 04 §3.1 第 20 条 | 见 04 §3.1 第 18 条 | 本文件 §3.1 (C142179 为第 18 条) |
| 158 | #125 | 指针 | L1955 | `knowledge_base/chapters/ch02_fundamentals.md` §2.2 (Datasets and Domains) | `knowledge_base/chapters/ch02_fundamentals.md` §2.4 (Datasets Other than General Observation Class Domains) | chapters/ch02:61-68 §2.4 (trial design datasets do not contain subject data) |
| 159 | 4.2 | Core | L1055 | **!! 通用规则**: 每域的 STUDYID / DOMAIN / USUBJID / --SEQ 必 Req; | **!! 通用规则**: 一般观察类域的 STUDYID / DOMAIN / USUBJID / --SEQ 都是 Req (RELREC、RELSUB 中 USUBJID 为 Exp); | 各 domains/*/spec.md (USUBJID 非 Req 只有 RELREC、RELSUB) |
| 160 | 4.2 | Core | L2514 | - STUDYID / DOMAIN / USUBJID / **--SEQ**: 全域 Req | - STUDYID / DOMAIN / USUBJID / **--SEQ**: 一般观察类域都是 Req | 同上 |
| 161 | 4.2 | Core | L1374 | - VISITNUM (Num, Exp in Findings): Visit 序号, 数字 | - VISITNUM (Num; 多数 Findings 域为 Exp, CP / IE / SC 为 Perm): Visit 序号, 数字 | domains/{CP,IE,SC}/spec.md VISITNUM Core=Perm |
| 162 | 4.2 | Core | L1034 | - Req: STUDYID, DOMAIN, USUBJID, SUBJID, COUNTRY, SEX<br>- Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC, DTHFL, SITEID(Req), RACE, | - Req (7): STUDYID, DOMAIN, USUBJID, SUBJID, SITEID, COUNTRY, SEX<br>- Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC, DTHFL, RACE, | domains/DM/spec.md (SITEID Core=Req) |
| 163 | 4.2 | 计数 | L2291 | ### §18.1 Events Class 六域分工总览 | ### §18.1 Events Class 主要域分工 (7 个 Events 域中的 6 个; BE 见 §1.25) | domains/*/spec.md (Events 7 域: AE, BE, CE, DS, DV, HO, MH) |
| 164 | 4.2 | 域名 | L833 | ### §1.19 Questionnaires (QS) 和 Findings About (FA) 区分 | ### §1.19 Questionnaires (QS) 和 Findings About Events or Interventions (FA) 区分 | domains/FA/spec.md:1 |
| 165 | 4.2 | 域名 | L908 | ### §1.22 Findings About (FA) 跨 Events/Interventions | ### §1.22 Findings About Events or Interventions (FA) 跨 Events/Interventions | domains/FA/spec.md:1 |
| 166 | 4.2 | 域名 | L1324 | - 大量非标数据 → 考虑 Findings About (FA) 而非 SUPP-- | - 大量非标数据 → 考虑 Findings About Events or Interventions (FA) 而非 SUPP-- | domains/FA/spec.md:1 |
| 167 | 4.2 | 域名 | L2417 | 3. **大量非标字段** → 考虑 FA (Findings About) 或 custom domain | 3. **大量非标字段** → 考虑 FA (Findings About Events or Interventions) 或 custom domain | domains/FA/spec.md:1 |
| 168 | 4.2 | Core | L2654 | OELAT="LEFT"/"RIGHT"/"BILATERAL" 必填. OETESTCD 支持 "VACUITY" (视力) / "IOP" (眼压) / "FUNDUS" 等. | 用 OELOC (如 "EYE" / "LENS") 和 OELAT ("LEFT" / "RIGHT") 标明部位, 两者都是 Exp. OETESTCD 示例 (KB): "INTP" (Interpretation) / "CUPDISC" (Cup-to-Disc Ratio) / "LENSSTAT" (Lens Status). | domains/OE/spec.md OELOC / OELAT Core=Exp; OE/examples.md (INTP / CUPDISC / LENSSTAT) |
| 169 | 4.2 | 计数 | L1460 | \| Q3 \| LB HbA1c 超标, LBNRIND 三档 \| | \| Q3 \| LB HbA1c 超标, LBNRIND 取值 \| | terminology/core/general_part4.md (C78736 共 4 个 term) |
| 170 | 4.2 | 指针 | L1844 | - C66738 / C67152 / C66788 见 04 §3.1 (具体 Term 查 NCI EVS) | - C66738 (Trial Summary Parameter Test Code) / C67152 (Trial Summary Parameter Test Name) / C66788 (Dictionary Name); 本 skill 不收录 Term 值, 查 NCI EVS | terminology/core/trial_design.md 等 codelist 标题 |
| 171 | 4.2 | 指针 | L2767 | \| §9.4 问 DTHDTC \| | \| §18.4 \| | 本文件 §18.4 (DS.DSDECOD="DEATH" → DM.DTHDTC) |
| 172 | 4.2 | 命名 | L454 | - 开头通常不用父域前缀 (AE), 避免冲撞标准变量 (AE** 是 AE 域 reserved)<br>- 但实际约定有用 "AE" 前缀的 (如 "AESOSP"), 只要 ≤ 8 字符就合规 | - 常用父域前缀 (如 "AESOSP"、"AETRTEM"), 但不能与该域的标准变量重名<br>- 不能以数字开头, 只含字母、数字、下划线 | chapters/ch08 §8.4.1 (QNAM 规则), §8.4.3 示例 (AESOSP / AETRTEM) |
| 173 | 4.2 | 命名 | L2395 | - 可选前缀父域 2-char (如 "AESOSP" 用 "AE" 前缀), 但占用 2 字符. 大多 sponsor 不加前缀 (节约字符预算) | - 常用父域前缀 (如 "AESOSP"; 多值时如 AELOC1), 前缀占用 8 字符中的 2 个 | chapters/ch08 §8.4.3; ch04 §4.2.8.3 (AELOC1) |
| 174 | 4.3 | RELREC | L1756 | 不同关系用不同 RELID. RELID 在 study 内 unique. | 不同关系用不同 RELID. RELID 在同一 USUBJID 内唯一. | domains/RELREC/spec.md:68 (Unique value within USUBJID) |
| 175 | 4.3 | 变量 | L2640 | - **MS (Microbiology Susceptibility)**: MSTESTCD 填抗生素名, MSORRES | - **MS (Microbiology Susceptibility)**: MSTESTCD 为药敏检测 (如 "MICROSUS" / "MIC"), 抗生素名放 MSAGENT (Exp), MSORRES | domains/MS/spec.md §MSAGENT Core=Exp; MS/examples.md (MICROSUS + MSAGENT) |
| 176 | 4.3 | SUPP | L2404 | **场景 2**: CM 域的 CMINDC 只填了一个指征, 受试者实际有两个 (如降压药用于 HTN + prophylaxis).<br>- SUPPCM: QNAM="CMINDC2", QLABEL="Secondary Indication", QVAL="Prophylaxis"<br>- 或直接在 CMINDC 里用多值分隔 (取决于 sponsor convention; 推荐 SUPPCM) | **场景 2**: 受试者的一种用药有两个指征 (如降压药用于 HTN + prophylaxis).<br>- CMINDC 填 "MULTIPLE"; 两个指征分别放 SUPPCM: QNAM="CMINDC1" QVAL="HYPERTENSION", QNAM="CMINDC2" QVAL="PROPHYLAXIS"<br>- 不能在 CMINDC 里用分隔符写多个值 (每个 qualifier 每条记录只能有 1 个值) | chapters/ch04 §4.2.8.3 (ch04:566-568) |
| 177 | 4.3 | RELREC | L881 | - DV 可能关联到某 Visit → RELREC 记 (DV 和 VISIT 表记录关系). | - DV 发生在某次访视 → 在 DV 中填 VISITNUM / VISIT 等 timing 变量, 不用 RELREC (见 §4.1 避免 RELREC 的情况). | chapters/ch04 §4.4.5; 本文件 §4.1 |
| 178 | 4.3 | Baseline | L774 | - LBBLFL = "Y" 标记在**分析定义**的 baseline record<br>- 通常是**研究药首次给药前的最后一次测量** | - LBBLFL = "Y" 标记 **sponsor 定义**的 baseline record (Perm)<br>- 首次给药 (RFXSTDTC) 前最后一个非缺失值用 **LBLOBXFL** 标记 (Exp); 分析用基线是 ADaM 的 ABLFL, 按 SAP 定义 | chapters/ch04 §4.5.9 (ch04:1564-1576); LB/spec.md LBLOBXFL=Exp, LBBLFL=Perm |
| 179 | 4.3 | 域名 / 用法 | L2586 | - **FA (Findings About) for PD**: 药效学结果 (biomarker 变化), Findings About 承载 | - **PD (药效学) biomarker**: 按检测性质放到相应 Findings 域 (如 LB); FA (Findings About Events or Interventions) 只用于关于某个事件或干预的发现 | domains/FA/assumptions.md §6.4.1; FA/spec.md:1 |
| 180 | 4.3 | PC/PP | L2588 | **数据流**: EDC 采血 → LB 分析物浓度 (PC 域) → ADaM 派生 AUC/Cmax (PP 域部分可直接存 SDTM). | **数据流**: 采血 → PC (分析物浓度) → PP (由 PC 浓度计算出的 PK 参数, 也是 SDTM 域) → ADaM. | domains/PC/spec.md:1, PP/spec.md:1, PP/assumptions.md |
| 181 | 4.3 | RELREC | L1294 | 3. **数据集级关系**: 整个 FA 数据集和某 QS 关联 | 3. **数据集级关系**: 两个数据集之间的关系 (如 TU ↔ TR, 用 --LNKID 合并) | chapters/ch08 §8.3.1 (TU/TR) |
| 182 | 4.3 | RELREC | L497 | - 数据集级关联 (整个 FA 数据集和某 QS 关联) | - 数据集级关联 (如 TU ↔ TR, 用 --LNKID 合并) | chapters/ch08 §8.3.1 |
| 183 | 4.3 | 域 | L1905 | 不记录受试者个体发生的 milestone (后者走 Events 类或 MIDS 变量). | 不记录受试者个体发生的 milestone (后者记在 SM (Subject Disease Milestones), 其他域用 MIDS / RELMIDS / MIDSDTC 关联). | domains/SM/spec.md:1; chapters/ch04 §4.4.11 |
| 184 | 4.3 | 域 | L2789 | \| Milestone 事件 \| TM (定义) + MIDS 变量 (关联) \| | \| Milestone 事件 \| TM (定义) + SM (受试者发生) + MIDS 变量 (关联) \| | domains/SM/spec.md; TM/spec.md |
| 185 | 4.4 | CT | L1226 | - `C66789` — "Completion Status" codelist; 应用: LBSTAT, CMSTAT, MHSTAT, PCSTAT, VSSTAT (NOT DONE 类标记). | - `C66789` — "Not Done" codelist; 应用: LBSTAT, CMSTAT, MHSTAT, PCSTAT, VSSTAT (NOT DONE 标记). | terminology: Not Done (C66789) |
| 186 | 4.4 | CT | L1238 | - `C66726` — "Unit of Drug Dispensed or Returned" codelist; 应用: CMDOSFRM. | - `C66726` — "Pharmaceutical Dosage Form" codelist; 应用: CMDOSFRM. | terminology: Pharmaceutical Dosage Form (C66726) |
| 187 | 4.4 | CT | L1223 | - `C66768` — "Outcome of Adverse Event" codelist | - `C66768` — "Outcome of Event" codelist | terminology: Outcome of Event (C66768) |
| 188 | 4.4 | CT | L1224 | - `C111110` — "Action Taken with Device" codelist | - `C111110` — "Device Events Action Taken with Device" codelist | terminology (C111110) |
| 189 | 4.4 | CT | L1233 | - `C85492` — "Method of Test" codelist | - `C85492` — "Method" codelist | terminology: Method (C85492) |
| 190 | 4.4 | CT | L1234 | - `C78734` — "Specimen Material Type" codelist | - `C78734` — "Specimen Type" codelist | terminology: Specimen Type (C78734) |
| 191 | 4.4 | CT | L1239 | - `C66729` — "Route of Administration" codelist | - `C66729` — "Route of Administration Response" codelist | terminology (C66729) |
| 192 | 4.4 | CT | L1241 | - `C181175` — "Lab Test Condition" codelist | - `C181175` — "Test Condition Response" codelist | terminology (C181175) |
| 193 | 4.4 | CT | L1243 | - `C177908` — "Collected Summary Result Type" codelist | - `C177908` — "Collected Summarized Value Type Response" codelist | terminology (C177908) |
| 194 | 4.4 | CT | L1244 | - `C177910` — "Result Scale" codelist | - `C177910` — "Result Scale Response" codelist | terminology (C177910) |
| 195 | 4.4 | CT | L1245 | - `C179588` — "Result Type" codelist | - `C179588` — "Result Type Response" codelist | terminology (C179588) |
| 196 | 4.4 | CT | L1832 | - `TRT` — Trial type (如 OBSERVATIONAL / INTERVENTIONAL) | - `TRT` — Investigational Therapy or Treatment (研究药); 研究类型是 `STYPE` (Study Type), 试验类型是 `TTYPE` (Trial Type) | terminology/core/trial_design.md:151 (TRT), STYPE, TTYPE |
| 197 | 4.4 | CT | L2615 | RPTESTCD="PREG", RPORRES="POSITIVE" | RPTESTCD="PREGST" (Pregnant During the Study), RPORRES="Y" | domains/RP/examples.md (PREGST, 结果 Y/N) |

## 第四轮 (S10 attempt 4): 第三轮复核 PARTLY #150 / 遗漏 L295 / 不计分 2 项

行号为第三轮修订后 (attempt 3 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r3.md`.

| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|---|
| 198 | #150 | 域用法 | L2670 | 独立 Findings 域 (Urinary System Findings, 非 LB), 承载尿检 (urinalysis) 项 + 其他泌尿系统 findings. | 独立 Findings 域 (Urinary System Findings, 非 LB), 承载泌尿系统的 findings. | domains/UR/assumptions.md:5; LB/assumptions.md:56 |
| 199 | L295 | 指针 / 规则 | L295 | 当受试者换组 / 未治 / UNPLANNED TREATMENT 时 ACTARMCD ≠ ARMCD, 正合 assumption §4.a.iii (ARMNRS 不必填, 因 ARMCD≠ACTARMCD 已自解释). | 受试者换组时 ACTARMCD ≠ ARMCD, ARMNRS 不填 (§4.a.iii: 两者不同已足以说明); 分配后未治疗时 ACTARMCD / ACTARM 为空, ARMNRS 必填 (§4.a.ii, KB 示例 "ASSIGNED, NOT TREATED"); 接受了计划外治疗时 ARMNRS="UNPLANNED TREATMENT" 并填 ACTARMUD (§4.a.iv). | domains/DM/assumptions.md:22-24 (4.a.ii-iv); DM/examples.md:28,38 |
| 200 | 不计分 | Core | L1035 | - Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC, DTHFL, RACE, | - Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, RFXENDTC, DTHDTC, DTHFL, RACE, | domains/DM/spec.md RFXENDTC Core=Exp |
| 201 | 不计分 | Core | L1047 | - Exp: PCORRES, PCORRESU, PCSTRESC, PCSTRESN, PCSTRESU, PCLLOQ, PCNAM, PCSPEC | - Exp: PCORRES, PCORRESU, PCSTRESC, PCSTRESN, PCSTRESU, PCLLOQ, PCNAM, PCSPEC, VISITNUM, PCDTC | domains/PC/spec.md VISITNUM / PCDTC Core=Exp |

## 第五轮 (S10 attempt 5): 第四轮复核 DM §4.a 遗漏 L269

行号为第四轮修订后 (attempt 4 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r4.md`.

| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|---|
| 202 | L269 | 规则 | L269 | ARMCD="A", ACTARMCD="B" (或者 ACTARMCD 填特殊值, ACTARMUD 填自由文本) \| | ARMCD="A", ACTARMCD="B" (ACTARMCD 必须是 TA 中的 ARMCD; 实际治疗不对应任何 Arm 时 ACTARMCD / ACTARM 留空, ARMNRS="UNPLANNED TREATMENT", ACTARMUD 填说明) \| | domains/DM/spec.md §ACTARMCD (must be a value of ARMCD in the Trial Arms dataset); DM/assumptions.md:22,24 (4.a.ii, 4.a.iv); SE/examples.md:82 |

## 第六轮 (S10 收尾): 第五轮复核全文通读的 5 处口径外矛盾

行号为第五轮修订后 (attempt 5 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r5.md`.

| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|---|
| 203 | r5-L353 | 变量用法 | L353 | MHTERM 必须是诊断术语 (MedDRA PT), CMTRT 必须是药物名. | MHTERM 填病史原文 (如 "高血压"), 用字典编码后的 PT 放 MHDECOD; CMTRT 填药物名. | domains/MH/assumptions.md:18 (2.a MHTERM verbatim), :20 (2.c MHDECOD) |
| 204 | r5-L751 | CT | L751 | 如 C66742 No Yes Response 只许 "Y"/"N". | 如 C66742 No Yes Response (Extensible: No; 共 N / NA / U / Y 4 个值, 个别变量再收窄, 如 AESER 只用 "Y" / "N"). | terminology/core/general_part4.md:5-7 (C66742 Extensible: No, 4 terms); AE/spec.md §AESER (Valid values are Y and N) |
| 205 | r5-L752 | CT | L752 | 如 C66767 Action Taken with Study Treatment 多数是 extensible. | 如 C71620 Unit、C66726 Pharmaceutical Dosage Form (均为 Extensible: Yes); 注意 C66767 Action Taken with Study Treatment 是 Extensible: No. | terminology/core/general_part5.md:5-7 (C71620 Yes); interventions.md:122-124 (C66726 Yes); ae.md:5-7 (C66767 No) |
| 206 | r5-L1151 | Core / 用法 | L1151 | - AEDECOD 必须是 MedDRA PT (Preferred Term).<br>- AELLT (Lowest Level Term) 可选, 但记录原始最低层级. | - AEDECOD (Req) 是字典 PT, 字典通常用 MedDRA; 字典名和版本写在 Define-XML.<br>- AELLT (Lowest Level Term) 为 Exp (MedDRA 编码时应提供). | domains/AE/assumptions.md:30 (2.c such as MedDRA); AE/spec.md §AELLT Core=Exp |
| 207 | r5-L2343 | Core / 用法 | L2343 | - DS.DSDECOD="DEATH" → DM.DTHDTC 必填 + DM.DTHFL="Y" | - DS.DSDECOD="DEATH" → DM.DTHFL="Y" (死亡日期未知也要填); 已知日期时填 DM.DTHDTC | domains/DM/spec.md §DTHFL (Should be populated even when the death date is unknown) |

## 第七轮 (S10 收尾 2): 推断措辞改回 KB 口径

行号为第六轮修订后 的行号. `复核#` 对应 `evidence/step_10_audit{,_r2,_r3,_r5}.md`.

| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |
|---|---|---|---|---|---|---|
| 208 | 推断#61 | 说过头 | L996 | - ❌ 在同一 RELID 下用 PCSEQ 和 PCGRPID 重复引用同一批 PC 记录 (注意: PCSEQ 是 Req, 必须有值; KB 也允许 GRPID 与 SEQ 混用的 hybrid 做法, 只是不要重复引用) | - 注意: 不必在 GRPID 和 SEQ 之间择一, KB 允许二者混用的 hybrid 做法; PCSEQ 是 Req, 每条 PC 记录都有值 | domains/PC/assumptions.md:109 (hybrid); PC/spec.md §PCSEQ Core=Req |
| 209 | 推断#102 | 说过头 | L1394 | - RELREC 中只有拆分 FA 的数据集级关系才可在 RDOMAIN 填 4 字符 dataset name (如 "FACM"); 其他情况填 domain code | - RELREC 中, 拆分 FA 的数据集级关系可在 RDOMAIN 填 4 字符 dataset name (如 "FACM", ch04 §4.1.7 第 8 条); SUPP-- 中 RDOMAIN 仍填 2 字符 domain code (第 7 条) | chapters/ch04:79-80 (§4.1.7 第 7、8 条) |
| 210 | 推断#145 | 说过头 | L2410 | - 研究层级的信息不放 SUPP--, 放 TS 等试验设计域 | - SUPP-- 的 USUBJID 为 Req, 所以没有不对应受试者的 "数据集级" SUPP-- 记录 | domains/SUPPQUAL/spec.md:31 USUBJID Core=Req |
| 211 | 推断#172 | 说过头 | L454 | - 常用父域前缀 (如 "AESOSP"、"AETRTEM"), 但不能与该域的标准变量重名 | - 常用父域前缀 (如 "AESOSP"、"AETRTEM") | chapters/ch08 §8.4.3 示例 |
| 212 | 推断#177 | 补出处 | L881 | - DV 发生在某次访视 → 在 DV 中填 VISITNUM / VISIT 等 timing 变量, 不用 RELREC (见 §4.1 避免 RELREC 的情况). | - DV 发生在某次访视 → 在 DV 中加 VISITNUM / VISIT 等 timing 变量 (DV assumptions 第 3 条: timing 变量可加入 DV), 不用 RELREC (见 §4.1 避免 RELREC 的情况). | domains/DV/assumptions.md:17 (#3) |
| 213 | 推断#179 | 说过头 | L2585 | - **PD (药效学) biomarker**: 按检测性质放到相应 Findings 域 (如 LB); FA (Findings About Events or Interventions) 只用于关于某个事件或干预的发现 | - **FA (Findings About Events or Interventions)**: 只用于关于某个事件或干预、且无法放进该事件或干预记录的发现 (FA §6.4.1), 不是 PD 结果的通用容器 | domains/FA/assumptions.md:7-9 §6.4.1 |
| 214 | r5判断项 | 说过头 | L278 | (受试者实际经过的 arm, 换组/脱落后与 ARM 不一致) | (受试者实际接受治疗对应的 arm; 换组时与 ARM 不一致, 分配后未治疗时为空) | domains/DM/assumptions.md:22-23 (4.a.ii-iii) |
| 215 | r5判断项 | 说过头 | L292 | - (4) 忘记 SE 域专门记录实际经过 Element — SE 是换组/脱落等实际情况的权威源. | - (4) 忘记 SE 域 — SE 按受试者实际经过的 Element 逐条记录 (One record per actual Element per subject). | domains/SE/spec.md:3 |
| 216 | r5判断项 | 说过头 | L1082 | - ACTARM/ACTARMCD = **actual**. 中途换组/脱落反映在这里. | - ACTARM/ACTARMCD = **actual**. 换组、分配后未治疗等实际情况反映在这里. | domains/DM/assumptions.md:22-23 |
| 217 | r5推断 | 说过头 | L2177 | - (3) AGDOSU 空着: PET tracer 必填 mCi 或 MBq (不是 mg). | - (3) AGDOSU 空着: AGDOSU 为 Perm, KB 不强制; 业务上有剂量就应给单位 (PET tracer 常用 mCi / MBq, 不是 mg). | domains/AG/spec.md §AGDOSU Core=Perm |

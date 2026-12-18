#!/usr/bin/env python3
"""Gemini 04 全文专项修订 (2026-12-18, bot 受托代裁第 1 条). 每处先断言原文恰好出现 1 次再替换; §8 按 KB 重新生成.
同时写修订清单 evidence/step_10_g04_edits.md (原文 → 新文 + KB 出处).
用法: python3 fix_gemini04.py <04.md> <knowledge_base> <edits.md>
"""
import re, sys
from pathlib import Path

F, KB, LOG = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
s = F.read_text()

# (类别, 原文, 新文, KB 出处)
E = [
# ---- Core ----
("Core", "| AEBODSYS | Body System | Perm |", "| AEBODSYS | Body System | Exp |", "domains/AE/spec.md §AEBODSYS Core=Exp"),
("Core", "- **RFXSTDTC**: Reference Start Date for Study Treatment (详细首给药). Core=Perm.",
 "- **RFXSTDTC**: Reference Start Date for Study Treatment (详细首给药). Core=Exp.", "domains/DM/spec.md §RFXSTDTC Core=Exp"),
("Core", "- **RFXENDTC**: Reference End Date for Study Treatment. Core=Perm.",
 "- **RFXENDTC**: Reference End Date for Study Treatment. Core=Exp.", "domains/DM/spec.md §RFXENDTC Core=Exp"),
("Core", "- **RFICDTC**: Informed Consent Date. Core=Perm.", "- **RFICDTC**: Informed Consent Date. Core=Exp.", "domains/DM/spec.md §RFICDTC Core=Exp"),
("Core", "- **RFPENDTC**: End of Participation Date. Core=Perm.", "- **RFPENDTC**: End of Participation Date. Core=Exp.", "domains/DM/spec.md §RFPENDTC Core=Exp"),
("Core", "| EGORRESU | Exp |", "| EGORRESU | Perm |", "domains/EG/spec.md §EGORRESU Core=Perm"),
("Core", "| EGSTRESN | Exp |", "| EGSTRESN | Perm |", "domains/EG/spec.md §EGSTRESN Core=Perm"),
("Core", "| EGSTRESU | Exp |", "| EGSTRESU | Perm |", "domains/EG/spec.md §EGSTRESU Core=Perm"),
("Core", "| EXDOSFRQ | Exp |", "| EXDOSFRQ | Perm |", "domains/EX/spec.md §EXDOSFRQ Core=Perm"),
("Core", "| EXROUTE | Exp |", "| EXROUTE | Perm |", "domains/EX/spec.md §EXROUTE Core=Perm"),
("Core", "| USUBJID | Exp | (若 dataset 级关系可空) |", "| USUBJID | **Req** | |", "domains/CO/spec.md §USUBJID Core=Req"),
("Core", "| COREF | Exp |", "| COREF | Perm |", "domains/CO/spec.md §COREF Core=Perm"),
("Core", "| COVAL | Exp |", "| COVAL | **Req** |", "domains/CO/spec.md §COVAL Core=Req"),
("Core", "| RDOMAIN | Exp | 父域代码 (如 \"AE\") |", "| RDOMAIN | Perm | 父域代码 (如 \"AE\") |", "domains/CO/spec.md §RDOMAIN Core=Perm"),
("Core", "| IDVAR | Exp | 父域 join 字段 (如 \"AESEQ\") |", "| IDVAR | Perm | 父域 join 字段 (如 \"AESEQ\") |", "domains/CO/spec.md §IDVAR Core=Perm"),
("Core", "| IDVARVAL | Exp | 父域对应值 |", "| IDVARVAL | Perm | 父域对应值 |", "domains/CO/spec.md §IDVARVAL Core=Perm"),
("Core", "| QSCAT | Exp |", "| QSCAT | **Req** |", "domains/QS/spec.md §QSCAT Core=Req"),
("Core", "| QSSTRESN | Exp |", "| QSSTRESN | Perm |", "domains/QS/spec.md §QSSTRESN Core=Perm"),
("Core", "| DVDECOD | Exp |", "| DVDECOD | Perm |", "domains/DV/spec.md §DVDECOD Core=Perm"),
("Core", "| DVCAT | Exp |", "| DVCAT | Perm |", "domains/DV/spec.md §DVCAT Core=Perm"),
("Core", "| DVSTDTC | Exp |", "| DVSTDTC | Perm |", "domains/DV/spec.md §DVSTDTC Core=Perm"),
("Core", "- USUBJID (可空, dataset 级时)\n- IDVAR (可空) — 父域中 join 字段名, 通常 --SEQ\n- IDVARVAL (可空) — 父域对应值 (**Char**)\n- RELTYPE (Req) — ONE / MANY\n",
 "- USUBJID (Exp; 数据集级关系时为空)\n- IDVAR (Req) — 父域中用来识别相关记录的变量名, 如 --SEQ / --GRPID\n- IDVARVAL (Exp; 数据集级关系时为空) — 父域对应值 (**Char**)\n- RELTYPE (Exp) — ONE / MANY, 只在数据集级关系 (§8.3) 中填写\n",
 "domains/RELREC/spec.md §USUBJID=Exp, §IDVAR=Req, §IDVARVAL=Exp, §RELTYPE=Exp (Notes: Used only when identifying a relationship between datasets)"),
("Core", "- Exp (~10): AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD, AEBDSYCD, AESOC, AESOCD, AESER, AEREL, AEACN",
 "- Exp (16): AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD, AEBODSYS, AEBDSYCD, AESOC, AESOCCD, AESER, AEACN, AEREL, AESTDTC, AEENDTC",
 "domains/AE/spec.md: Core=Exp 共 16 个 (含 AEBODSYS、AESOCCD、AESTDTC、AEENDTC); AESOCD 不存在, 应为 AESOCCD"),
("Core", "- Perm (其余): AESEV, AEBODSYS, AESCAT, AECAT, AESHOSP, AESLIFE, AESDTH, AESDISAB, AESCONG, AESMIE, AESCAN, AESOD, AESINTV, AEUNANT, AEACNOTH, AEACNDEV, AEOUT, AECONTRT, AETOXGR, AEPATT, AERELNST, AELAT, AELOC, 所有 timing",
 "- Perm (其余): AESEV, AESCAT, AECAT, AESHOSP, AESLIFE, AESDTH, AESDISAB, AESCONG, AESMIE, AESCAN, AESOD, AESINTV, AEUNANT, AEACNOTH, AEACNDEV, AEOUT, AECONTRT, AETOXGR, AEPATT, AERELNST, AELOC, 以及 AESTDTC / AEENDTC 以外的 timing 变量",
 "domains/AE/spec.md: AEBODSYS=Exp; AELAT 不存在; AESTDTC/AEENDTC=Exp"),
("Core", "RFICDTC, RFPENDTC, RFXSTDTC(Perm), DTHDTC", "RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC", "domains/DM/spec.md §RFXSTDTC Core=Exp"),
("Core", "- Perm: VSPOS, VSLOC, VSLAT, VSMETHOD", "- Perm: VSPOS, VSLOC, VSLAT", "domains/VS/spec.md 无 VSMETHOD"),
("Core", "DM.RFXSTDTC (Perm, 若 RFSTDTC 不等于 first dose)", "DM.RFXSTDTC (Exp, 若 RFSTDTC 不等于 first dose)", "domains/DM/spec.md §RFXSTDTC Core=Exp"),
("Core", "- **ACTARMCD / ACTARM 都在 SDTM DM 域 Permissible slot** (对照",
 "- **ACTARMCD / ACTARM 都是 SDTM DM 域的 Expected 变量** (对照", "domains/DM/spec.md §ACTARMCD/§ACTARM Core=Exp"),
("Core", "**全部 Permissible 集合里, 但 Core=Exp** (非 Req), 实际几乎必填.",
 "**全部 Core=Exp (Expected, 非 Req)**: 变量必须出现在数据集中, 个别值可以为空.",
 "domains/DM/spec.md; chapters/ch04_general_assumptions.md §4.1.5 (Expected variables)"),
("Core", "1. 明确 ACTARM/ACTARMCD 是 DM 域变量 (Permissible slot, 对照 DM/spec.md L230-246)",
 "1. 明确 ACTARM/ACTARMCD 是 DM 域变量 (Core=Exp, 对照 DM/spec.md L230-246)", "domains/DM/spec.md L230-246"),
("Core", "ACTARM/ACTARMCD 本身就在 SDTM DM 域 Permissible 变量 slot (DM/spec.md L230-246)",
 "ACTARM/ACTARMCD 本身就是 SDTM DM 域的 Expected 变量 (DM/spec.md L230-246)", "domains/DM/spec.md L230-246"),
("Core", "ACTARM / ACTARMCD **在 SDTM DM 域 Permissible 变量集合** (Order 26, 27, Core=Exp)",
 "ACTARM / ACTARMCD **是 SDTM DM 域的 Expected 变量** (Order 26, 27, Core=Exp)", "domains/DM/spec.md §ACTARMCD Order 26 / §ACTARM Order 27"),
("Core", "DM.ACTARMCD / DM.ACTARM (DM 域 Permissible slot, Core=Exp)", "DM.ACTARMCD / DM.ACTARM (DM 域 Expected 变量, Core=Exp)", "domains/DM/spec.md"),
# ---- 变量是否存在 ----
("变量", "- **选项 B**: FA 域 1 record, FAOBJ=\"AE\" + FAREF 指向 AE 记录",
 "- **选项 B**: FA 域 1 record, FAOBJ 填事件名 (如 \"RASH\"), 需要时用 RELREC 关联 AE 父记录",
 "domains/FA/spec.md (无 FAREF); domains/FA/assumptions.md §6.4 (--OBJ 为事件/干预名)"),
("变量", "- `NEWLRESP` — New Lesion Response (是否有新病灶)", "- `NEWLIND` — New Lesion Indicator (是否有新病灶)",
 "terminology/core/oncology_part1.md C96782: NEWLIND (C142362); KB 无 NEWLRESP"),
("变量", "- `PROGR` — Progression indicator\n", "- `NEWLPROG` — New Lesion Progression (新病灶是否提示进展)\n",
 "terminology/core/oncology_part1.md C96782: NEWLPROG (C103420); KB 无 PROGR"),
("变量", "- 用 LBLNKID 或 SUPPLB.RELREC 关联两条", "- 用 LBLNKID (--LNKID) 或 RELREC 关联两条",
 "chapters/ch04_general_assumptions.md §4.2.6 (--LNKID); chapters/ch08_relationships.md §8.2 (RELREC); \"SUPPLB.RELREC\" 不是 SDTM 结构"),
("变量", "AE.AEACN=\"DRUG WITHDRAWN\" + CM.CMREAS=\"AE-related\" (若 CM 因 AE 停药)",
 "CM.CMRSDISC 填停药原因 (若 CM 因 AE 停用; AE.AEACN 只描述对研究治疗采取的措施)",
 "domains/CM/spec.md §CMRSDISC (Reason the Intervention Was Discontinued, Perm; 无 CMREAS); domains/AE/spec.md §AEACN Notes"),
("变量", "通过 **`--MIDS`** 变量 (引 SM 的 MIDS 实例名) + **`--RELMIDS`** (相对时序) 关联到该 milestone",
 "通过 **`MIDS`** 变量 (引 SM 的 MIDS 实例名, 不带域前缀) + **`RELMIDS`** (相对时序) / **`MIDSDTC`** 关联到该 milestone",
 "model/02_observation_classes.md §3.1.5 Timing: MIDS / RELMIDS / MIDSDTC (无 -- 前缀); chapters/ch04 §4.4.11"),
("变量", "general observation 的 `--MIDS` 值找不到 target", "general observation 的 `MIDS` 值找不到 target", "model/02_observation_classes.md (MIDS 无前缀)"),
("变量", "- `--MIDS` (直接关联 Milestone, 域前缀)\n- `--MIDSTYPE` (冗余, 确认 milestone 类型)\n- `--RELMIDS` (事件相对 milestone 的时序, 如 \"AT MILESTONE\" / \"BEFORE\")",
 "- `MIDS` (Disease Milestone Instance Name, 直接关联 milestone 实例; 不带域前缀)\n- `RELMIDS` (Temporal Relation to Milestone Instance, 观察相对 milestone 的时序)\n- `MIDSDTC` (Disease Milestone Instance Date/Time)\n- (`MIDSTYPE` 只在 TM / SM 中, 不在一般观察类域中)",
 "model/02_observation_classes.md L387-389; domains/SM/spec.md, domains/TM/spec.md (MIDSTYPE)"),
("变量", "然后在相关 observation class 域用 MIDS / MIDSTYPE 变量回指. MIDS 优于 RELREC (更标准化, ch04 §4.4.10).",
 "然后在 SM 记录每个受试者的 milestone 实例, 相关 observation class 域用 MIDS / RELMIDS / MIDSDTC 回指. MIDS 优于 RELREC (更标准化, ch04 §4.4.11).",
 "chapters/ch04_general_assumptions.md §4.4.11 (Linking and Disease Milestones); model/02 Timing"),
# ---- 域名全称 / Class ----
("域名", "#### CM (Concomitant Medication) 一条", "#### CM (Concomitant/Prior Medications) 一条", "domains/CM/spec.md 标题"),
("域名", "- \"Protocol Deviation\" → Special Purpose (DV), 非标准三类.", "- \"Protocol Deviation\" → Events (DV), 不是 Special-Purpose.", "domains/DV/spec.md Class: Events"),
("域名", "- **FA** (Findings About Events/Interventions) =", "- **FA** (Findings About Events or Interventions) =", "domains/FA/spec.md 标题"),
("域名", "### §1.24 Non-Compartmental PK (PP) 域", "### §1.24 Pharmacokinetics Parameters (PP) 域", "domains/PP/spec.md 标题"),
("域名", "**SDTM 域**: PP (PK Parameters). Class: Findings.", "**SDTM 域**: PP (Pharmacokinetics Parameters). Class: Findings.", "domains/PP/spec.md 标题"),
("域名", "### §14.2 TU (Tumor Identification) 核心变量", "### §14.2 TU (Tumor/Lesion Identification) 核心变量", "domains/TU/spec.md 标题"),
("域名", "- **PC (PK Concentrations)**:", "- **PC (Pharmacokinetics Concentrations)**:", "domains/PC/spec.md 标题"),
("域名", "- **PP (PK Parameters)**:", "- **PP (Pharmacokinetics Parameters)**:", "domains/PP/spec.md 标题"),
("域名", "- **GF (Genomic Findings)**:", "- **GF (Genomics Findings)**:", "domains/GF/spec.md 标题"),
("域名", """### §1.25 BE (Bulk Events / Genetics) 和 Microbiology (MB/MS)

**域简介**:
- **BE** (Bulk Events): 已废弃, 被 MB/MS 替代
- **MB** (Microbiology Specimen): 微生物采样
- **MS** (Microbiology Susceptibility): 抗生素敏感性

**核心变量** (MB):
- MBTESTCD / MBTEST (如 "ORG" organism)
- MBORRES: 病原体名 (e.g., "E. coli")
- MBPOS: 阳性/阴性

**MS 关联到 MB**: RELREC + MS.MSORG 指向 MB 的 organism.

**源路径**: `knowledge_base/domains/MB/spec.md`, `knowledge_base/domains/MS/spec.md`""",
"""### §1.25 BE (Biospecimen Events) 和 Microbiology (MB/MS)

**域简介**:
- **BE** (Biospecimen Events): Events 类, 记录影响或可能影响标本的操作 (如采集、冻融、分装、运输); 与 BS、RELSPEC 一起由 SDTMIG-PGx 临时版迁入 v3.4. 不是 MB/MS 的前身, 也没有被替代
- **MB** (Microbiology Specimen): Findings 类, 微生物标本检测 (检出 / 鉴定)
- **MS** (Microbiology Susceptibility): Findings 类, 对 MB 中检出的每个微生物做的药敏等检测

**核心变量** (MB):
- MBTESTCD / MBTEST (检测项)
- MBORRES / MBSTRESC: 结果 (如检出的微生物名, e.g., "E. coli")

**MS 关联到 MB**: MS 用 NHOID 标识被测微生物; 与 MB 鉴定记录的关联可用 --LNKID / --LNKGRP 加 RELREC (KB MB Example 1: MBLNKID ↔ MSLNKGRP); 培养起止日期记在 BE (BESTDTC / BEENDTC), 经 MSREFID ↔ BEREFID 关联.

**源路径**: `knowledge_base/domains/BE/assumptions.md`, `knowledge_base/domains/MB/spec.md`, `knowledge_base/domains/MS/spec.md`, `knowledge_base/domains/MS/assumptions.md` (3, 4), `knowledge_base/domains/MB/examples.md` (Example 1)""",
 "domains/BE/spec.md 标题 Biospecimen Events, Class Events; BE/assumptions.md; MB/MS spec 无 MBPOS / MSORG; MS/assumptions.md 3-4 (NHOID, MSREFID↔BEREFID); MB/examples.md Example 1 relrec"),
("变量", "### §20.4 常见 --REQ/--EXP/--PERM Core 速查", "### §20.4 常见 Req / Exp / Perm (Core) 速查",
 "--REQ / --EXP / --PERM 不是变量; Core 取值为 Req / Exp / Perm (chapters/ch04 §4.1.5)"),
# ---- 计数 ----
("计数", "## §1. 临床业务场景 → SDTM 映射 (15 条目, 覆盖 smoke v2 10 题)", "## §1. 临床业务场景 → SDTM 映射 (32 个条目 §1.1–§1.26, 覆盖 smoke v2 10 题)",
 "本文件 §1 下实有 32 个 ### 条目"),
# ---- §1.24b (attempt 2 遗留) ----
("表述", "**4 种 RELREC 方法** (按 --GRPID 使用情况, 选择取决于浓度↔参数关系基数):",
 "**4 种 RELREC 方法** (按 RELREC 中 PC / PP 两侧用 --GRPID 还是 --SEQ 区分; 选哪种是 RELREC 行数与实现难度的取舍):",
 "domains/PC/assumptions.md PC-PP Relating Records (\"based on which linking variables are used in RELREC\") + PC-PP Conclusions"),
("表述", "| **A** (many-to-many) | PCGRPID + PPGRPID | 所有浓度记录共同计算所有参数 (相同 reference time point + analyte 共享一组浓度) | 最少 |",
 "| **A** (many-to-many) | PCGRPID + PPGRPID | PC、PP 两侧都按组引用; 需要在两侧分配 --GRPID (KB Example 1–4 都有示例) | 最少 |",
 "domains/PC/assumptions.md PC-PP Conclusions; domains/PC/examples.md Examples 1-4"),
("表述", "- **RELID** (RELREC.RELID): study 内 unique 标识每个 PC-PP 关系组",
 "- **RELID** (RELREC.RELID): 在 USUBJID 内唯一, 标识每个 PC-PP 关系组", "domains/RELREC/spec.md §RELID Notes: Unique value within USUBJID"),
("表述", "- 首选 Method A 当所有 PP 参数共用所有 PC 浓度 (最常见 NCA 场景, 记录数最少)",
 "- 若所有受试者的所有参数都用全部浓度计算, 最简单的是数据集级 RELREC (USUBJID 为空, RELID 如 \"A\")\n- 记录级关系中 Method A 的 RELREC 行数最少, 但 PC、PP 两侧都要分配 --GRPID",
 "domains/PC/assumptions.md PC-PP Relating Datasets + PC-PP Conclusions"),
("表述", "- ❌ 只填 PPRFTDTC 不建 RELREC → 不满足 §6.3.5.9.3 文档要求",
 "- ❌ 只填 PPRFTDTC, 既不建 RELREC 也不在 analysis dataset metadata 中说明 → 不满足 §6.3.5.9.3 文档要求",
 "domains/PC/assumptions.md (\"may be done in analysis dataset metadata or ... RELREC\")"),
("表述", "- ❌ 跨 USUBJID 共用 PCGRPID/PPGRPID → 违反 --GRPID 同 subject scope",
 "- ❌ 把不同受试者的记录当成同一组 → --GRPID 只在同一 USUBJID 内分组 (不同受试者可以使用相同的取值)",
 "chapters/ch08_relationships.md §8.1 (--GRPID within USUBJID)"),
("表述", "- ❌ Method A 同时填 PCSEQ + PCGRPID → 应择一 (Method A 用 GRPID, Method D 用 SEQ)",
 "- ❌ 在同一 RELID 下用 PCSEQ 和 PCGRPID 重复引用同一批 PC 记录 (注意: PCSEQ 是 Req, 必须有值; KB 也允许 GRPID 与 SEQ 混用的 hybrid 做法, 只是不要重复引用)",
 "domains/PC/spec.md §PCSEQ Core=Req; domains/PC/examples.md Example 4 末尾 (\"At least 2 other hybrid approaches would also be acceptable\")"),
# ---- 来源指针 ----
("指针", "**QNAM 命名规则 (ch04 §8.4)**:", "**QNAM 命名规则 (ch08 §8.4)**:", "chapters/ch08_relationships.md §8.4"),
("指针", "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.4 (Relating Non-Standard Variable Values)\n",
 "**源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.4 (Relating Non-standard Variable Values to a Parent Domain)\n", "chapters/ch08_relationships.md §8.4"),
("指针", "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.1-8.3 (RELREC 类型 + 示例), §4.4.10 (MIDS vs RELREC)",
 "**源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.1-8.3 (RELREC 类型 + 示例), `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.11 (Disease Milestones; MIDS vs RELREC)",
 "chapters/ch08_relationships.md §8.1-8.3; chapters/ch04 §4.4.11 (§4.4.10 是 Representing Time Points)"),
("指针", "- (5) 混淆 RELREC 和 Disease Milestone (ch04 §4.4.10 MIDS): Milestone 有专门 MIDS 变量, **优先用 MIDS 不用 RELREC**, 如 ch04 §4.4.10 明示.",
 "- (5) 混淆 RELREC 和 Disease Milestone (ch04 §4.4.11 MIDS): Milestone 有专门 MIDS 变量, **优先用 MIDS 不用 RELREC**, 如 ch04 §4.4.11 明示.",
 "chapters/ch04_general_assumptions.md §4.4.11 Linking and Disease Milestones"),
("指针", "- Disease Milestone 关联 → **MIDS 优先**, 不 RELREC (ch04 §4.4.10).", "- Disease Milestone 关联 → **MIDS 优先**, 不 RELREC (ch04 §4.4.11).", "chapters/ch04 §4.4.11"),
("指针", "**源路径**: `knowledge_base/domains/FA/spec.md`, `knowledge_base/chapters/ch04_general_assumptions.md` §6.4",
 "**源路径**: `knowledge_base/domains/FA/spec.md`, `knowledge_base/domains/FA/assumptions.md` §6.4", "domains/FA/assumptions.md §6.4 (ch04 无 §6.4)"),
("指针", "- 用于 RELREC 的 IDVAR 替代 (ch04 §4.4.15).", "- 可作为 RELREC 的 IDVAR 使用 (ch04 §4.2.6).", "chapters/ch04 §4.2.6 Grouping Variables (--LNKID / --LNKGRP); ch04 无 §4.4.15"),
("指针", "   - ch04 §8.3 明示", "   - ch08 §8.3 明示", "chapters/ch08_relationships.md §8.3"),
("指针", "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.1-8.3\n", "**源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.1-8.3\n", "chapters/ch08_relationships.md"),
("指针", "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.4\n", "**源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.4\n", "chapters/ch08_relationships.md §8.4"),
("指针", "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §8.4 (Relating Non-Standard Variable Values), §4.5.3.2 (Long Text Truncation)",
 "**源路径**: `knowledge_base/chapters/ch08_relationships.md` §8.4 (Relating Non-standard Variable Values to a Parent Domain), `knowledge_base/chapters/ch04_general_assumptions.md` §4.5.3.2 (Text Strings Greater than 200 Characters)",
 "chapters/ch08 §8.4; chapters/ch04 §4.5.3.2"),
("指针", "**EPOCH 变量** (ch04 §4.1.4.10):", "**EPOCH 变量** (ch04 §4.1.3.1):", "chapters/ch04 §4.1.3.1 EPOCH Variable Guidance"),
("指针", "- EPOCH = ch04 §4.1.4.10 定义的", "- EPOCH = ch04 §4.1.3.1 定义的", "chapters/ch04 §4.1.3.1"),
("指针", "`knowledge_base/chapters/ch04_general_assumptions.md` §4.1.4.10 (EPOCH)", "`knowledge_base/chapters/ch04_general_assumptions.md` §4.1.3.1 (EPOCH)", "chapters/ch04 §4.1.3.1"),
]

log = ["# Gemini 04 全文专项修订清单 (2026-12-18)\n",
       "> bot 受托代裁第 1 条。生成: `python3 .work/14_platforms_kb_refresh/work/fix_gemini04.py <04> knowledge_base <本文件>`。",
       "> 行号为修订前 v1.6 (commit 9b29d49c) 的行号; KB 出处相对 `knowledge_base/`。\n",
       "| # | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|"]
def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
orig = s
for n, (cat, old, new, src) in enumerate(E, 1):
    c = s.count(old)
    assert c == 1, f"#{n} expected 1x, found {c}: {old[:60]!r}"
    line = orig[:orig.index(old)].count("\n") + 1
    s = s.replace(old, new)
    o, w = (old, new) if len(old) < 400 else (old[:200] + " …", new[:260] + " …")
    log.append(f"| {n} | {cat} | L{line} | {cell(o)} | {cell(w)} | {cell(src)} |")

# ---- §8 按 KB 重新生成 ----
dom = {}
for sp in sorted((KB / "domains").glob("*/spec.md")):
    t = sp.read_text(); d = sp.parent.name
    name = re.match(r"# \S+ — (.+)", t).group(1).strip()
    m = re.search(r"> Class: ([^|]+)\| Structure: (.+)", t)
    topic = [v.group(1) for v in re.finditer(r"^### ([A-Z][A-Z0-9]+)\s*\n(?:(?!^### ).)*?\*\*Role:\*\* Topic", t, re.M | re.S)]
    dom[d] = (name, m.group(1).strip(), m.group(2).strip().rstrip("."), " / ".join(topic) or "—")
ORDER = [("Special-Purpose", "Special-Purpose 域"), ("Interventions", "Interventions Class"), ("Events", "Events Class"),
         ("Findings", "Findings Class"), ("Findings About", "Findings About"), ("Trial Design", "Trial Design 域"),
         ("Study Reference", "Study Reference 数据集"), ("Relationship", "Relationship 数据集")]
out = ["## §8. 域速查表 (KB 63 个域 + DI: Class / Structure / Topic 变量)", "",
       "本节由 KB 各域 `spec.md` 的标题行和 \"Class | Structure\" 行生成 (kb-2026.11.28), Structure 为 KB 原文; Topic 取 spec 中 Role=Topic 的变量.",
       "DI 在 KB 中只有 assumptions (无 spec), 单独列出. 逐变量细节查 02 spec.", ""]
for k, (cls, title) in enumerate(ORDER, 1):
    ds = sorted(d for d, v in dom.items() if v[1] == cls)
    extra = 1 if cls == "Study Reference" else 0
    out += [f"### §8.{k} {title} ({len(ds) + extra})", "", "| Domain | Name | Topic | Structure |", "|:------:|------|-------|-----------|"]
    for d in ds:
        n_, _, st, tp = dom[d]
        out.append(f"| {d} | {n_} | {tp} | {st} |")
    if cls == "Study Reference":
        out.append("| DI | Device Identifiers | SPDEVID (被标识的变量) | 见 SDTMIG-MD; 原属 special-purpose, 自 SDTM v1.7 起为 study reference 数据集 (KB `domains/DI/assumptions.md` §9.1) |")
    out.append("")
a = s.index("## §8. 域速查表")
b = s.index("\n---\n\n## §9.", a)
old8 = s[a:b]
s = s[:a] + "\n".join(out).rstrip() + "\n" + s[b:]
log.append(f"| {len(E) + 1} | 计数 / 域名 / Class | L{orig[:orig.index('## §8. 域速查表')].count(chr(10)) + 1}–§9 前 | §8 手写域速查表: 标题称 63 域实列 48 行; 含 KB 不存在的 SA (Clinical Safety); "
           "RS 名写成 Response Evaluations、UR 写成 Urinalysis、LB/EG/PC/PP/IE/FA/TU/TR/GF/TI/CM 名称缩写或不符; Special Purpose 漏 SM; SV/TV/TM/TD 等 Structure 与 KB 不符 | "
           "整节按 KB 重新生成: 8 个 Class 小节, 64 行 (63 个 spec 域 + DI), 名称 / Class / Structure 取 KB 原文 | 各 `domains/*/spec.md` 标题与 Class/Structure 行; `domains/DI/assumptions.md` |")
F.write_text(s)
LOG.write_text("\n".join(log) + "\n")
print(f"applied {len(E)} edits + §8 regenerated ({sum(1 for l in out if l.startswith('| ') and not l.startswith('| Domain'))} rows)")

#!/usr/bin/env python3
"""Gemini 04 第二轮修订 (S10 attempt 2): 处理复核 (evidence/step_10_audit.md) 的 PARTLY 2 条 + §8 DI Topic + 遗漏 O1-O22,
外加写作方补扫出的同类指针 (L593/612/1955/2237/2529) 和 DSDECOD 取值.
在 fix_gemini04.py 的产物上运行. 每处先断言原文恰好出现 1 次再替换; 修订清单追加到 edits.md (编号接 76 之后).
用法: python3 fix_gemini04_r2.py <04.md> <edits.md>
"""
import sys
from pathlib import Path

F, LOG = Path(sys.argv[1]), Path(sys.argv[2])
s = s0 = F.read_text()
AE_EXP = ["AELLT", "AELLTCD", "AEPTCD", "AEHLT", "AEHLTCD", "AEHLGT", "AEHLGTCD", "AEBODSYS", "AEBDSYCD",
          "AESOC", "AESOCCD", "AESER", "AEACN", "AEREL", "AESTDTC", "AEENDTC"]

# (复核编号, 类别, 原文, 新文, KB 出处)
E = [
("#36", "变量含义", "- `NEWLPROG` — New Lesion Progression (新病灶是否提示进展)",
 "- `NEWLPROG` — New Lesion Progression (基于新病灶的进展是否明确: EQUIVOCAL / UNEQUIVOCAL)",
 "terminology/core/oncology_part1.md:294; domains/RS/examples.md (EQUIVOCAL / UNEQUIVOCAL)"),
("#37", "变量用法", "- 用 LBLNKID (--LNKID) 或 RELREC 关联两条",
 "- 用 LBGRPID 或 RELREC 关联两条 (同一 LB 域内; --LNKID 用于跨域关联)",
 "chapters/ch04 §4.2.6 (--LNKID 关联不同域); chapters/ch08 §8.1 (--GRPID), §8.2.1 (RELREC)"),
("#76", "§8 Topic", "| DI | Device Identifiers | SPDEVID (被标识的变量) |", "| DI | Device Identifiers | — (KB 无 spec) |",
 "domains/DI/ 只有 assumptions.md, 无 spec, 无 Role=Topic 变量"),
# ---- RELREC (O1-O4) ----
("O1", "Core / 变量", "   - RELTYPE = \"ONE\" (一对一) 或 \"MANY\" (一对多)",
 "   - RELTYPE 留空 (记录级关系不填; ONE / MANY 只在数据集级关系中填写)",
 "domains/RELREC/spec.md §RELTYPE (Used only when identifying a relationship between datasets); chapters/ch08 §8.2.2 Example 1 (RELTYPE 列为空)"),
("O2", "Core / 变量", "   - 常用 RELTYPE = \"MANY\" (一对多)", "   - RELTYPE 同样留空",
 "domains/RELREC/spec.md §RELTYPE; chapters/ch08 §8.2.2"),
("O3", "Core", "   - IDVAR 可为空 (dataset-level), 只填 RDOMAIN + RELID",
 "   - USUBJID 和 IDVARVAL 为空; IDVAR (Req) 填两个数据集的合并键 (如 TULNKID / TRLNKID); RELTYPE 填 ONE / MANY",
 "domains/RELREC/spec.md §IDVAR Core=Req; chapters/ch08 §8.3.1 (USUBJID and IDVARVAL are null; TU ONE / TR MANY)"),
("O4", "Core / 变量", "| 1 | ABC-001 | AE | ABC-001-0001 | AESEQ | \"5\" | ONE | \"R001\" |\n| 2 | ABC-001 | CM | ABC-001-0001 | CMSEQ | \"3\" | ONE | \"R001\" |",
 "| 1 | ABC-001 | AE | ABC-001-0001 | AESEQ | \"5\" | | \"R001\" |\n| 2 | ABC-001 | CM | ABC-001-0001 | CMSEQ | \"3\" | | \"R001\" |",
 "chapters/ch08 §8.2.2 Example 1 (AE↔CM 记录级, RELTYPE 为空)"),
("O4", "Core / 变量", "- `RELTYPE=\"ONE\"` 表示 AE 一条 → CM 一条 (一对一关系); `\"MANY\"` 表示一对多.",
 "- 记录级关系 `RELTYPE` 留空; `ONE` / `MANY` 只用于数据集级关系 (ch08 §8.3).",
 "domains/RELREC/spec.md §RELTYPE; chapters/ch08 §8.3.1"),
# ---- SUPPQUAL (O5-O6) ----
("O6", "计数 / Core", "**SUPPAE 结构变量 (必填 6 字段)**:",
 "**SUPPAE 结构变量 (Req 7 个: STUDYID / RDOMAIN / USUBJID / QNAM / QLABEL / QVAL / QORIG; IDVAR / IDVARVAL / QEVAL 为 Exp)**:",
 "domains/SUPPQUAL/spec.md (Req ×7, Exp ×3)"),
("O5", "Core", "| QORIG | 来源 (可选) | \"CRF\" |", "| QORIG | 来源 (Req) | \"CRF\" |", "domains/SUPPQUAL/spec.md §QORIG Core=Req"),
("O5", "Core", "| QEVAL | 评价者 (可选) | \"INVESTIGATOR\" |", "| QEVAL | 评价者 (Exp) | \"INVESTIGATOR\" |",
 "domains/SUPPQUAL/spec.md §QEVAL Core=Exp"),
# ---- AE 计数 (O7-O9) ----
("O7", "计数 / Core", "- **Exp** (约 10 个): AESER, AEREL, AEACN, AELLT, AELLTCD, AEPTCD, AEHLT, AEHLTCD, AEHLGT, AEHLGTCD",
 "- **Exp** (16 个): " + ", ".join(AE_EXP), "domains/AE/spec.md (Core=Exp 恰 16 个)"),
("O8", "Core", "/ AESCAN / AESOD / 所有 timing 变量)", "/ AESCAN / AESOD / AESTDTC 与 AEENDTC 以外的 timing 变量)",
 "domains/AE/spec.md §AESTDTC, §AEENDTC Core=Exp"),
("O9", "计数 / Core", "- Exp (10 个左右): AESER / AEREL / AEACN / AELLT / AELLTCD / AEPTCD / AEHLT / AEHLTCD / AEHLGT / AEHLGTCD",
 "- Exp (16 个): " + " / ".join(AE_EXP), "domains/AE/spec.md (Core=Exp 恰 16 个)"),
# ---- 变量存在 (O10, O21, O22) ----
("O10", "变量存在", "### §2.19 Events Class 不用 --OCCUR/--STAT", "### §2.19 AE 不用 --OCCUR/--STAT/--REASND",
 "domains/AE/assumptions.md 第 10 条 (只针对 AE)"),
("O10", "变量存在", "- CE, DS, DV 类似, 但部分 Event 域允许 --OCCUR (如 MH 的 MHOCCUR).",
 "- 其他 Events 域不能类推: DS、DV、BE 的 spec 中没有这三个变量; CE、HO、MH 则有 --OCCUR / --STAT / --REASND (均为 Perm).",
 "domains/CE|HO|MH/spec.md (CEOCCUR/CESTAT/CEREASND 等 Core=Perm); DS/DV/BE spec 无此三变量"),
("O21", "变量存在 (Topic)", "   - Interventions 类: `--TRT` (e.g., CMTRT) 或 `--TERM`",
 "   - Interventions 类: `--TRT` (e.g., CMTRT); 7 个 Interventions 域 (AG/CM/EC/EX/ML/PR/SU) 都用 --TRT",
 "domains/{AG,CM,EC,EX,ML,PR,SU}/spec.md Role=Topic 均为 --TRT"),
("O21", "变量存在 (Topic)", "  - Interventions: `--TRT` (CMTRT / EXTRT / AGTRT / PRTRT) 或 `--TERM` 某些域",
 "  - Interventions: `--TRT` (CMTRT / EXTRT / AGTRT / PRTRT; 7 个 Interventions 域都用 --TRT)",
 "同上"),
("O22", "Core", "LBSTNRLO, LBSTNRHI, LBNRIND, 各种 timing",
 "LBSTNRLO, LBSTNRHI, LBNRIND, LBLOBXFL, VISITNUM, LBDTC (其余 timing 变量为 Perm)",
 "domains/LB/spec.md (Exp 含 LBLOBXFL / VISITNUM / LBDTC; VISIT / LBDY / LBTPT 等为 Perm)"),
("O22", "Core", "- Exp: VSORRES, VSORRESU, VSSTRESC, VSSTRESN, VSSTRESU, 各种 timing",
 "- Exp: VSORRES, VSORRESU, VSSTRESC, VSSTRESN, VSSTRESU, VSLOBXFL, VISITNUM, VSDTC (其余 timing 变量为 Perm)",
 "domains/VS/spec.md (Exp 含 VSLOBXFL / VISITNUM / VSDTC)"),
# ---- 命名 (O20, O11-O14) ----
("O20", "变量命名", "SUPPAE QNAM=\"AERASHARE\" QVAL", "SUPPAE QNAM=\"RASHAREA\" QVAL",
 "domains/SUPPQUAL/spec.md §QNAM (不超过 8 个字符)"),
("O18", "指针", "**SDTM 规则 (ch04 §3)**:", "**SDTM 规则 (ch04 §4.1.7)**:", "chapters/ch04 §4.1.7 Splitting Domains"),
("O11", "命名", "- 可按 **QSCAT** (questionnaire type) 拆分: QSHAMA (HAM-A), QSHAMD (HAM-D), ...",
 "- 可按 **QSCAT** (questionnaire type) 拆分 (拆分时 QSCAT 不能为空): 如 QS36 (SF-36)",
 "chapters/ch04 §4.1.7 (--CAT must not be null; 第 6 条示例 QS36)"),
("O12", "命名 / 计数", "- dataset name 格式: 原 domain + 2-4 字符 suffix",
 "- dataset name 格式: 2 字符 domain code 后最多加 2 个字符 (总长 ≤ 4); FA 也可按父域拆, 如 FACM",
 "chapters/ch04 §4.1.7 第 6 条"),
("O11", "命名", "- 拆分后 SUPP-- 同步拆: SUPPQSHAMA, SUPPQSHAMD",
 "- 拆分后 SUPP-- 同步拆: SUPPQS36, SUPPFACM; SUPP-- 中 RDOMAIN 仍填 2 字符 domain code",
 "chapters/ch04 §4.1.7 第 7 条"),
("O11", "命名", "- RELREC RDOMAIN 可填完整 dataset name (如 \"QSHAMA\") 或仅 domain code (\"QS\")",
 "- RELREC 中只有拆分 FA 的数据集级关系才可在 RDOMAIN 填 4 字符 dataset name (如 \"FACM\"); 其他情况填 domain code",
 "chapters/ch04 §4.1.7 第 8 条"),
("O18", "指针", "ch04_general_assumptions.md` §3.x (Dataset Splitting)", "ch04_general_assumptions.md` §4.1.7 (Splitting Domains)",
 "chapters/ch04 §4.1.7"),
("O12", "命名 / 计数", "- 拆分 dataset name: 2-4 字符 suffix 接原 domain code",
 "- 拆分 dataset name: 原 2 字符 domain code 后最多加 2 个字符 (总长 ≤ 4)", "chapters/ch04 §4.1.7 第 6 条"),
("O13", "命名", "  - 示例: QS → QSHAMA, QSHAMD, QSEQ5D", "  - 示例: QS → QS36 (SF-36); FA → FACM (按父域 CM 拆)",
 "chapters/ch04 §4.1.7 第 6 条"),
("O13", "命名", "  - 示例: SUPPQS → SUPPQSHAMA, SUPPQSHAMD", "  - 示例: SUPPQS → SUPPQS36; SUPPFA → SUPPFACM",
 "chapters/ch04 §4.1.7 第 7 条"),
("O14", "命名 / 指针", "按 QSCAT 拆成 QSHAMD / QSHAMA 等 (ch04 §3 Dataset Splitting).",
 "按 QSCAT 拆成 QS36 等 (数据集名 ≤ 4 字符; ch04 §4.1.7 Splitting Domains).", "chapters/ch04 §4.1.7 第 6 条"),
# ---- 指针 (O15-O18 + 补扫) ----
("O15", "指针", "§4.4 (Timing), §4.1.4.10 (EPOCH)", "§4.4 (Timing), §4.1.3.1 (EPOCH)", "chapters/ch04 §4.1.3.1 EPOCH Variable Guidance"),
("O16", "指针", "(对照 chapters/ch04_general_assumptions.md §8 Representing Relationships and Data)",
 "(对照 chapters/ch08_relationships.md, Representing Relationships and Data)", "chapters/ch08 (标题)"),
("O16", "指针", "**对比 (对照 ch04 §8)**:", "**对比 (对照 ch08)**:", "chapters/ch08"),
("O16", "指针", "**RELREC 用途 (ch04 §8)**:", "**RELREC 用途 (ch08)**:", "chapters/ch08"),
("O16", "指针", "**RELREC 三种用法 (对照 ch04 §8)**:", "**RELREC 三种用法 (对照 ch08)**:", "chapters/ch08"),
("O17", "指针", "(对照 ch04 §4.4.3 Study Day)", "(对照 ch04 §4.4.4 Study Day)", "chapters/ch04 §4.4.4 Use of the Study Day Variables"),
("O17", "指针", "§4.4.3 (Study Day), §4.4.4 (ISO 8601 format)", "§4.4.4 (Study Day), §4.4.1 (ISO 8601 format)",
 "chapters/ch04 §4.4.4; §4.4.1 Formats for Date/Time Variables"),
("O17", "指针", "**Study Day 计算依据** (ch04 §4.4.3):", "**Study Day 计算依据** (ch04 §4.4.4):", "chapters/ch04 §4.4.4"),
("O17", "指针", "(RFSTDTC §, RFENDTC §), `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.3\n",
 "(RFSTDTC §, RFENDTC §), `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.4\n", "chapters/ch04 §4.4.4"),
("O17", "指针", "**Study Day 黄金公式** (ch04 §4.4.3):", "**Study Day 黄金公式** (ch04 §4.4.4):", "chapters/ch04 §4.4.4"),
("O17", "指针", "Day -1 是前一日. 源: ch04 §4.4.3.", "Day -1 是前一日. 源: ch04 §4.4.4.", "chapters/ch04 §4.4.4"),
("O18", "指针", "ch04_general_assumptions.md` §4.1.2 (General Observation Classes)",
 "ch08_relationships.md` §8.6.1 (Guidelines for Determining the General Observation Class)",
 "chapters/ch08 §8.6.1; ch04 §4.1.2 实为 Relationship to Analysis Datasets"),
("O18", "指针", "**判定规则 (ch04 §4.2.7)**:", "**判定规则 (ch04 §4.5.9)**:", "chapters/ch04 §4.5.9 Baseline Values"),
("O18", "指针", "§LBBLFL (若有), `knowledge_base/chapters/ch04_general_assumptions.md` §4.2.7",
 "§LBBLFL (若有), `knowledge_base/chapters/ch04_general_assumptions.md` §4.5.9", "chapters/ch04 §4.5.9"),
("O18", "指针", "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.2\n",
 "**源路径**: `knowledge_base/chapters/ch04_general_assumptions.md` §4.4.5\n", "chapters/ch04 §4.4.5 Clinical Encounters and Visits"),
("补扫", "指针", "**SDTM 约定 (对照 ch04 §4.2)**:", "**SDTM 约定 (对照 ch04 §4.2.5)**:", "chapters/ch04 §4.2.5 Convention for Missing Values"),
("补扫", "指针", "§4.2 (handling of missing values)", "§4.2.5 (Convention for Missing Values)", "chapters/ch04 §4.2.5"),
("补扫", "指针", "`knowledge_base/chapters/ch04_general_assumptions.md` §3 (Datasets and Domains)",
 "`knowledge_base/chapters/ch02_fundamentals.md` §2.2 (Datasets and Domains)", "chapters/ch02 §2.2; ch04 无 §3"),
("补扫", "指针", "`knowledge_base/chapters/ch04_general_assumptions.md` §4.1.2 (Interventions class)",
 "`knowledge_base/model/02_observation_classes.md` §3.1.1 (The Interventions Observation Class)",
 "model/02_observation_classes.md §3.1.1"),
("补扫", "指针", "`knowledge_base/chapters/ch04_general_assumptions.md` §4 (Variable Naming)",
 "`knowledge_base/chapters/ch04_general_assumptions.md` §4.2.1 (Variable-naming Conventions), §4.2.2 (Two-character Domain Identifier); `knowledge_base/chapters/ch02_fundamentals.md` §2.6 (Creating a New Domain)",
 "chapters/ch04 §4.2.1, §4.2.2; chapters/ch02 §2.6"),
# ---- 域名全称 (O19) ----
("O19", "域名", "### §1.15b ECG (EG) 域和 Findings Class 模式", "### §1.15b ECG Test Results (EG) 域和 Findings Class 模式", "domains/EG/spec.md:1"),
("O19", "域名", "**SDTM 域**: EG (ECG). Class: Findings.", "**SDTM 域**: EG (ECG Test Results). Class: Findings.", "domains/EG/spec.md:1"),
("O19", "域名", "### §1.19 Questionnaire (QS) 和", "### §1.19 Questionnaires (QS) 和", "domains/QS/spec.md:1"),
("O19", "域名", "### §21.2 Questionnaire (QS) 域", "### §21.2 Questionnaires (QS) 域", "domains/QS/spec.md:1"),
("O19", "域名", "\nRS (Disease Response)\n", "\nRS (Disease Response and Clin Classification)\n", "domains/RS/spec.md:1"),
("O19", "域名", "### §14.4 RS (Disease Response) 核心变量", "### §14.4 RS (Disease Response and Clin Classification) 核心变量", "domains/RS/spec.md:1"),
("O19", "域名", "同时在 **RS (Disease Response)** 记", "同时在 **RS (Disease Response and Clin Classification)** 记", "domains/RS/spec.md:1"),
("O19", "域名", "### §22.2 MI (Microscopic Finding) 病理微观", "### §22.2 MI (Microscopic Findings) 病理微观", "domains/MI/spec.md:1"),
("O19", "域名", "### §22.4 OE (Ophthalmic Exam) 眼科检查", "### §22.4 OE (Ophthalmic Examinations) 眼科检查", "domains/OE/spec.md:1"),
# ---- CT 取值 (复核 FYI) ----
("FYI", "CT", "→ DS.DSDECOD (C66731/C99078 或 sponsor CT) 标准化",
 "→ DS.DSDECOD 用 NCOMPLT codelist (C66727) 的 \"SCREEN FAILURE\" 标准化",
 "domains/DS/spec.md §DSDECOD (NCOMPLT C66727); terminology/core/disposition.md:29 (C66731 实为 Sex)"),
("FYI", "CT", "- DS.DSDECOD=\"SCREENING FAILURE\" → DM.ARMNRS=\"SCREEN FAILURE\"",
 "- DS.DSDECOD=\"SCREEN FAILURE\" → DM.ARMNRS=\"SCREEN FAILURE\"", "terminology/core/disposition.md:29"),
("FYI", "CT", "DS (DSDECOD=\"ADVERSE EVENT\" / \"WITHDRAWN BY SUBJECT\" 等)", "DS (DSDECOD=\"ADVERSE EVENT\" / \"WITHDRAWAL BY SUBJECT\" 等)",
 "terminology/core/disposition.md:22 (C49634 WITHDRAWAL BY SUBJECT)"),
("FYI", "CT", "DS (DSDECOD=\"SCREENING FAILURE\")", "DS (DSDECOD=\"SCREEN FAILURE\")", "terminology/core/disposition.md:29"),
]

rows = []
for n, (ref, cat, old, new, src) in enumerate(E, 77):
    c = s.count(old)
    assert c == 1, f"#{n} ({ref}) 原文出现 {c} 次: {old[:60]!r}"
    line = s0[:s0.index(old)].count("\n") + 1 + (1 if old.startswith("\n") else 0)  # 行号按本轮输入 (未改动前) 计
    s = s.replace(old, new)
    rows.append((n, ref, cat, line, old.strip("\n"), new.strip("\n"), src))
F.write_text(s)

def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
out = ["", "## 第二轮 (S10 attempt 2): 复核 PARTLY / 遗漏 O1-O22 / 写作方补扫", "",
       "行号为第一轮修订后 (attempt 1 产物) 的行号. `复核#` 对应 `evidence/step_10_audit.md`.", "",
       "| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|---|"]
out += [f"| {n} | {r} | {c} | L{l} | {cell(o)} | {cell(w)} | {cell(k)} |" for n, r, c, l, o, w, k in rows]
LOG.write_text(LOG.read_text().rstrip("\n") + "\n" + "\n".join(out) + "\n")
print(f"applied {len(rows)} round-2 edits")

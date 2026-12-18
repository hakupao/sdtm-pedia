#!/usr/bin/env python3
"""Gemini 04 第三轮修订 (S10 attempt 3): 处理第二轮复核 (evidence/step_10_audit_r2.md) 的 PARTLY #125、
§4.1 遗漏 R1-R14、§4.2 判断项、§4.3 5 类外实质问题、§4.4 CT 取值. 在 fix_gemini04_r2.py 产物上运行.
用法: python3 fix_gemini04_r3.py <04.md> <edits.md>
"""
import sys
from pathlib import Path

F, LOG = Path(sys.argv[1]), Path(sys.argv[2])
s = s0 = F.read_text()
FA = "Findings About Events or Interventions"

# (复核编号, 类别, 原文, 新文, KB 出处)
E = [
# ---- 4.1 计入判定 ----
("R1", "Core", "A: 原则 AEDECOD Core=Req 不能空. 但 AE assumptions §2.c 允许: 若 AETERM 未在字典中, AEDECOD 可空 (记在 sponsor 文档). 源: `knowledge_base/domains/AE/assumptions.md` §2.c.",
 "A: 不能. AEDECOD Core=Req, 必须有值; AETERM 应用标准字典 (如 MedDRA) 编码, 字典名和版本写在 Define-XML 中. 源: `knowledge_base/domains/AE/assumptions.md` 第 2 条 c 款.",
 "domains/AE/assumptions.md:30 (2.c: It is a required variable and must have a value); AE/spec.md AEDECOD Core=Req"),
("R3", "数据集", "- **SUPPQUAL** = 可选的**合并形式**, sponsor 可将所有 SUPP-- 合并成一个 SUPPQUAL 数据集提交 (FDA 允许两种形式)\n\n**提交惯例**: SDTMIG v3.4 推荐**按域拆分** (SUPPAE + SUPPCM + ...), 不推荐合并 SUPPQUAL. 但有些审查端偏好合并形式.",
 "- **SUPPQUAL** = 这类数据集的通用规格名 (Supplemental Qualifiers for [domain name]). SDTMIG v3.1 引入的单一 SUPPQUAL 合并数据集做法**已废止**\n\n**提交规则**: 每个域对应一个 SUPP-- 数据集 (如 DM 的放 suppdm.xpt); 拆分域时可用更长的名字 (如 SUPPFAMH).",
 "chapters/ch08 §8.4.2 (ch08:224, The single SUPPQUAL dataset option ... was deprecated); domains/SUPPQUAL/spec.md:1"),
("R2", "Core", "| USUBJID | Unique Subject ID | Char | (subject-level 或 record-level 时必填; dataset-level 可空) |",
 "| USUBJID | Unique Subject ID | Char | **Req**, 不能为空 |", "domains/SUPPQUAL/spec.md:31 USUBJID Core=Req; ch08 §8.4.1"),
("R2", "Core", "| IDVAR | 父域 join 字段名 | Char | \"AESEQ\" (通常) / null (dataset-level) |",
 "| IDVAR | 父域 join 字段名 | Char | \"AESEQ\" (通常); 父记录在 DM 时 IDVAR / IDVARVAL 为空 |",
 "chapters/ch08 §8.4.1 表后说明 (DM 例外)"),
("R2/R4", "Core / 命名", "**场景 3**: Dataset-level supplement (罕见).\n- IDVAR 和 IDVARVAL 都空\n- USUBJID 空\n- QNAM=\"STUDYGROUP\", QVAL=\"Phase II Cohort A\"",
 "**场景 3**: DM 的补充字段 (SUPPDM).\n- 父记录在 DM (每个受试者一条), 所以 IDVAR 和 IDVARVAL 都空; USUBJID 照常填写\n- 研究层级的信息不放 SUPP--, 放 TS 等试验设计域",
 "chapters/ch08 §8.4.1 (DM 例外; STUDYID/RDOMAIN/USUBJID 足以定位 DM 记录); SUPPQUAL/spec.md:31, :59 (QNAM ≤ 8)"),
("R3", "数据集", "| Sponsor 自定义字段 | SUPP-- (per-domain) 或 SUPPQUAL (合并) | §19 |",
 "| Sponsor 自定义字段 | SUPP-- (每域一个; 单一 SUPPQUAL 合并数据集已废止) | §19 |", "chapters/ch08 §8.4.2"),
("R5", "命名", "| 或填 RSTESTCD=\"BASELINE TUMOR BURDEN\" |", "| baseline 肿瘤负荷用 TR 记录 (如 TRTESTCD=\"SUMDIAM\") |",
 "chapters/ch04:247 (--TESTCD ≤ 8, 只含字母数字下划线); domains/TR/examples.md (SUMDIAM)"),
("R6", "命名", "- **MB (Microbiology Specimen)**: MBTESTCD=\"ORG\" / \"ORGNM\" / \"ORGCOLONY\", MBORRES 填病原体名",
 "- **MB (Microbiology Specimen)**: MBTESTCD=\"MCORGIDN\" (Microbial Organism Identification), MBORRES 填病原体名",
 "chapters/ch04:247; domains/MB/examples.md (MCORGIDN)"),
("R7", "命名", "| QSTESTCD | **Req** | \"EQ5-3M\" (Mobility dimension code) |",
 "| QSTESTCD | **Req** | \"EQ5D0201\" (QSTEST \"EQ5D02-Mobility\") |",
 "chapters/ch04:247; terminology/questionnaires/questionnaires_part12.md:203"),
("R8", "命名", "支持尿常规 (\"pH\" / \"SPEC_GRAV\" / \"PROTEIN\" / \"BLOOD\") + semi-quantitative 结果 (trace/+/++/+++) + 其他泌尿发现. 业务边界: Label \"Urinary System Findings\" 比 Urinalysis 更广, 但 urinalysis 场景是其最常用子集.",
 "示例 \"COUNT\" / \"LENGTH\" / \"RBLDFLW\" (Renal Blood Flow). 业务边界: UR 记录肾、输尿管、膀胱、尿道的生理和形态学发现; 尿常规 (urinalysis, 如 pH / 尿蛋白) 是实验室检查, 放 LB (LBCAT=\"URINALYSIS\").",
 "domains/UR/assumptions.md:5; UR/spec.md §URTESTCD (Examples COUNT/LENGTH/RBLDFLW); LB/assumptions.md:56; LB/examples.md (LBCAT URINALYSIS)"),
("R8", "域名 / 计数", "URTESTCD 绑 C129942 (Urinary System Test Code)", "URTESTCD 用 URNSTSCD codelist (C129942)",
 "domains/UR/spec.md §URTESTCD (URNSTSCD) C129942"),
("R9", "命名", "- 第 1 个后缀 QNAM 不带 numeric suffix (QNAM 直接等于父变量)\n- 追加 1-digit 累加 (QNAM1, QNAM2, ...)",
 "- 标准变量 (如 AETERM) 的超长部分: 每 200 字符一条 SUPP 记录, QNAM = 父变量名加 1 位数字 (AETERM1, AETERM2, ...)\n- 本身就是 SUPP 变量的长文本: 第 1 个 QNAM 不带数字后缀, 其余加 1, 2, ...",
 "chapters/ch04 §4.5.3.2 (ch04:1409-1410)"),
("R10", "计数", "`knowledge_base/domains/TI/spec.md` (7 变量全)", "`knowledge_base/domains/TI/spec.md` (共 8 个变量)",
 "domains/TI/spec.md (STUDYID, DOMAIN, IETESTCD, IETEST, IECAT, IESCAT, TIRL, TIVERS)"),
("R12", "指针", "`knowledge_base/domains/PC/assumptions.md` (§3: Controlled Terminology Rules for Pharmacokinetics)",
 "`knowledge_base/domains/PC/assumptions.md` (第 2 条: CDISC Controlled Terminology Rules for Pharmacokinetics)", "domains/PC/assumptions.md:19"),
("R13", "指针", "**做法 (对照 LB/assumptions §3)**:", "**做法 (对照 ch04 §4.5.1.1; LB assumptions 第 7 条)**:",
 "chapters/ch04 §4.5.1.1 Original and Standardized Results; domains/LB/assumptions.md:76 (#7 LBORRESU 用 UNIT codelist)"),
("R13", "指针", "`knowledge_base/domains/LB/assumptions.md` §3 (unit conversion)",
 "`knowledge_base/chapters/ch04_general_assumptions.md` §4.5.1.1 (Original and Standardized Results); `knowledge_base/domains/LB/assumptions.md` 第 7 条 (LBORRESU 用 UNIT codelist)",
 "同上"),
("R14", "计数", "见 04 §3.1 第 20 条", "见 04 §3.1 第 18 条", "本文件 §3.1 (C142179 为第 18 条)"),
("#125", "指针", "`knowledge_base/chapters/ch02_fundamentals.md` §2.2 (Datasets and Domains)",
 "`knowledge_base/chapters/ch02_fundamentals.md` §2.4 (Datasets Other than General Observation Class Domains)",
 "chapters/ch02:61-68 §2.4 (trial design datasets do not contain subject data)"),
# ---- 4.2 判断项 ----
("4.2", "Core", "**!! 通用规则**: 每域的 STUDYID / DOMAIN / USUBJID / --SEQ 必 Req;",
 "**!! 通用规则**: 一般观察类域的 STUDYID / DOMAIN / USUBJID / --SEQ 都是 Req (RELREC、RELSUB 中 USUBJID 为 Exp);",
 "各 domains/*/spec.md (USUBJID 非 Req 只有 RELREC、RELSUB)"),
("4.2", "Core", "- STUDYID / DOMAIN / USUBJID / **--SEQ**: 全域 Req", "- STUDYID / DOMAIN / USUBJID / **--SEQ**: 一般观察类域都是 Req",
 "同上"),
("4.2", "Core", "- VISITNUM (Num, Exp in Findings): Visit 序号, 数字", "- VISITNUM (Num; 多数 Findings 域为 Exp, CP / IE / SC 为 Perm): Visit 序号, 数字",
 "domains/{CP,IE,SC}/spec.md VISITNUM Core=Perm"),
("4.2", "Core", "- Req: STUDYID, DOMAIN, USUBJID, SUBJID, COUNTRY, SEX\n- Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC, DTHFL, SITEID(Req), RACE,",
 "- Req (7): STUDYID, DOMAIN, USUBJID, SUBJID, SITEID, COUNTRY, SEX\n- Exp: RFSTDTC, RFENDTC, RFICDTC, RFPENDTC, RFXSTDTC, DTHDTC, DTHFL, RACE,",
 "domains/DM/spec.md (SITEID Core=Req)"),
("4.2", "计数", "### §18.1 Events Class 六域分工总览", "### §18.1 Events Class 主要域分工 (7 个 Events 域中的 6 个; BE 见 §1.25)",
 "domains/*/spec.md (Events 7 域: AE, BE, CE, DS, DV, HO, MH)"),
("4.2", "域名", "### §1.19 Questionnaires (QS) 和 Findings About (FA) 区分", f"### §1.19 Questionnaires (QS) 和 {FA} (FA) 区分", "domains/FA/spec.md:1"),
("4.2", "域名", "### §1.22 Findings About (FA) 跨 Events/Interventions", f"### §1.22 {FA} (FA) 跨 Events/Interventions", "domains/FA/spec.md:1"),
("4.2", "域名", "- 大量非标数据 → 考虑 Findings About (FA) 而非 SUPP--", f"- 大量非标数据 → 考虑 {FA} (FA) 而非 SUPP--", "domains/FA/spec.md:1"),
("4.2", "域名", "3. **大量非标字段** → 考虑 FA (Findings About) 或 custom domain", f"3. **大量非标字段** → 考虑 FA ({FA}) 或 custom domain", "domains/FA/spec.md:1"),
("4.2", "Core", "OELAT=\"LEFT\"/\"RIGHT\"/\"BILATERAL\" 必填. OETESTCD 支持 \"VACUITY\" (视力) / \"IOP\" (眼压) / \"FUNDUS\" 等.",
 "用 OELOC (如 \"EYE\" / \"LENS\") 和 OELAT (\"LEFT\" / \"RIGHT\") 标明部位, 两者都是 Exp. OETESTCD 示例 (KB): \"INTP\" (Interpretation) / \"CUPDISC\" (Cup-to-Disc Ratio) / \"LENSSTAT\" (Lens Status).",
 "domains/OE/spec.md OELOC / OELAT Core=Exp; OE/examples.md (INTP / CUPDISC / LENSSTAT)"),
("4.2", "计数", "| Q3 | LB HbA1c 超标, LBNRIND 三档 |", "| Q3 | LB HbA1c 超标, LBNRIND 取值 |", "terminology/core/general_part4.md (C78736 共 4 个 term)"),
("4.2", "指针", "- C66738 / C67152 / C66788 见 04 §3.1 (具体 Term 查 NCI EVS)",
 "- C66738 (Trial Summary Parameter Test Code) / C67152 (Trial Summary Parameter Test Name) / C66788 (Dictionary Name); 本 skill 不收录 Term 值, 查 NCI EVS",
 "terminology/core/trial_design.md 等 codelist 标题"),
("4.2", "指针", "| §9.4 问 DTHDTC |", "| §18.4 |", "本文件 §18.4 (DS.DSDECOD=\"DEATH\" → DM.DTHDTC)"),
("4.2", "命名", "- 开头通常不用父域前缀 (AE), 避免冲撞标准变量 (AE** 是 AE 域 reserved)\n- 但实际约定有用 \"AE\" 前缀的 (如 \"AESOSP\"), 只要 ≤ 8 字符就合规",
 "- 常用父域前缀 (如 \"AESOSP\"、\"AETRTEM\"), 但不能与该域的标准变量重名\n- 不能以数字开头, 只含字母、数字、下划线",
 "chapters/ch08 §8.4.1 (QNAM 规则), §8.4.3 示例 (AESOSP / AETRTEM)"),
("4.2", "命名", "- 可选前缀父域 2-char (如 \"AESOSP\" 用 \"AE\" 前缀), 但占用 2 字符. 大多 sponsor 不加前缀 (节约字符预算)",
 "- 常用父域前缀 (如 \"AESOSP\"; 多值时如 AELOC1), 前缀占用 8 字符中的 2 个",
 "chapters/ch08 §8.4.3; ch04 §4.2.8.3 (AELOC1)"),
# ---- 4.3 5 类外实质问题 ----
("4.3", "RELREC", "不同关系用不同 RELID. RELID 在 study 内 unique.", "不同关系用不同 RELID. RELID 在同一 USUBJID 内唯一.",
 "domains/RELREC/spec.md:68 (Unique value within USUBJID)"),
("4.3", "变量", "- **MS (Microbiology Susceptibility)**: MSTESTCD 填抗生素名, MSORRES",
 "- **MS (Microbiology Susceptibility)**: MSTESTCD 为药敏检测 (如 \"MICROSUS\" / \"MIC\"), 抗生素名放 MSAGENT (Exp), MSORRES",
 "domains/MS/spec.md §MSAGENT Core=Exp; MS/examples.md (MICROSUS + MSAGENT)"),
("4.3", "SUPP", "**场景 2**: CM 域的 CMINDC 只填了一个指征, 受试者实际有两个 (如降压药用于 HTN + prophylaxis).\n- SUPPCM: QNAM=\"CMINDC2\", QLABEL=\"Secondary Indication\", QVAL=\"Prophylaxis\"\n- 或直接在 CMINDC 里用多值分隔 (取决于 sponsor convention; 推荐 SUPPCM)",
 "**场景 2**: 受试者的一种用药有两个指征 (如降压药用于 HTN + prophylaxis).\n- CMINDC 填 \"MULTIPLE\"; 两个指征分别放 SUPPCM: QNAM=\"CMINDC1\" QVAL=\"HYPERTENSION\", QNAM=\"CMINDC2\" QVAL=\"PROPHYLAXIS\"\n- 不能在 CMINDC 里用分隔符写多个值 (每个 qualifier 每条记录只能有 1 个值)",
 "chapters/ch04 §4.2.8.3 (ch04:566-568)"),
("4.3", "RELREC", "- DV 可能关联到某 Visit → RELREC 记 (DV 和 VISIT 表记录关系).",
 "- DV 发生在某次访视 → 在 DV 中填 VISITNUM / VISIT 等 timing 变量, 不用 RELREC (见 §4.1 避免 RELREC 的情况).",
 "chapters/ch04 §4.4.5; 本文件 §4.1"),
("4.3", "Baseline", "- LBBLFL = \"Y\" 标记在**分析定义**的 baseline record\n- 通常是**研究药首次给药前的最后一次测量**",
 "- LBBLFL = \"Y\" 标记 **sponsor 定义**的 baseline record (Perm)\n- 首次给药 (RFXSTDTC) 前最后一个非缺失值用 **LBLOBXFL** 标记 (Exp); 分析用基线是 ADaM 的 ABLFL, 按 SAP 定义",
 "chapters/ch04 §4.5.9 (ch04:1564-1576); LB/spec.md LBLOBXFL=Exp, LBBLFL=Perm"),
("4.3", "域名 / 用法", "- **FA (Findings About) for PD**: 药效学结果 (biomarker 变化), Findings About 承载",
 f"- **PD (药效学) biomarker**: 按检测性质放到相应 Findings 域 (如 LB); FA ({FA}) 只用于关于某个事件或干预的发现",
 "domains/FA/assumptions.md §6.4.1; FA/spec.md:1"),
("4.3", "PC/PP", "**数据流**: EDC 采血 → LB 分析物浓度 (PC 域) → ADaM 派生 AUC/Cmax (PP 域部分可直接存 SDTM).",
 "**数据流**: 采血 → PC (分析物浓度) → PP (由 PC 浓度计算出的 PK 参数, 也是 SDTM 域) → ADaM.",
 "domains/PC/spec.md:1, PP/spec.md:1, PP/assumptions.md"),
("4.3", "RELREC", "3. **数据集级关系**: 整个 FA 数据集和某 QS 关联",
 "3. **数据集级关系**: 两个数据集之间的关系 (如 TU ↔ TR, 用 --LNKID 合并)", "chapters/ch08 §8.3.1 (TU/TR)"),
("4.3", "RELREC", "- 数据集级关联 (整个 FA 数据集和某 QS 关联)", "- 数据集级关联 (如 TU ↔ TR, 用 --LNKID 合并)", "chapters/ch08 §8.3.1"),
("4.3", "域", "不记录受试者个体发生的 milestone (后者走 Events 类或 MIDS 变量).",
 "不记录受试者个体发生的 milestone (后者记在 SM (Subject Disease Milestones), 其他域用 MIDS / RELMIDS / MIDSDTC 关联).",
 "domains/SM/spec.md:1; chapters/ch04 §4.4.11"),
("4.3", "域", "| Milestone 事件 | TM (定义) + MIDS 变量 (关联) |", "| Milestone 事件 | TM (定义) + SM (受试者发生) + MIDS 变量 (关联) |",
 "domains/SM/spec.md; TM/spec.md"),
# ---- 4.4 CT ----
("4.4", "CT", "- `C66789` — \"Completion Status\" codelist; 应用: LBSTAT, CMSTAT, MHSTAT, PCSTAT, VSSTAT (NOT DONE 类标记).",
 "- `C66789` — \"Not Done\" codelist; 应用: LBSTAT, CMSTAT, MHSTAT, PCSTAT, VSSTAT (NOT DONE 标记).", "terminology: Not Done (C66789)"),
("4.4", "CT", "- `C66726` — \"Unit of Drug Dispensed or Returned\" codelist; 应用: CMDOSFRM.",
 "- `C66726` — \"Pharmaceutical Dosage Form\" codelist; 应用: CMDOSFRM.", "terminology: Pharmaceutical Dosage Form (C66726)"),
("4.4", "CT", "- `C66768` — \"Outcome of Adverse Event\" codelist", "- `C66768` — \"Outcome of Event\" codelist", "terminology: Outcome of Event (C66768)"),
("4.4", "CT", "- `C111110` — \"Action Taken with Device\" codelist", "- `C111110` — \"Device Events Action Taken with Device\" codelist", "terminology (C111110)"),
("4.4", "CT", "- `C85492` — \"Method of Test\" codelist", "- `C85492` — \"Method\" codelist", "terminology: Method (C85492)"),
("4.4", "CT", "- `C78734` — \"Specimen Material Type\" codelist", "- `C78734` — \"Specimen Type\" codelist", "terminology: Specimen Type (C78734)"),
("4.4", "CT", "- `C66729` — \"Route of Administration\" codelist", "- `C66729` — \"Route of Administration Response\" codelist", "terminology (C66729)"),
("4.4", "CT", "- `C181175` — \"Lab Test Condition\" codelist", "- `C181175` — \"Test Condition Response\" codelist", "terminology (C181175)"),
("4.4", "CT", "- `C177908` — \"Collected Summary Result Type\" codelist", "- `C177908` — \"Collected Summarized Value Type Response\" codelist", "terminology (C177908)"),
("4.4", "CT", "- `C177910` — \"Result Scale\" codelist", "- `C177910` — \"Result Scale Response\" codelist", "terminology (C177910)"),
("4.4", "CT", "- `C179588` — \"Result Type\" codelist", "- `C179588` — \"Result Type Response\" codelist", "terminology (C179588)"),
("4.4", "CT", "- `TRT` — Trial type (如 OBSERVATIONAL / INTERVENTIONAL)",
 "- `TRT` — Investigational Therapy or Treatment (研究药); 研究类型是 `STYPE` (Study Type), 试验类型是 `TTYPE` (Trial Type)",
 "terminology/core/trial_design.md:151 (TRT), STYPE, TTYPE"),
("4.4", "CT", "RPTESTCD=\"PREG\", RPORRES=\"POSITIVE\"", "RPTESTCD=\"PREGST\" (Pregnant During the Study), RPORRES=\"Y\"",
 "domains/RP/examples.md (PREGST, 结果 Y/N)"),
]

rows = []
for n, (ref, cat, old, new, src) in enumerate(E, 141):
    c = s.count(old)
    assert c == 1, f"#{n} ({ref}) 原文出现 {c} 次: {old[:60]!r}"
    line = s0[:s0.index(old)].count("\n") + 1  # 行号按本轮输入 (未改动前) 计
    s = s.replace(old, new)
    rows.append((n, ref, cat, line, old, new, src))
F.write_text(s)

def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
out = ["", "## 第三轮 (S10 attempt 3): 第二轮复核 PARTLY #125 / R1-R14 / §4.2-§4.4", "",
       "行号为第二轮修订后 (attempt 2 产物) 的行号. `复核#` 对应 `evidence/step_10_audit_r2.md`.", "",
       "| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|---|"]
out += [f"| {n} | {r} | {c} | L{l} | {cell(o)} | {cell(w)} | {cell(k)} |" for n, r, c, l, o, w, k in rows]
LOG.write_text(LOG.read_text().rstrip("\n") + "\n" + "\n".join(out) + "\n")
print(f"applied {len(rows)} round-3 edits")

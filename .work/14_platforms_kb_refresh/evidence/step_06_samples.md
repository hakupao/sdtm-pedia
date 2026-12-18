# S6 规则 A 抽样清单 (seed=20261218)

> 生成: `python3 .work/14_platforms_kb_refresh/work/sample_audit.py --seed 20261218` (仓库根)。
> 总体: `git diff -U0 v1.4 kb-2026.11.28 -- knowledge_base` 中实质性 diff 块 (新文本 ≥6 个英文词) 共 1214 块; 每平台 6 条, 同一 KB 文件只抽 1 次。Gemini 第 6 条为手写 04 的事实核对 (GE6)。

## CH1 — chatgpt

- KB 文件: `knowledge_base/model/03_special_purpose_domains.md`  diff 块: `@@ -73 +83 @@ The Demographics domain includes a set of essential standard variables that desc`
- 平台文件: `03_model_all.md`
- 旧文本 (v1.4):

```text
**Structure:** One record per comment per subject (or per study)
```

- 新文本 (kb-2026.11.28):

```text
See the implementation guides for further guidance regarding use of additional identifier and timing variables.
```

## CH2 — chatgpt

- KB 文件: `knowledge_base/domains/GF/spec.md`  diff 块: `@@ -518,0 +519,4 @@`
- 平台文件: `04_domain_specs_all.md`
- 旧文本 (v1.4):

```text
(无, 纯新增)
```

- 新文本 (kb-2026.11.28):

```text
> ¹In this column, an asterisk (*) indicates that the variable may be subject to controlled terminology. CDISC/NCI codelist values are enclosed in parentheses.

> KB note (not in SDTMIG): C-codes after the parenthesised codelist names are NCI codelist codes added by this KB (CDISC CT).
```

## CH3 — chatgpt

- KB 文件: `knowledge_base/domains/TA/examples.md`  diff 块: `@@ -5 +5 @@ The core of the Trial Design Model is the TA dataset. For each arm of the trial,`
- 平台文件: `06_domain_examples_all.md`
- 旧文本 (v1.4):

```text
Although the TA dataset has 1 record for each trial element traversed by subjects assigned to an arm, it is generally more useful to work out the overall design of the trial at the study cell level first, then to work out the elements within each study cell, and finally to develop the definitions of the elements that are contained in the Trial Elements (TE) table.
```

- 新文本 (kb-2026.11.28):

```text
Although the TA dataset has 1 record for each trial element traversed by subjects assigned to the arm, it is generally more useful to work out the overall design of the trial at the study cell level first, then to work out the elements within each study cell, and finally to develop the definitions of the elements that are contained in the Trial Elements (TE) table.
```

## CH4 — chatgpt

- KB 文件: `knowledge_base/chapters/ch04_general_assumptions.md`  diff 块: `@@ -957,2 +1035,8 @@ CRF includes "Start Date" and "Stop Date", and checkboxes for "Prior" (if start`
- 平台文件: `02_chapters_all.md`
- 旧文本 (v1.4):

```text
CRF contains "Start Date", "Stop Date", and "Outcome" checkboxes for "Continuing" and "Unknown". No assessment date or visit information was collected. When "Unknown" is checked:
- AESTDTC = start date (e.g., "2006-10-01")
```

- 新文本 (kb-2026.11.28):

```text
Assumptions:

- CRF contains "Start Date", "Stop Date"
- Collection of "Outcome" includes checkboxes for "Continuing" and "Unknown", to be used, if necessary, at the end of the subject's participation in the trial
- No assessment date or visit information was collected

Example when "Unknown" is checked:
- AESTDTC is start date (e.g., "2006-10-01")
```

## CH5 — chatgpt

- KB 文件: `knowledge_base/chapters/ch08_relationships.md`  diff 块: `@@ -119 +119,3 @@ relrec.xpt:`
- 平台文件: `02_chapters_all.md`
- 旧文本 (v1.4):

```text
**Example 2:** Same scenario as Example 1, but in this case the way the data were collected indicated that the concomitant medications and laboratory findings were all in a single relationship to each other and the adverse event.
```

- 新文本 (kb-2026.11.28):

```text
**Example 2**

Example 2 is the same scenario as Example 1. In this case, however, the way the data were collected indicated that the concomitant medications and laboratory findings were all in a single relationship to each other and the adverse event.
```

## CH6 — chatgpt

- KB 文件: `knowledge_base/domains/DS/examples.md`  diff 块: `@@ -37,2 +37,2 @@ Data were also collected about several protocol milestones represented with DSCA`
- 平台文件: `06_domain_examples_all.md`
- 旧文本 (v1.4):

```text
| 13 | ABC123 | DS | 123104 | 2 | RANDOMIZED | RANDOMIZED | PROTOCOL MILESTONE | | SCREENING | 2003-09-30 | 2003-09-30 |
| 14 | ABC123 | DS | 123104 | 3 | COMPLETED | COMPLETED | DISPOSITION EVENT | STUDY PARTICIPATION | SCREENING | 2003-09-30 | 2003-09-30 |
```

- 新文本 (kb-2026.11.28):

```text
| 13 | ABC123 | DS | 123104 | 3 | RANDOMIZED | RANDOMIZED | PROTOCOL MILESTONE | | SCREENING | 2003-09-30 | 2003-09-30 |
| 14 | ABC123 | DS | 123104 | 2 | COMPLETED | COMPLETED | DISPOSITION EVENT | STUDY PARTICIPATION | SCREENING | 2003-09-30 | 2003-09-22 |
```

## GE1 — gemini

- KB 文件: `knowledge_base/domains/TU/assumptions.md`  diff 块: `@@ -44 +52,3 @@ The TU domain represents data that uniquely identifies tumors, lesions, or locat`
- 平台文件: `02_domains_spec_and_assumptions.md`
- 旧文本 (v1.4):

```text
3. For some response criteria (e.g., Lugano, Kumar IMWG 2016), tumors are assessed by location of interest. A record is required in TU in order to link the assessments of the particular location of interest in TR. In TULNKID = "L01", the spleen is identified as a location of interest using computerized tomography (CT) scan. In TULNKID = "L04", the whole body is identified as a location of interest using positron emission tomography (PET) scan.
```

- 新文本 (kb-2026.11.28):

```text
3. For some response criteria (e.g., Lugano, Kumar IMWG 2016), tumors are assessed by location of interest. A record is required in TU in order to link the assessments of the particular location of interest in TR.

    This example represents tumors assessed by location of interest. In TULNKID = "L01", the spleen is identified as a location of interest using computerized tomography (CT) scan. In TULNKID = "L04", the whole body is identified as a location of interest using positron emission tomography (PET) scan.
```

## GE2 — gemini

- KB 文件: `knowledge_base/chapters/ch04_general_assumptions.md`  diff 块: `@@ -1116 +1209 @@ Disease Milestones (defined in TM, recorded in SM) provide a way to anchor obser`
- 平台文件: `01_navigation_and_quick_reference.md`
- 旧文本 (v1.4):

```text
**Special use of RELMIDS for findings about a disease milestone:** When a disease milestone is an event or intervention, some data triggered by the disease milestone may be modeled as findings about the disease milestone (i.e., FAOBJ is the disease milestone). In such cases, RELMIDS should be used to describe the temporal relationship between the disease milestone and the subject of the question being asked in the finding, rather than as describing when the question was asked:
```

- 新文本 (kb-2026.11.28):

```text
When a disease milestone is an event or intervention, some data triggered by the disease milestone may be modeled as findings about the disease milestone (i.e., FAOBJ is the disease milestone). In such cases, RELMIDS should be used to describe the temporal relationship between the disease milestone and the subject of the question being asked in the finding, rather than as describing when the question was asked.
```

## GE3 — gemini

- KB 文件: `knowledge_base/domains/EX/examples.md`  diff 块: `@@ -286 +286 @@ The EC dataset shows administrations as collected.`
- 平台文件: `03_domains_examples.md`
- 旧文本 (v1.4):

```text
| 20 | 56789 | EC | 56789003 | 8 | BOTTLE 2 | Y | Y | 1 | TABLET, COATED | CAPSULE | QD | ORAL | TREATMENT 2 | 2002-07-11T07:30 | 2002-07-11T07:30 | 9 | 9 | 30 MINUTES PRIOR | -PT30M | STD BREAKFAST |
```

- 新文本 (kb-2026.11.28):

```text
| 20 | 56789 | EC | 56789003 | 8 | BOTTLE 2 | Y | Y | 1 | TABLET, COATED | TABLET, COATED | QD | ORAL | TREATMENT 2 | 2002-07-11T07:30 | 2002-07-11T07:30 | 9 | 9 | 30 MINUTES PRIOR | -PT30M | STD BREAKFAST |
```

## GE4 — gemini

- KB 文件: `knowledge_base/domains/TA/examples.md`  diff 块: `@@ -141,3 +176,3 @@ graph LR`
- 平台文件: `03_domains_examples.md`
- 旧文本 (v1.4):

```text
S -->|"P-5-10"| a1[Placebo] --> a2[Rest] --> a3[5 mg] --> a4[Rest] --> a5[10 mg] --> a6[Follow]
    S -->|"5-P-10"| b1[5 mg] --> b2[Rest] --> b3[Placebo] --> b4[Rest] --> b5[10 mg] --> b6[Follow]
    S -->|"5-10-P"| c1[5 mg] --> c2[Rest] --> c3[10 mg] --> c4[Rest] --> c5[Placebo] --> c6[Follow]
```

- 新文本 (kb-2026.11.28):

```text
S -->|"Randomization"| a1[Placebo] --> a2[Rest] --> a3[5 mg] --> a4[Rest] --> a5[10 mg] --> a6[Follow]
    S -->|"Randomization"| b1[5 mg] --> b2[Rest] --> b3[Placebo] --> b4[Rest] --> b5[10 mg] --> b6[Follow]
    S -->|"Randomization"| c1[5 mg] --> c2[Rest] --> c3[10 mg] --> c4[Rest] --> c5[Placebo] --> c6[Follow]
```

## GE5 — gemini

- KB 文件: `knowledge_base/domains/CP/examples.md`  diff 块: `@@ -93 +117 @@ CPTEST is used to identify named cell populations (i.e., those cell types assign`
- 平台文件: `03_domains_examples.md`
- 旧文本 (v1.4):

```text
**Row 6:** Shows the ratio of the proliferating monocyte subpopulation to the non-proliferating monocyte subpopulation.
```

- 新文本 (kb-2026.11.28):

```text
**Rows 7-9:** Show use of CPSBMRKS to further subset the named cell population in CPTEST into sublineages based on expression of additional markers CDxx and CDyy. In row 7, the total monocyte population, based on expression of CD14, is measured without any further subsetting. Rows 8 and 9 show that this monocyte population is further subdivided into two distinct sublineages, based on expression of CDxx and CDyy. Because those sublineages do not have established names, they are distinguished from one another using the CPSBMRKS variable. The value of "Monocytes" in the CPTEST variable for these rows is appended with the "Sub" suffix to "Monocytes Sub". The CPSBMRKS variable is used to indicate …(截断, 全文见 git diff)
```

## NO1 — notebooklm

- KB 文件: `knowledge_base/model/03_special_purpose_domains.md`  diff 块: `@@ -73 +83 @@ The Demographics domain includes a set of essential standard variables that desc`
- 平台文件: `31_model_obs_classes.md`
- 旧文本 (v1.4):

```text
**Structure:** One record per comment per subject (or per study)
```

- 新文本 (kb-2026.11.28):

```text
See the implementation guides for further guidance regarding use of additional identifier and timing variables.
```

## NO2 — notebooklm

- KB 文件: `knowledge_base/domains/CP/assumptions.md`  diff 块: `@@ -45,0 +46,4 @@ To facilitate these objectives and to enable accurate cross-study comparisons an`
- 平台文件: `19_fnd_morphology_bs_cp_cv.md`
- 旧文本 (v1.4):

```text
(无, 纯新增)
```

- 新文本 (kb-2026.11.28):

```text
## CP – Specification

cp.xpt, Cell Phenotype Findings — Findings. One record per test per specimen per timepoint per visit per subject, Tabulation.
```

## NO3 — notebooklm

- KB 文件: `knowledge_base/VARIABLE_INDEX.md`  diff 块: `@@ -1975,2 +1987,2 @@`
- 平台文件: `41_variable_index.md`
- 旧文本 (v1.4):

```text
| C71620 | 58 | AG.AGDOSU, BS.BSORRESU, BS.BSSTRESU, CM.CMDOSU, CP.CPORRESU, CP.CPSTRESU, CV.CVORRESU, CV.CVSTRESU, DA.DAORRESU, DA.DASTRESU, EC.ECDOSU, EC.ECPSTRGU, EG.EGORRESU, EG.EGSTRESU, EX.EXDOSU ... (共 58 个) |
| C74456 | 19 | AE.AELOC, BE.BELOC, CV.CVLOC, EC.ECLOC, EX.EXLOC, FA.FALOC, MB.MBLOC, MI.MILOC, MK.MKLOC, MS.MSLOC, NV.NVLOC, OE.OELOC, PE.PELOC, PR.PRLOC, RE.RELOC ... (共 19 个) |
```

- 新文本 (kb-2026.11.28):

```text
| C71620 | 58 | AG.AGDOSU, BS.BSORRESU, BS.BSSTRESU, CM.CMDOSU, CP.CPORRESU, CP.CPSTRESU, CV.CVORRESU, CV.CVSTRESU, DA.DAORRESU, DA.DASTRESU, EC.ECDOSU, EC.ECPSTRGU, EG.EGORRESU, EG.EGSTRESU, EX.EXDOSU, FA.FAORRESU, FA.FASTRESU, FT.FTORRESU, FT.FTSTRESU, GF.GFORRESU, GF.GFSTRESU, IS.ISORRESU, IS.ISSTRESU, LB.LBORRESU, LB.LBSTRESU, MB.MBORRESU, MB.MBSTRESU, MI.MIORRESU, MI.MISTRESU, MK.MKORRESU, MK.MKSTRESU, ML.MLDOSU, MS.MSCONCU, MS.MSORRESU, MS.MSSTRESU, NV.NVORRESU, NV.NVSTRESU, OE.OEORRESU, OE.OESTRESU, PE.PEORRESU, PR.PRDOSU, QS.QSORRESU, QS.QSSTRESU, RE.REORRESU, RE.RESTRESU, RP.RPORRESU, RP.RPSTRESU, RS.RSORRESU, RS.RSSTRESU, SC.SCORRESU, SC.SCSTRESU, SR.SRORRESU, SR.SRSTRESU, SU.SUDOS …(截断, 全文见 git diff)
```

## NO4 — notebooklm

- KB 文件: `knowledge_base/domains/TS/assumptions.md`  diff 块: `@@ -59 +69 @@ The proposal to include a null flavor variable to supplement the TSVAL variable`
- 平台文件: `25_td_meta_ti_ts_oi_di.md`
- 旧文本 (v1.4):

```text
The SDS Team also decided to specify the use of a null-flavor variable in the TS domain with SDTMIG v3.4 as a way of testing the use of null flavors before extending their use to subject data. As the title of ISO 21090 suggests, that standard was developed for use with healthcare data; it is expected that it will eventually be used more widely. CDISC already uses this data-type standard (see BRIDG; https://www.cdisc.org/standards/). The null flavor, in particular, is a solution to the widespread problem of needing or wanting to convey information that will help a recipient understand why a value is null. Although null flavors could certainly be eventually used for this purpose in other cases …(截断, 全文见 git diff)
```

- 新文本 (kb-2026.11.28):

```text
The SDS Team also decided to specify the use of a null-flavor variable in the TS domain with SDTMIG v3.4 as a way of testing the use of such a variable in a limited setting. As the title of ISO 21090 suggests, that standard was developed for use with healthcare data; it is expected that it will eventually see wide use in the clinical data from which clinical trial data are derived. CDISC already uses this data-type standard (see BRIDG; https://www.cdisc.org/standards/). The null flavor, in particular, is a solution to the widespread problem of needing or wanting to convey information that will help in the interpretation of a missing value. Although null flavors could certainly be eventually  …(截断, 全文见 git diff)
```

## NO5 — notebooklm

- KB 文件: `knowledge_base/domains/DS/examples.md`  diff 块: `@@ -383,5 +383,5 @@ The SE dataset records the elements this subject experienced.`
- 平台文件: `09_ev_disposition_ds_dv_ce.md`
- 旧文本 (v1.4):

```text
| 1 | DS10 | SE | 101 | 1 | SCRN | 2015-01-21 | 2015-02-01 | 0 | | SCREENING |
| 2 | DS10 | SE | 101 | 2 | ABC | 2015-02-01 | 2015-03-01 | 1 | | TREATMENT |
| 3 | DS10 | SE | 101 | 3 | ABC | 2015-03-01 | 2015-03-29 | 2 | | TREATMENT |
| 4 | DS10 | SE | 101 | 4 | AB | 2015-03-29 | 2015-04-26 | 6 | | TREATMENT |
| 5 | DS10 | SE | 101 | 5 | FU | 2015-04-26 | 2015-09-19 | 8 | | FOLLOW-UP |
```

- 新文本 (kb-2026.11.28):

```text
| 1 | DS10 | SE | 101 | 1 | SCRN | 2015-01-21 | 2015-02-01 | | 0 | SCREENING |
| 2 | DS10 | SE | 101 | 2 | ABC | 2015-02-01 | 2015-03-01 | | 1 | TREATMENT |
| 3 | DS10 | SE | 101 | 3 | ABC | 2015-03-01 | 2015-03-29 | | 2 | TREATMENT |
| 4 | DS10 | SE | 101 | 4 | AB | 2015-03-29 | 2015-04-26 | | 6 | TREATMENT |
| 5 | DS10 | SE | 101 | 5 | FU | 2015-04-26 | 2015-09-19 | | 8 | FOLLOW-UP |
```

## NO6 — notebooklm

- KB 文件: `knowledge_base/domains/TV/examples.md`  diff 块: `@@ -23,2 +43,2 @@ graph TD`
- 平台文件: `23_td_arms_ta_tv.md`
- 旧文本 (v1.4):

```text
V4(("V4")) -.->|"1 wk after<br/>Treatment start"| TE
    V5(("V5")) -.->|"2 wk after<br/>Treatment start"| TE
```

- 新文本 (kb-2026.11.28):

```text
V4(("4")) -.->|"1 wk after<br/>Treatment start"| TE
    V5(("5")) -.->|"2 wk after<br/>Treatment start"| TE
```

## CL1 — claude

- KB 文件: `knowledge_base/domains/CP/spec.md`  diff 块: `@@ -563,0 +564,4 @@`
- 平台文件: `05_mega_spec.md`
- 旧文本 (v1.4):

```text
(无, 纯新增)
```

- 新文本 (kb-2026.11.28):

```text
> ¹In this column, an asterisk (*) indicates that the variable may be subject to controlled terminology. CDISC/NCI codelist values are enclosed in parentheses.

> KB note (not in SDTMIG): C-codes after the parenthesised codelist names are NCI codelist codes added by this KB (CDISC CT).
```

## CL2 — claude

- KB 文件: `knowledge_base/VARIABLE_INDEX.md`  diff 块: `@@ -10,3 +10,3 @@`
- 平台文件: `04_variable_index.md`
- 旧文本 (v1.4):

```text
- **通用变量**（出现在 2+ 个域）：表头标注出现域数，域列表用逗号分隔
- **领域专属变量**（仅 1 个域）：按域分组，直接标注所属域
- **CT 交叉引用**：按 CDISC Controlled Terminology Code 分组，列出所有引用该 CT 的变量
```

- 新文本 (kb-2026.11.28):

```text
- **Common variables** (present in 2+ domains): the table lists the domain count and a comma-separated domain list.
- **Domain-specific variables** (present in exactly 1 domain): grouped by domain.
- **CT cross-reference**: grouped by CDISC Controlled Terminology code, listing every variable that references it.
```

## CL3 — claude

- KB 文件: `knowledge_base/domains/SE/assumptions.md`  diff 块: `@@ -7 +7 @@ A special-purpose domain that contains the actual order of elements followed by`
- 平台文件: `06_assumptions.md`
- 旧文本 (v1.4):

```text
The Subject Elements dataset consolidates information about the timing of each subject's progress through the study elements of the trial.
```

- 新文本 (kb-2026.11.28):

```text
The Subject Elements dataset consolidates information about the timing of each subject’s progress through the epochs and elements of the trial.
```

## CL4 — claude

- KB 文件: `knowledge_base/domains/MB/examples.md`  diff 块: `@@ -377,0 +154,77 @@ Findings data captured about the specimen during collection, preparation, and ha`
- 平台文件: `09_examples_data_high.md`
- 旧文本 (v1.4):

```text
(无, 纯新增)
```

- 新文本 (kb-2026.11.28):

```text
The RELSPEC table shows the relationship of the parent sample to its aliquots. The LEVEL variable indicates that the sample has been subsampled. The original parent sample is always LEVEL="1". An aliquot of the sample would be LEVEL="2". If the aliquot was further split, that subsample would be LEVEL="3".

- Row 1: Shows the original collected (parent) sample. The PARENT variable is left blank to indicate that this is the highest level sample.

- Rows 2-6: Show the relationship of each aliquot in the BE domain to the parent sample. PARENT is populated with the REFID value of the parent sample, indicating that the sample with REFID="100" is the parent of these samples. LEVEL="2" indicates tha …(截断, 全文见 git diff)
```

## CL5 — claude

- KB 文件: `knowledge_base/model/02_observation_classes.md`  diff 块: `@@ -9 +9 @@ The majority of observations collected during a study can be divided among 3 gen`
- 平台文件: `03_model.md`
- 旧文本 (v1.4):

```text
Domains based on the general observation classes share a set of common identifier and timing variables (see Section 3.1.4, Identifiers for All Classes, and Section 3.1.5, Timing Variables for All Classes). As a general rule, any valid identifier or timing variable is permissible for use in any dataset based on a general observation class.
```

- 新文本 (kb-2026.11.28):

```text
SDTM datasets that represent data about study subjects are of 2 types: general observation class datasets and special-purpose datasets. General observation class domains conform to general structures for 1 of 3 classes: findings, events, and interventions. The data for a study would generally include multiple domains in each general observation class. In contrast to general observation class models on which individual domains can be based, special-purpose domains are specified completely.
```

## CL6 — claude

- KB 文件: `knowledge_base/domains/TA/examples.md`  diff 块: `@@ -134 +165,3 @@ A trial design matrix is a table with a row for each arm in the trial and a colu`
- 平台文件: `10_examples_data_others.md`
- 旧文本 (v1.4):

```text
A crossover trial comparing 3 treatments (Placebo, 5 mg, 10 mg) with 7 epochs: Screening, 3 Treatment Epochs with 3 Rest (washout) Epochs between them, and a Follow-up Epoch. Each arm represents a different order of treatments.
```

- 新文本 (kb-2026.11.28):

```text
> KB note (not in SDTMIG): Each arm represents a different order of treatments.

The following diagram for a crossover trial does not use the crossing slanted lines sometimes used to represent crossover trials, because the order of the blocks is sufficient to represent the design of the trial. Slanted lines are used only to represent the branch point at randomization, when a subject is assigned to a sequence of treatments. As in most crossover trials, the arms are distinguished by the order of treatments, with the same treatments present in each arm. Note that even though all 3 arms of this trial end with the same block (i.e., the block for the follow-up element), the diagram does not show t …(截断, 全文见 git diff)
```

## GE6 — gemini (手写 04 事实核对)

- 平台文件: `04_business_scenarios_and_cross_domain.md` §1.24b「PC 浓度与 PP 参数的 RELREC 关联 (§6.3.5.9.3)」
- 核对: 该节关于 Method A–D 与 IDVAR 的表述, 是否与当前 KB `knowledge_base/domains/PC/examples.md` §6.3.5.9.3 一致。


# 11_fnd_lab_lb

> **NotebookLM Source Metadata** (由 merge_sources.py 生成, 供 NotebookLM 索引 + citation 反查)
>
> - **Bucket ID**: `11`
> - **Concept**: Findings: LB (lab, 单独 slot)
> - **Merged files**: 3
> - **Words**: 8,658
> - **Chars**: 51,691
> - **Sources**:
>   - `domains/LB/spec.md`
>   - `domains/LB/assumptions.md`
>   - `domains/LB/examples.md`

---
## Source: `domains/LB/spec.md`

# LB — Laboratory Test Results

> Class: Findings | Structure: One record per lab test per time point per visit per subject

### STUDYID
- **Order:** 1
- **Label:** Study Identifier
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Identifier
- **Core:** Req
- **CDISC Notes:** Unique identifier for a study.

### DOMAIN
- **Order:** 2
- **Label:** Domain Abbreviation
- **Type:** Char
- **Controlled Terms:** LB
- **Role:** Identifier
- **Core:** Req
- **CDISC Notes:** Two-character abbreviation for the domain.

### USUBJID
- **Order:** 3
- **Label:** Unique Subject Identifier
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Identifier
- **Core:** Req
- **CDISC Notes:** Identifier used to uniquely identify a subject across all studies for all applications or submissions involving the product.

### LBSEQ
- **Order:** 4
- **Label:** Sequence Number
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Identifier
- **Core:** Req
- **CDISC Notes:** Sequence number given to ensure uniqueness of subject records within a domain. May be any valid number.

### LBGRPID
- **Order:** 5
- **Label:** Group ID
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Identifier
- **Core:** Perm
- **CDISC Notes:** Used to tie together a block of related records in a single domain for a subject.

### LBREFID
- **Order:** 6
- **Label:** Specimen ID
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Identifier
- **Core:** Perm
- **CDISC Notes:** Internal or external specimen identifier. Example: specimen ID.

### LBSPID
- **Order:** 7
- **Label:** Sponsor-Defined Identifier
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Identifier
- **Core:** Perm
- **CDISC Notes:** Sponsor-defined reference number. May be preprinted on the CRF as an explicit line identifier or defined in the sponsor's operational database. Example: Line number on the Lab page.

### LBTESTCD
- **Order:** 8
- **Label:** Lab Test or Examination Short Name
- **Type:** Char
- **Controlled Terms:** (LBTESTCD) C65047
- **Role:** Topic
- **Core:** Req
- **CDISC Notes:** Short name of the measurement, test, or examination described in LBTEST. It can be used as a column name when converting a dataset from a vertical to a horizontal format. The value in LBTESTCD cannot be longer than 8 characters, nor can it start with a number (e.g., "1TEST" is not valid). LBTESTCD cannot contain characters other than letters, numbers, or underscores. Examples: "ALT", "LDH".

### LBTEST
- **Order:** 9
- **Label:** Lab Test or Examination Name
- **Type:** Char
- **Controlled Terms:** (LBTEST) C67154
- **Role:** Synonym Qualifier
- **Core:** Req
- **CDISC Notes:** Verbatim name of the test or examination used to obtain the measurement or finding. Note: Any test normally performed by a clinical laboratory is considered a lab test. The value in LBTEST cannot be longer than 40 characters. Examples: "Alanine Aminotransferase", "Lactate Dehydrogenase".

### LBTSTCND
- **Order:** 10
- **Label:** Test Condition
- **Type:** Char
- **Controlled Terms:** (TESTCOND) C181175
- **Role:** Variable Qualifier
- **Core:** Perm
- **CDISC Notes:** Identifies any planned condition imposed by the assay system on the specimen at the time the test is performed.

### LBBDAGNT
- **Order:** 11
- **Label:** Binding Agent
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Perm
- **CDISC Notes:** The textual description of the agent that is binding to the entity in the LBTEST variable. The LBBDAGNT variable is used to indicate that there is a binding relationship between the entities in the LBTEST and LBBDAGNT variables, regardless of direction.  LBBDAGNT is not a method qualifier. It should only be used when the actual interest of the measurement is the binding interaction between the 2 entities in LBTEST and LBBDAGNT. In other words, the combination of LBTEST and LBBDAGNT should describe the thing, the entity, or the analyte being measured, without the need for additional variables.  The binding agent may be (but is not limited to) a test article, a portion of the test article, a related compound, or an endogenous molecule.

### LBTSTOPO
- **Order:** 12
- **Label:** Test Operational Objective
- **Type:** Char
- **Controlled Terms:** (TSTOPOBJ) C181170
- **Role:** Variable Qualifier
- **Core:** Perm
- **CDISC Notes:** Text description of the high-level purpose of the test at the operational level.

### LBCAT
- **Order:** 13
- **Label:** Category for Lab Test
- **Type:** Char
- **Controlled Terms:** *
- **Role:** Grouping Qualifier
- **Core:** Exp
- **CDISC Notes:** Used to define a category of related records across subjects. Examples: "HEMATOLOGY", "URINALYSIS", "CHEMISTRY".

### LBSCAT
- **Order:** 14
- **Label:** Subcategory for Lab Test
- **Type:** Char
- **Controlled Terms:** *
- **Role:** Grouping Qualifier
- **Core:** Perm
- **CDISC Notes:** A further categorization of a test category. Examples: "DIFFERENTIAL", "COAGULATION", "LIVER FUNCTION", "ELECTROLYTES".

### LBORRES
- **Order:** 15
- **Label:** Result or Finding in Original Units
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Result Qualifier
- **Core:** Exp
- **CDISC Notes:** Result of the measurement or finding as originally received or collected.

### LBORRESU
- **Order:** 16
- **Label:** Original Units
- **Type:** Char
- **Controlled Terms:** (UNIT) C71620
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Original units in which the data were collected. The unit for LBORRES. Example: "g/L".

### LBRESSCL
- **Order:** 17
- **Label:** Result Scale
- **Type:** Char
- **Controlled Terms:** (RSLSCLRS) C177910
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Classifies the scale of the original result value; for example, whether the result is ordinal, nominal, quantitative, or narrative.

### LBRESTYP
- **Order:** 18
- **Label:** Result Type
- **Type:** Char
- **Controlled Terms:** (RESTYPRS) C179588
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Classifies the kind of result (i.e., property type) originally reported for the test. Examples include substance concentration, proportion, mass rate, and arbitrary concentration.

### LBCOLSRT
- **Order:** 19
- **Label:** Collected Summary Result Type
- **Type:** Char
- **Controlled Terms:** (COLSTYP) C177908
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Used to indicate the type of collected summary result. This includes source summary results collected on a CRF or provided by an external vendor (e.g., central lab). If the summary result is derived by the sponsor using individual source data records from SDTM, the derived summary result is represented in ADaM. If the summary result is produced and reported by the lab, the collected summary result is represented in SDTM.

### LBORNRLO
- **Order:** 20
- **Label:** Reference Range Lower Limit in Orig Unit
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Lower end of reference range for continuous measurement in original units. Should be populated only for continuous results.

### LBORNRHI
- **Order:** 21
- **Label:** Reference Range Upper Limit in Orig Unit
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Upper end of reference range for continuous measurement in original units. Should be populated only for continuous results.

### LBLLOD
- **Order:** 22
- **Label:** Lower Limit of Detection
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Perm
- **CDISC Notes:** The lowest threshold (as originally received or collected) for reliably detecting the presence or absence of substance measured by a specific test. The value for the field will be as described in documentation from the instrument or lab vendor.

### LBSTRESC
- **Order:** 23
- **Label:** Character Result/Finding in Std Format
- **Type:** Char
- **Controlled Terms:** (LBSTRESC) C102580
- **Role:** Result Qualifier
- **Core:** Exp
- **CDISC Notes:** Contains the result value for all findings, copied or derived from LBORRES in a standard format or standard units. LBSTRESC should store all results or findings in character format; if results are numeric, they should also be stored in numeric format in LBSTRESN. For example, if a test has results "NONE", "NEG", and "NEGATIVE" in LBORRES and these results effectively have the same meaning, they could be represented in standard format in LBSTRESC as "NEGATIVE". For other examples, see Original and Standardized Results.

### LBSTRESN
- **Order:** 24
- **Label:** Numeric Result/Finding in Standard Units
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Result Qualifier
- **Core:** Exp
- **CDISC Notes:** Used for continuous or numeric results or findings in standard format; copied in numeric format from LBSTRESC. LBSTRESN should store all numeric test results or findings.

### LBSTRESU
- **Order:** 25
- **Label:** Standard Units
- **Type:** Char
- **Controlled Terms:** (UNIT) C71620
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Standardized unit used for LBSTRESC or LBSTRESN.

### LBSTNRLO
- **Order:** 26
- **Label:** Reference Range Lower Limit-Std Units
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Lower end of reference range for continuous measurements for LBSTRESC/LBSTRESN in standardized units. Should be populated only for continuous results.

### LBSTNRHI
- **Order:** 27
- **Label:** Reference Range Upper Limit-Std Units
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Upper end of reference range for continuous measurements in standardized units. Should be populated only for continuous results.

### LBSTNRC
- **Order:** 28
- **Label:** Reference Range for Char Rslt-Std Units
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Variable Qualifier
- **Core:** Perm
- **CDISC Notes:** For normal range values that are character in ordinal scale or if categorical ranges were supplied. Examples: "-1 to +1", "NEGATIVE TO TRACE".

### LBNRIND
- **Order:** 29
- **Label:** Reference Range Indicator
- **Type:** Char
- **Controlled Terms:** (NRIND) C78736
- **Role:** Variable Qualifier
- **Core:** Exp
- **CDISC Notes:** Indicates where the value falls with respect to reference range defined by LBORNRLO and LBORNRHI, LBSTNRLO and LBSTNRHI, or by LBSTNRC. Examples: "NORMAL", "ABNORMAL", "HIGH", "LOW". Sponsors should specify in the study metadata (Comments column in the Define-XML document) whether LBNRIND refers to the original or standard reference ranges and results. LBNRIND is not used to indicate clinical significance.

### LBSTAT
- **Order:** 30
- **Label:** Completion Status
- **Type:** Char
- **Controlled Terms:** (ND) C66789
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Used to indicate exam not done. Should be null if a result exists in LBORRES.

### LBREASND
- **Order:** 31
- **Label:** Reason Test Not Done
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Describes why a measurement or test was not performed. Examples: "BROKEN EQUIPMENT", "SUBJECT REFUSED", or "SPECIMEN LOST". Used in conjunction with LBSTAT when value is "NOT DONE".

### LBNAM
- **Order:** 32
- **Label:** Vendor Name
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** The name or identifier of the laboratory that performed the test.

### LBLOINC
- **Order:** 33
- **Label:** LOINC Code
- **Type:** Char
- **Controlled Terms:** LOINC
- **Role:** Synonym Qualifier
- **Core:** Perm
- **CDISC Notes:** Code for the lab test from the LOINC code system. The sponsor is expected to provide the dictionary name and version used to map the terms utilizing the Define-XML external codelist attributes.

### LBSPEC
- **Order:** 34
- **Label:** Specimen Type
- **Type:** Char
- **Controlled Terms:** (SPECTYPE) C78734
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Defines the type of specimen used for a measurement. Examples: "SERUM", "PLASMA", "URINE".

### LBSPCCND
- **Order:** 35
- **Label:** Specimen Condition
- **Type:** Char
- **Controlled Terms:** (SPECCOND) C78733
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** The physical state or quality of a sample for an assessment. Examples: "HEMOLYZED", "ICTERIC", "LIPEMIC".

### LBSPCUFL
- **Order:** 36
- **Label:** Specimen Usability for the Test
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Describes the usability of the specimen for the test. The value will be "N" if the specimen is not usable, and null if the specimen is usable.

### LBMETHOD
- **Order:** 37
- **Label:** Method of Test or Examination
- **Type:** Char
- **Controlled Terms:** (METHOD) C85492
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Method of the test or examination. Examples: "EIA" (enzyme immunoassay), "ELECTROPHORESIS", "DIPSTICK".

### LBANMETH
- **Order:** 38
- **Label:** Analysis Method
- **Type:** Char
- **Controlled Terms:** (LBANMET) C160922
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Analysis method applied to obtain a summarized result. Analysis method describes the method of secondary processing applied to a complex observation result (e.g., a calculation used to measure eGFR).

### LBTMTHSN
- **Order:** 39
- **Label:** Test Method Sensitivity
- **Type:** Char
- **Controlled Terms:** (TSTMTHSN) C179589
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** The sensitivity of the test methodology with respect to observation, detection, or quantification.

### LBLOBXFL
- **Order:** 40
- **Label:** Last Observation Before Exposure Flag
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Record Qualifier
- **Core:** Exp
- **CDISC Notes:** Operationally derived indicator used to identify the last non-missing value prior to RFXSTDTC. The value should be "Y" or null.

### LBBLFL
- **Order:** 41
- **Label:** Baseline Flag
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Indicator used to identify a baseline value. Should be "Y" or null. Note that LBBLFL is retained for backward compatibility. The authoritative baseline for statistical analysis is in an ADaM dataset.

### LBFAST
- **Order:** 42
- **Label:** Fasting Status
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Indicator used to identify fasting status. Examples: "Y", "N".

### LBDRVFL
- **Order:** 43
- **Label:** Derived Flag
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Used to indicate a derived record. The value should be "Y" or null. Records that represent the average of other records, or do not come from the CRF, or are not as originally received or collected are examples of records that might be derived for the submission datasets. If LBDRVFL="Y", then LBORRES may be null, with LBSTRESC and (if numeric) LBSTRESN having the derived value.

### LBTOX
- **Order:** 44
- **Label:** Toxicity
- **Type:** Char
- **Controlled Terms:** *
- **Role:** Variable Qualifier
- **Core:** Perm
- **CDISC Notes:** Description of toxicity quantified by LBTOXGR. The sponsor is expected to provide the name of the scale and version used to map the terms, utilizing the external codelist element in the Define-XML document.

### LBTOXGR
- **Order:** 45
- **Label:** Standard Toxicity Grade
- **Type:** Char
- **Controlled Terms:** *
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Records toxicity grade value using a standard toxicity scale (e.g., the NCI CTCAE). If value is from a numeric scale, represent only the number (e.g., "2" not "Grade 2"). The sponsor is expected to provide the name of the scale and version used to map the terms, utilizing the external codelist element in the Define-XML document.

### LBCLSIG
- **Order:** 46
- **Label:** Clinically Significant, Collected
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Record Qualifier
- **Core:** Perm
- **CDISC Notes:** Used to indicate whether a collected observation is clinically significant based on judgment.

### VISITNUM
- **Order:** 47
- **Label:** Visit Number
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Exp
- **CDISC Notes:** Clinical encounter number. Numeric version of VISIT, used for sorting.

### VISIT
- **Order:** 48
- **Label:** Visit Name
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Protocol-defined description of clinical encounter. May be used in addition to VISITNUM and/or VISITDY.

### VISITDY
- **Order:** 49
- **Label:** Planned Study Day of Visit
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Planned study day of the visit based upon RFSTDTC in Demographics.

### TAETORD
- **Order:** 50
- **Label:** Planned Order of Element within Arm
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Number that gives the planned order of the element within the arm.

### EPOCH
- **Order:** 51
- **Label:** Epoch
- **Type:** Char
- **Controlled Terms:** (EPOCH) C99079
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Epoch associated with the start date/time of the observation, or the date/time of collection if start date/time is not collected.

### LBDTC
- **Order:** 52
- **Label:** Date/Time of Specimen Collection
- **Type:** Char
- **Controlled Terms:** ISO 8601 datetime or interval
- **Role:** Timing
- **Core:** Exp
- **CDISC Notes:** Date/time of specimen collection represented in ISO 8601 character format.

### LBENDTC
- **Order:** 53
- **Label:** End Date/Time of Specimen Collection
- **Type:** Char
- **Controlled Terms:** ISO 8601 datetime or interval
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** End date/time of specimen collection represented in ISO 8601 character format.

### LBDY
- **Order:** 54
- **Label:** Study Day of Specimen Collection
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Study day of specimen collection, measured as integer days. Algorithm for calculations must be relative to the sponsor-defined RFSTDTC variable in Demographics. This formula should be consistent across the submission.

### LBENDY
- **Order:** 55
- **Label:** Study Day of End of Observation
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Actual study day of end of observation expressed in integer days relative to the sponsor-defined RFSTDTC in Demographics.

### LBTPT
- **Order:** 56
- **Label:** Planned Time Point Name
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Text description of time when specimen should be taken. This may be represented as an elapsed time relative to a fixed reference point, such as time of last dose. See LBTPTNUM and LBTPTREF. Examples: "Start", "5 min post".

### LBTPTNUM
- **Order:** 57
- **Label:** Planned Time Point Number
- **Type:** Num
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Numerical version of LBTPT to aid in sorting.

### LBELTM
- **Order:** 58
- **Label:** Planned Elapsed Time from Time Point Ref
- **Type:** Char
- **Controlled Terms:** ISO 8601 duration
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Planned elapsed time (in ISO 8601) relative to a planned fixed reference (LBTPTREF). This variable is useful where there are repetitive measures. Not a clock time or a date/time variable. Represented as ISO 8601 duration. Examples: "-PT15M" to represent the period of 15 minutes prior to the reference point indicated by LBTPTREF, "PT8H" to represent the period of 8 hours after the reference point indicated by LBTPTREF.

### LBTPTREF
- **Order:** 59
- **Label:** Time Point Reference
- **Type:** Char
- **Controlled Terms:** 
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Name of the fixed reference point referred to by LBELTM, LBTPTNUM, and LBTPT. Examples: "PREVIOUS DOSE", "PREVIOUS MEAL".

### LBRFTDTC
- **Order:** 60
- **Label:** Date/Time of Reference Time Point
- **Type:** Char
- **Controlled Terms:** ISO 8601 datetime or interval
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Date/time of the reference time point, LBTPTREF.

### LBPTFL
- **Order:** 61
- **Label:** Point in Time Flag
- **Type:** Char
- **Controlled Terms:** (NY) C66742
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** An indication that the specimen was collected at a single point in time. The value is "Y" or null. The intent of this variable in the LB domain is to aid mapping to LOINC codes in the dataset, when LOINC part "Time Aspect" = "Pt".

### LBPDUR
- **Order:** 62
- **Label:** Planned Duration
- **Type:** Char
- **Controlled Terms:** ISO 8601 duration
- **Role:** Timing
- **Core:** Perm
- **CDISC Notes:** Planned duration of specimen collection. If LBPTFL is "Y" then LBPDUR is null.
---

> ¹In this column, an asterisk (*) indicates that the variable may be subject to controlled terminology. CDISC/NCI codelist values are enclosed in parentheses.

> KB note (not in SDTMIG): C-codes after the parenthesised codelist names are NCI codelist codes added by this KB (CDISC CT).

## Cross References

### Controlled Terminology
- [Laboratory Test Standard Character Result (C102580)](../../terminology/core/lb_part4.md) — LBSTRESC
- [Laboratory Analytical Method Calculation Formula (C160922)](../../terminology/core/lb_part1.md) — LBANMETH
- [Collected Summarized Value Type Response (C177908)](../../terminology/core/general_part2.md) — LBCOLSRT
- [Result Scale Response (C177910)](../../terminology/core/general_part4.md) — LBRESSCL
- [Result Type Response (C179588)](../../terminology/core/general_part4.md) — LBRESTYP
- [Test Method Sensitivity (C179589)](../../terminology/core/lb_part4.md) — LBTMTHSN
- [Test Operational Objective (C181170)](../../terminology/core/general_part4.md) — LBTSTOPO
- [Test Condition Response (C181175)](../../terminology/core/general_part4.md) — LBTSTCND
- [Laboratory Test Code (C65047)](../../terminology/core/lb_part2.md) — LBTESTCD
- [No Yes Response (C66742)](../../terminology/core/general_part4.md) — LBSPCUFL, LBLOBXFL, LBBLFL, LBFAST, LBDRVFL, LBCLSIG, LBPTFL
- [Not Done (C66789)](../../terminology/core/general_part4.md) — LBSTAT
- [Laboratory Test Name (C67154)](../../terminology/core/lb_part3.md) — LBTEST
- [Unit (C71620)](../../terminology/core/general_part5.md) — LBORRESU, LBSTRESU
- [Specimen Condition (C78733)](../../terminology/core/general_part4.md) — LBSPCCND
- [Specimen Type (C78734)](../../terminology/core/general_part4.md) — LBSPEC
- [Reference Range Indicator (C78736)](../../terminology/core/general_part4.md) — LBNRIND
- [Method (C85492)](../../terminology/core/general_part3.md) — LBMETHOD
- [Epoch (C99079)](../../terminology/core/general_part2.md) — EPOCH

### Related Domains
- **Same class (Findings):** BS, CP, CV, DA, DD, EG, FT, GF, IE, IS, MB, MI, MK, MS, NV, OE, PC, PE, PP, QS, RE, RP, RS, SC, SS, TR, TU, UR, VS
- **Specimen:** [BS](../BS/) — laboratory specimen data
- **Specimen Relationship:** [RELSPEC](../RELSPEC/) — specimen hierarchy

### General References
- [General Assumptions (Ch4)](../../chapters/ch04_general_assumptions.md) — variable naming, coding, timing rules
- [Variable Index](../../VARIABLE_INDEX.md) — reverse lookup by variable name

### Model Definition
- [Findings class definition](../../model/02_observation_classes.md)

## Source: `domains/LB/assumptions.md`

# LB — Assumptions

## §6.3.5 Specimen-based Findings Domains

Individual domains (e.g., IS, LB, MB) for laboratory measurements, tests, or examinations performed on collected biological specimens (e.g., blood, urine, tumor tissue) are grouped together in this section. This grouping is not meant to imply that there is a single laboratory domain for all test methodologies. Additional laboratory domains are expected to be added in future versions.

## §6.3.5.1 Generic Specimen-based Lab Findings Domain Specification

This section describes variables commonly used in specimen-based laboratory domains (e.g., IS, LB, MB/MS, MI, PC/PP).

- The SDTMIG includes several domains for representing clinical pathology laboratory measurements, tests, and examinations supporting safety and/or efficacy analyses. Each domain is defined to group measures of a common topic (e.g., microbiology susceptibility, microscopic findings, pharmacokinetic concentrations).
- In the generic lab domain specification table that follows, "--" is used as a placeholder. In each individual laboratory findings domain specification, it is replaced by the appropriate domain code.
- The variables in the generic domain specification table include required, expected, and permissible variables typically used across specimen-based laboratory findings domains to uniquely describe a measurement, test, or examination of a biological specimen.
  - Individual domains include additional variables with specific Controlled Terminology codelists and domain-specific Core values.
  - The Findings general observation class includes additional permissible variables that may be added when representing specimen-based laboratory findings.
  - Permissible identifier and timing variables may be added to represent details (e.g., identifiers to describe related records, planned time points, actual timing).

**--.xpt, Generic Specimen-Based Laboratory Findings — Findings, Version 1.0. One record per finding per visit per subject, Tabulation.**

| Variable Name | Variable Label | Type | Controlled Terms, Codelist or Format¹ | Role | CDISC Notes | Core |
|--------------|----------------|------|---------------------------------------|------|-------------|------|
| STUDYID | Study Identifier | Char | | Identifier | Unique identifier for a study. | Req |
| DOMAIN | Domain Abbreviation | Char | -- | Identifier | Two-character abbreviation for the domain. | Req |
| USUBJID | Unique Subject Identifier | Char | | Identifier | Identifier used to uniquely identify a subject across all studies for all applications or submissions involving the product. | Req |
| --SEQ | Sequence Number | Num | | Identifier | Sequence number to ensure uniqueness of records within a dataset for a subject. May be any valid number (including decimals) and does not have to start at 1. | Req |
| --GRPID | Group ID | Char | | Identifier | Optional group identifier, used to link together a block of related records within a subject in a domain. | Perm |
| --REFID | Reference ID | Char | | Identifier | Optional internal or external identifier (e.g., lab specimen ID). | Perm |
| --TESTCD | Short Name of Measurement, Test or Exam | Char | * | Topic | Short character value for --TEST used as a column name when converting a dataset from a vertical format to a horizontal format. The short value can be up to 8 characters. Subject to domain-specific test code controlled terminology. | Req |
| --TEST | Name of Measurement, Test or Exam | Char | * | Synonym Qualifier | Long name for --TESTCD. Subject to domain-specific test code controlled terminology. | Req |
| --CAT | Category | Char | * | Grouping Qualifier | Used to define a category of topic-variable values. | Perm |
| --SCAT | Subcategory | Char | * | Grouping Qualifier | Used to define a further categorization of --CAT values. | Perm |
| --ORRES | Result or Finding in Original Units | Char | | Result Qualifier | Result of the measurement or finding as originally received or collected. | Exp |
| --ORRESU | Original Units | Char | * | Variable Qualifier | Unit for --ORRES and --ORREF. Subject to domain-specific test code controlled terminology. | Perm |
| --LLOD | Lower Limit of Detection | Char | | Variable Qualifier | The lowest threshold (as originally received or collected) for reliably detecting the presence or absence of substance measured by a specific test. The value for the field will be as described in documentation from the instrument or lab vendor. | Perm |
| --STRESC | Result or Finding in Standard Format | Char | | Result Qualifier | Contains the result value for all findings copied or derived from --ORRES, in a standard format or in standard units. --STRESC should store all results or findings in character format; if results are numeric, they should also be stored in numeric format in --STRESN. | Exp |
| --STRESN | Numeric Result/Finding in Standard Units | Num | | Result Qualifier | Used for continuous or numeric results or findings in standard format; copied in numeric format from --STRESC. --STRESN should store all numeric test results or findings. | Perm |
| --STRESU | Standard Units | Char | * | Variable Qualifier | Standardized units used for --STRESC, --STRESN, --STREFC, and --STREFN. Subject to domain-specific test code controlled terminology. | Perm |
| --STAT | Completion Status | Char | * | Record Qualifier | Used to indicate that a question was not asked or a test was not done, or a test was attempted but did not generate a result. Should be null or have a value of "NOT DONE". | Perm |
| --REASND | Reason Not Done | Char | | Record Qualifier | Reason not done. Used in conjunction with --STAT when value is "NOT DONE". | Perm |
| --NAM | Laboratory/Vendor Name | Char | * | Record Qualifier | Name or identifier of the vendor (e.g., laboratory) that provided the test results. | Perm |
| --SPEC | Specimen Material Type | Char | * | Record Qualifier | Defines the type of specimen used for a measurement. Subject to domain-specific test code controlled terminology. | Perm |
| --METHOD | Method of Test or Examination | Char | * | Record Qualifier | Method of the test or examination. Subject to domain-specific test code controlled terminology. | Perm |
| --LOBXFL | Last Observation Before Exposure Flag | Char | * | Record Qualifier | Operationally derived indicator used to identify the last non-missing value prior to RFXSTDTC. The value should be "Y" or null. | Perm |
| --LLOQ | Lower Limit of Quantitation | Num | | Variable Qualifier | Indicates the lower limit of quantitation for an assay. Units will be those used for --STRESU. | Perm |
| --ULOQ | Upper Limit of Quantitation | Num | | Variable Qualifier | Indicates the upper limit of quantitation for an assay. Units will be those used for --STRESU. | Perm |
| VISITNUM | Visit Number | Num | | Timing | Clinical encounter number. Numeric version of VISIT, used for sorting. | Perm |
| VISIT | Visit Name | Char | | Timing | Protocol-defined description of clinical encounter. May be used in addition to VISITNUM and/or VISITDY. | Perm |
| VISITDY | Planned Study Day of Visit | Num | | Timing | Planned study day of the visit based upon RFSTDTC in Demographics. | Perm |
| --DTC | Date/Time of Collection | Char | ISO 8601 datetime or interval | Timing | Collection date and time of an observation. | Perm |
| --DY | Study Day of Collection | Num | | Timing | Study day of the collection, in integer days. The algorithm for calculations must be relative to the sponsor-defined RFSTDTC variable in the Demographics (DM) domain. | Perm |

> ¹In this column, an asterisk (*) indicates that the variable may be subject to controlled terminology. CDISC/NCI codelist values are enclosed in parentheses.

## LB – Description/Overview

A findings domain that contains laboratory test data such as hematology, clinical chemistry and urinalysis. This domain does not include microbiology or pharmacokinetic data, which are stored in separate domains.

## LB – Specification

lb.xpt, Laboratory Test Results — Findings. One record per lab test per time point per visit per subject, Tabulation.

## LB – Assumptions

1. This domain captures laboratory data collected on the CRF or received from a central provider or vendor.

2. For lab tests that do not have continuous numeric results (e.g., urine protein as measured by dipstick, descriptive tests such as urine color), LBSTNRC could be populated either with normal range values that are a range of character values for an ordinal scale (e.g., “NEGATIVE to TRACE") or a delimited set of values that are considered to be normal (e.g., “YELLOW”, “AMBER”). LBORNRLO, LBORNRHI, LBSTNRLO, and LBSTNRHI should be null for these types of tests.

3. LBNRIND can be added to indicate where a result falls with respect to reference range defined by LBORNRLO and LBORNRHI. Examples: "HIGH", "LOW". If toxicity grading is available, values would be represented in the variables LBTOX and LBTOXGR. Clinical significance would be represented as described in Section 4.5.5, Clinical Significance for Findings Observation Class Data, in LBCLSIG (see also LB Example 1).

4. For lab tests where the specimen is collected over time (e.g., 24-hour urine collection), the start date/time of the collection goes into LBDTC and the end date/time of collection goes into LBENDTC. See Section 4.4.8, Date and Time Reported in a Domain Based on Findings.

5. Any Identifiers, Timing variables, or Findings general observation class qualifiers may be added to the LB domain, but the following qualifiers would not generally be used: --BODSYS, --SEV.

6. A value derived by a central lab according to its procedures is considered collected rather than derived. See Section 4.1.8.1, Origin Metadata for Variables.

7. The variable LBORRESU uses the UNIT codelist. This means that sponsors should be submitting a term from the CDISC Submission Value column in the published Controlled Terminology List that is maintained for CDISC by NCI EVS. When sponsors have units that are not in this column, they should first check to see if their unit is mathematically synonymous with an existing/published unit from the UNIT codelist and submit their lab values using the published CDISC submission value. Example: "g/L" and "mg/mL" are mathematically synonymous, but only "g/L" is the submission value in the CDISC Unit codelist. If this is not the case, the unit must be added as a codelist extensible value in the Define.xml, and a new-term request must be submitted.
   a. CDISC Controlled Terminology Rules for Lab and Unit are available at https://www.cdisc.org/standards/terminology/controlled-terminology.

8. The LBLOINC variable contains a code from the Logical Observation Identifiers Names and Codes (LOINC) database that identifies a specific laboratory test. The LOINC to LB Mapping Codetable, available at https://www.cdisc.org/standards/terminology/controlled-terminology, may be used to identify appropriate CDISC CT values for a test with a particular LOINC code. In addition to LBTEST, LBSPEC, LBMETHOD, and LBORRESU, the aspects of a test that are associated with a LOINC code may be represented in the variables LBTPT, LBANMETH, LBPOS, LBLOC, LBFAST, LBTSTCND, LBBDAGNT, LBTSTOPO, LBRESSCL, LBRESTYP, LBCOLSRT, LBLLOD, LBPTFL, and LBPDUR. These additional variables are only required to be populated when necessary to provide a semantically meaningful distinction between records with different LBLOINC values.

## Source: `domains/LB/examples.md`

# LB — Examples

## Example 1

This example illustrates the use of previously published LB domain variables and introduces several new variables that were added to SDTMv2.0, including LBTSTCND, LBRESSCL, LBRESTYP, LBCOLSRT, LBLLOD, LBTMTHSN, LBPTFL, and LBPDUR. These variables, in part, aid in harmonization to LOINC.

**Row 1:** Shows a value collected in 1 unit, but converted to selected standard unit. See Section 4.5.1, Original and Standardized Results of Findings and Tests Not Done, for additional examples for the population of result qualifiers. The result was evaluated by the investigator and determined to be not clinically significant.
**Rows 2-3:** Show 2 records for alkaline phosphatase done at the same visit, a day apart. LBPTFL is set to "Y" for both rows because each result is based on a sample from a single point in time.
**Rows 4-5:** Show 2 derived records (mean of records 2 and 3 and maximum value of records 2 and 3) grouped by a common LBGRPID value. The derived result in row 4 is described as a mean (LBCOLSRT="MEAN, ARITHMETIC"), but LBDRVFL is missing because the mean result was provided by the vendor. The derived result in row 5 was derived by the sponsor, and so is flagged as derived (LBDRVFL="Y"); LBCOLSRT is not populated because the result is not a collected summary result. For both derived results, the sponsor chose to populate LBRESSCL, LBRESTYP, LBSPEC, and LBFAST consistent with the 2 individual alkaline phosphatase records but did not populate LBLOINC or LBPTFL because neither derived record represented a single point in time. The sponsor chose to populate LBDTC with the first of the 2 specimen collection dates.
**Row 6:** Shows use of LBTMTHSN to represent "HIGH SENSITIVITY" for the high-sensitivity C-reactive protein (hs-CRP) test.
**Rows 7, 10:** Show use of LBTSTCND. For the cryoglobulin test, 1-day cold incubation is noted; for the platelet aggregation test, collagen induced is noted.
**Row 8:** Shows use of LBLLOD for a prostate-specific antigen test.
**Row 9:** Shows use of LBPDUR to represent the planned duration of "PT24H" for collection of urine samples for the protein test. LBPTFL is set to missing because this test was not conducted at a single point in time.
**Rows 12-13:** Show a suggested use of the LBSCAT variable. LBSCAT could be used to further classify types of tests within a laboratory panel (e.g., "DIFFERENTIAL"). The LYMLE result was evaluated by the investigator and determined to be not clinically significant.
**Row 15:** Shows the proper use of the LBSTAT variable to indicate "NOT DONE", where a reason was collected when a test was not done. LBRESSCL, LBRESTYP, LBLOINC, LBSPEC, LBMETHOD, and LBPTFL are populated to describe the properties of the test that was not done.
**Row 16:** Shows measuring of the subject's cholesterol. The normal range for this test is <200 mg/dL. Note that although in this example the sponsor has decided to make LBSTNRHI="199", other sponsors may choose a different value.
**Row 17:** Shows use of LBPTFL set to "Y" to indicate that the test used a sample taken at a single point in time.
**Row 18:** Shows use of LBSTNRC for urine protein that is not reported as a continuous numeric result. The result was evaluated by the investigator and determined to be not clinically significant.

**lb.xpt**

| Row | STUDYID | DOMAIN | USUBJID | LBSEQ | LBGRPID | LBTESTCD | LBTEST | LBTSTCND | LBCAT | LBSCAT | LBORRES | LBORRESU | LBRESSCL | LBRESTYP | LBCOLSRT | LBORNRLO | LBORNRHI | LBLLOD | LBSTRESC | LBSTRESN | LBSTRESU | LBSTNRLO | LBSTNRHI | LBSTNRC | LBNRIND | LBSTAT | LBREASND | LBLOINC | LBSPEC | LBMETHOD | LBTMTHSN | LBLOBXFL | LBFAST | LBDRVFL | LBCLSIG | VISITNUM | VISIT | LBDTC | LBPTFL | LBPDUR |
|-----|---------|--------|---------|-------|---------|----------|--------|----------|-------|--------|---------|----------|----------|----------|----------|----------|----------|--------|----------|----------|----------|----------|----------|---------|---------|--------|----------|---------|--------|----------|----------|----------|--------|---------|---------|----------|-------|-------|--------|--------|
| 1 | ABC | LB | ABC-001-001 | 1 | | ALB | Albumin | | CHEMISTRY | | 30 | g/L | QUANTITATIVE | MASS CONCENTRATION | | 35 | 50 | | 3.0 | 3.0 | g/dL | 3.5 | 5 | | LOW | | | 2862-1 | SERUM | ELECTROPHORESIS | | Y | Y | | N | 1 | Week 1 | 1999-06-19 | Y | |
| 2 | ABC | LB | ABC-001-001 | 2 | A | ALP | Alkaline Phosphatase | | CHEMISTRY | | 398 | IU/L | QUANTITATIVE | CATALYTIC CONCENTRATION | | 40 | 160 | | 398 | 398 | IU/L | 40 | 160 | | | | | 6768-6 | SERUM | | | | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 3 | ABC | LB | ABC-001-001 | 3 | A | ALP | Alkaline Phosphatase | | CHEMISTRY | | 350 | IU/L | QUANTITATIVE | CATALYTIC CONCENTRATION | | 40 | 160 | | 350 | 350 | IU/L | 40 | 160 | | | | | 6768-6 | SERUM | | | Y | Y | | | 1 | Week 1 | 1999-06-20 | Y | |
| 4 | ABC | LB | ABC-001-001 | 4 | A | ALP | Alkaline Phosphatase | | CHEMISTRY | | | | QUANTITATIVE | CATALYTIC CONCENTRATION | MEAN, ARITHMETIC | | | | 374 | 374 | IU/L | 40 | 160 | | | | | | SERUM | | | | Y | | | 1 | Week 1 | 1999-06-19 | | |
| 5 | ABC | LB | ABC-001-001 | 5 | A | ALP | Alkaline Phosphatase | | CHEMISTRY | | | | QUANTITATIVE | CATALYTIC CONCENTRATION | | | | | 398 | 398 | IU/L | 40 | 160 | | | | | | SERUM | | | | Y | Y | | 1 | Week 1 | 1999-06-19 | | |
| 6 | ABC | LB | ABC-001-001 | 6 | | CRP | C Reactive Protein | | CHEMISTRY | | 2.5 | mg/L | QUANTITATIVE | MASS CONCENTRATION | | 0.5 | 10 | | 2.5 | 2.5 | mg/L | 0.5 | 10 | | | | | 30522-7 | SERUM | | HIGH SENSITIVITY | Y | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 7 | ABC | LB | ABC-001-001 | 7 | | CRYOGLBN | Cryoglobulin | 1D COLD INCUBATION | CHEMISTRY | | ABSENT | | ORDINAL | PRESENCE OR THRESHOLD | | | | | ABSENT | | | | | | | | | 12201-0 | SERUM | OBSERVATION | | Y | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 8 | ABC | LB | ABC-001-001 | 8 | | PSA | Prostate Specific Antigen | | CHEMISTRY | | 3.3 | ug/L | QUANTITATIVE | MASS CONCENTRATION | | 0 | 2.5 | Detection limit <=0.01 ng/mL | 3.3 | 3.3 | ug/L | 0 | 2.5 | | | | | 35741-8 | SERUM | | | Y | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 9 | ABC | LB | ABC-001-001 | 9 | | PROT | Protein | | CHEMISTRY | | 200 | g/L | QUANTITATIVE | MASS CONCENTRATION | | | | | 200 | 200 | g/L | | | | | | | 21482-5 | URINE | | | Y | | | | 1 | Week 1 | 1999-06-19 | | PT24H |
| 10 | ABC | LB | ABC-001-001 | 10 | | PLATAGGR | Platelet Aggregation | COLLAGEN INDUCED | COAGULATION | | NORMAL | | ORDINAL | PRESENCE OR THRESHOLD | | | | | NORMAL | | | | | | | | | 24379-0 | PLATELET RICH PLASMA | | | Y | | | | 1 | Week 1 | 1999-06-19 | Y | |
| 11 | ABC | LB | ABC-001-001 | 11 | | WBC | Leukocytes | | HEMATOLOGY | | 5.9 | 10^9/L | QUANTITATIVE | NUMBER CONCENTRATION | | 4 | 11 | | 5.9 | 5.9 | 10^9/L | 4 | 11 | | | | | 6690-2 | BLOOD | AUTOMATED COUNT | | Y | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 12 | ABC | LB | ABC-001-001 | 12 | | LYMLE | Lymphocytes/Leukocytes | | HEMATOLOGY | DIFFERENTIAL | 6.7 | % | QUANTITATIVE | NUMBER FRACTION | | 25 | 40 | | 6.7 | 6.7 | % | 25 | 40 | | LOW | | | 736-9 | BLOOD | AUTOMATED COUNT | | Y | Y | | N | 1 | Week 1 | 1999-06-19 | Y | |
| 13 | ABC | LB | ABC-001-001 | 13 | | NEUT | Neutrophils | | HEMATOLOGY | DIFFERENTIAL | 5.1 | 10^9/L | QUANTITATIVE | NUMBER CONCENTRATION | | 2 | 8 | | 5.1 | 5.1 | 10^9/L | 2 | 8 | | | | | 751-8 | BLOOD | AUTOMATED COUNT | | Y | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 14 | ABC | LB | ABC-001-001 | 14 | | PH | pH | | URINALYSIS | | 7.5 | | QUANTITATIVE | LOG SUBSTANCE CONCENTRATION | | 5.0 | 9.0 | | 7.5 | | | 5.00 | 9.00 | | | | | 5803-2 | URINE | TEST STRIP | | Y | Y | | | 1 | Week 1 | 1999-06-19 | Y | |
| 15 | ABC | LB | ABC-001-001 | 15 | | ALB | Albumin | | CHEMISTRY | | | | QUANTITATIVE | MASS CONCENTRATION | | | | | | | | | | | | NOT DONE | INSUFFICIENT SAMPLE | 2862-1 | SERUM | ELECTROPHORESIS | | | | | | 2 | Week 2 | 1999-07-21 | Y | |
| 16 | ABC | LB | ABC-001-001 | 16 | | CHOL | Cholesterol | | CHEMISTRY | | 229 | mg/dL | QUANTITATIVE | MASS CONCENTRATION | | 0 | <200 | | 229 | 229 | mg/dL | 0 | 199 | | | | | 2093-3 | SERUM | | | | | | | 2 | Week 2 | 1999-07-21 | Y | |
| 17 | ABC | LB | ABC-001-001 | 17 | | WBC | Leukocytes | | HEMATOLOGY | | 5.9 | 10^9/L | QUANTITATIVE | NUMBER CONCENTRATION | | 4 | 11 | | 5.9 | 5.9 | 10^9/L | 4 | 11 | | | | | 6690-2 | BLOOD | AUTOMATED COUNT | | | Y | | | 2 | Week 2 | 1999-07-21 | Y | |
| 18 | ABC | LB | ABC-001-001 | 18 | | PROT | Protein | | URINALYSIS | | MODERATE | | ORDINAL | PRESENCE OR THRESHOLD | | | | | MODERATE | | | | | NEGATIVE to TRACE | ABNORMAL | | | 20454-5 | URINE | TEST STRIP | | | | | N | 2 | Week 2 | 1999-07-21 | Y | |

## Example 2

This example illustrates the use of timing variables for pre- and post-dose timed urine collections.

**Row 1:** Shows an example of a pre-dose urine collection interval (from 4 hours prior to dosing until 15 minutes prior to dosing) with a negative value for LBELTM that reflects the end of the interval in reference to the fixed reference LBTPTREF, the date of which is recorded in LBRFTDTC.
**Rows 2-3:** Show an example of post-dose urine collection intervals with values for LBELTM that reflect the end of the intervals in reference to the fixed reference LBTPTREF, the date of which is recorded in LBRFTDTC.

**lb.xpt**

| Row | STUDYID | DOMAIN | USUBJID | LBSEQ | LBTESTCD | LBTEST | LBCAT | LBORRES | LBORRESU | LBRESSCL | LBRESTYP | LBORNRLO | LBORNRHI | LBSTRESC | LBSTRESN | LBSTRESU | LBSTNRLO | LBSTNRHI | LBNRIND | LBLOINC | LBSPEC | LBMETHOD | LBLOBXFL | VISITNUM | VISIT | LBDTC | LBENDTC | LBTPT | LBTPTNUM | LBELTM | LBTPTREF | LBRFTDTC | LBPTFL |
|-----|---------|--------|---------|-------|----------|--------|-------|---------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|---------|---------|--------|----------|----------|----------|-------|-------|---------|-------|----------|--------|----------|----------|--------|
| 1 | ABC | LB | ABC-001-001 | 1 | GLUC | Glucose | URINALYSIS | 7 | mg/dL | QUANTITATIVE | MASS CONCENTRATION | 1 | 15 | 0.39 | 0.39 | mmol/L | 0.1 | 0.8 | NORMAL | 5792-7 | URINE | TEST STRIP | Y | 2 | INITIAL DOSING | 1999-06-19T04:00 | 1999-06-19T07:45 | Pre-dose | 1 | -PT15M | Dosing | 1999-06-19T08:00 | Y |
| 2 | ABC | LB | ABC-001-001 | 2 | GLUC | Glucose | URINALYSIS | 11 | mg/dL | QUANTITATIVE | MASS CONCENTRATION | 1 | 15 | 0.61 | 0.61 | mmol/L | 0.1 | 0.8 | NORMAL | 5792-7 | URINE | TEST STRIP | | 2 | INITIAL DOSING | 1999-06-19T08:00 | 1999-06-19T16:00 | 0-8 hours after dosing | 2 | PT8H | Dosing | 1999-06-19T08:00 | Y |
| 3 | ABC | LB | ABC-001-001 | 3 | GLUC | Glucose | URINALYSIS | 9 | mg/dL | QUANTITATIVE | MASS CONCENTRATION | 1 | 15 | 0.5 | 0.5 | mmol/L | 0.1 | 0.8 | NORMAL | 5792-7 | URINE | TEST STRIP | | 2 | INITIAL DOSING | 1999-06-19T16:00 | 1999-06-20T00:00 | 8-16 hours after dosing | 3 | PT16H | Dosing | 1999-06-19T08:00 | Y |

## Example 3

This example illustrates the use of LBSTAT and LBREASND when there is no data value reported in LBORRES.

**Row 1:** Shows a pregnancy test with an original result of “-” (negative sign) standardized to the text value “NEGATIVE” in LBSTRESC.
**Row 2:** Shows a pregnancy test that was not performed because the subject was male. The sponsor felt it was necessary to include a record documenting the reason why the test was not performed, rather than simply not including a record.

**lb.xpt**

| Row | STUDYID | DOMAIN | USUBJID | LBSEQ | LBTESTCD | LBTEST | LBCAT | LBORRES | LBORRESU | LBRESSCL | LBRESTYP | LBORNRLO | LBORNRHI | LBSTRESC | LBSTRESN | LBSTRESU | LBSTNRLO | LBSTNRHI | LBNRIND | LBSTAT | LBREASND | LBLOINC | LBSPEC | LBLOBXFL | VISITNUM | VISIT | LBDTC | LBPTFL |
|-----|---------|--------|---------|-------|----------|--------|-------|---------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|---------|--------|----------|---------|--------|----------|----------|-------|-------|--------|
| 1 | ABC | LB | ABC-001-001 | 1 | HCG | Choriogonadotropin Beta | CHEMISTRY | - | | Ord | PrThr | | | NEGATIVE | | | | | | | | 2106-3 | URINE | Y | 1 | BASELINE | 1999-06-19T04:00 | Y |
| 2 | ABC | LB | ABC-001-002 | 1 | HCG | Choriogonadotropin Beta | CHEMISTRY | | | Ord | PrThr | | | | | | | | | NOT DONE | NOT APPLICABLE (SUBJECT MALE) | 2106-3 | URINE | | 1 | BASELINE | 1999-06-24T08:00 | Y |

## Example 4

This example illustrates the use of the LBTSTOPO variable to identify the tests that screen, confirm, and quantify the presence of a substance.

**Row 1:** Shows cannabinoids are screened.
**Row 2:** Shows the previously detected cannabinoids are further confirmed in the subject.
**Row 3:** Shows the quantification of the cannabinoids.

**lb.xpt**

| Row | STUDYID | DOMAIN | USUBJID | LBGRPID | LBSEQ | LBTESTCD | LBTEST | LBTSTOPO | LBCAT | LBORRES | LBORRESU | LBSTRESC | LBSTRESN | LBSTRESU | LBLOINC | LBSPEC | LBMETHOD | LBLOBXFL | LBDTC | VISITNUM | VISIT |
|-----|---------|--------|---------|---------|-------|----------|--------|----------|-------|---------|----------|----------|----------|----------|---------|--------|----------|----------|-------|----------|-------|
| 1 | ABC | LB | ABC-001-001 | 1 | 1 | CANNAB | Cannabinoids | SCREEN | DRUG TOXICITY | POSITIVE | | POSITIVE | | | 19287-2 | URINE | KINETIC MICROPARTICLE IMMUNOASSAY | Y | 2013-02-16 | 1 | Week 1 |
| 2 | ABC | LB | ABC-001-001 | 1 | 2 | CANNAB | Cannabinoids | CONFIRM | DRUG TOXICITY | POSITIVE | | POSITIVE | | | 19289-8 | URINE | MASS SPECTROMETRY | Y | 2013-02-16 | 1 | Week 1 |
| 3 | ABC | LB | ABC-001-001 | 1 | 3 | CANNAB | Cannabinoids | QUANTIFY | DRUG TOXICITY | 271 | ug/L | 271 | 271 | ug/L | 42860-7 | URINE | GC/MS | Y | 2013-02-16 | 1 | Week 1 |

## Example 5

This example illustrates the use of the LBBDAGNT variable for a single agent. **Note:** More complex use cases may require additional concepts for complete modeling. In this simple target engagement assessment, the target protein analytes interact with the binding agent. The use of the word "free" in the descriptions of rows 2 and 4 does not refer to the naturally occurring hepatocyte growth factor receptors or epidermal growth factor receptors, but rather to the receptors not bound to the binding agent. Representing the binding agent shows that what is being measured is the portion of the target receptors not bound to the binding agent, not the concentration of the receptors at their natural state.

**Row 1:** Shows the total amount of HGFR, both soluble and bound, to the target "ABC-8675309".
**Row 2:** Shows the amount of free HGFR not bound to the target "ABC-8675309" (i.e., a measure of the soluble analyte not bound to the target).
**Row 3:** Shows the total amount of EGFR, both soluble and bound, to the target "ABC-8675309".
**Row 4:** Shows the amount of free EGFR not bound to the target "ABC-8675309" (i.e., a measure of the soluble analyte not bound to the target).

**lb.xpt**

| Row | STUDYID | DOMAIN | USUBJID | LBSEQ | LBTESTCD | LBTEST | LBBDAGNT | LBCAT | LBORRES | LBORRESU | LBSTRESC | LBSTRESN | LBSTRESU | LBSPEC | LBMETHOD | LBDTC | VISITNUM | VISIT |
|-----|---------|--------|---------|-------|----------|--------|----------|-------|---------|----------|----------|----------|----------|--------|----------|-------|----------|-------|
| 1 | ABC | LB | ABC-123456 | 1 | HGFR | Hepatocyte Growth Factor Receptor | ABC-8675309 | TARGET ENGAGEMENT | 35 | ng/mL | 35 | 35 | ng/mL | SERUM | ELISA | 2017-07-05 | 2 | WEEK 2 |
| 2 | ABC | LB | ABC-123456 | 2 | HGFRFR | Hepatocyte Growth Factor Receptor, Free | ABC-8675309 | TARGET ENGAGEMENT | 10 | ng/mL | 10 | 10 | ng/mL | SERUM | ELISA | 2017-07-05 | 2 | WEEK 2 |
| 3 | ABC | LB | ABC-123456 | 3 | EGFR | Epidermal Growth Factor Receptor | ABC-8675309 | TARGET ENGAGEMENT | 100 | ng/mL | 100 | 100 | ng/mL | SERUM | ELISA | 2017-07-05 | 2 | WEEK 2 |
| 4 | ABC | LB | ABC-123456 | 4 | EGFRFR | Epidermal Growth Factor Receptor, Free | ABC-8675309 | TARGET ENGAGEMENT | 20 | ng/mL | 20 | 20 | ng/mL | SERUM | ELISA | 2017-07-05 | 2 | WEEK 2 |

# 32_model_concepts_study_rel

> **NotebookLM Source Metadata** (由 merge_sources.py 生成, 供 NotebookLM 索引 + citation 反查)
>
> - **Bucket ID**: `32`
> - **Concept**: Model: concepts + associated persons + study-level + relationship datasets
> - **Merged files**: 4
> - **Words**: 9,028
> - **Chars**: 56,416
> - **Sources**:
>   - `model/01_concepts_and_terms.md`
>   - `model/04_associated_persons.md`
>   - `model/05_study_level_data.md`
>   - `model/06_relationship_datasets.md`

---
## Source: `model/01_concepts_and_terms.md`

# SDTM v2.0 — Sections 1-2: Introduction; Model Concepts and Terms – Organization of the SDTM

Source: SDTM v2.0, Sections 1-2 (Pages 4-10)

## 1 Introduction

## 1.1 Purpose

This document describes the Study Data Tabulation Model (SDTM), which defines a standard structure for study data tabulations. This document, which supersedes all prior versions, includes numerous changes from the prior version (SDTM v1.8). These changes are described in Section 1.4, Significant Changes from Prior Versions, and Section 7, Changes from SDTM v1.8 to SDTM v2.0.

This document is intended for companies and individuals involved in the collection, preparation, and analysis of study data that may be used for various purposes, including publication, warehousing, meta-analyses, and regulatory submission. Guidance and specifications for the application of this model are provided separately in the implementation guides (IGs). Regulatory authorities provide separate guidance, specification, and regulations. Readers are advised to refer to these documents before preparing a regulatory submission based on the SDTM.

## 1.2 Implementation Advice for this Model

The SDTM has been designed to accommodate the broadest range of human and animal study data in a standardized manner. This document describes the basic concepts and general structure of the model. Individual implementation guides (IGs) have been created to provide specific recommendations for numerous domains of data commonly collected in human, animal, and medical device studies, identifying which variables from a general observation class may apply. These IGs also describe basic assumptions and business rules, and provide numerous examples for mapping data to the standard format. Sponsors wishing to represent data in the standard formats should consult the IGs before preparing datasets based on the SDTM. The following implementation guides have been published by CDISC:

- The Study Data Tabulation Model Implementation Guide for Human Clinical Trials (SDTMIG) https://www.cdisc.org/standards/foundational/sdtmig
- The Study Data Tabulation Model Implementation Guide for Medical Devices (SDTMIG-MD) https://www.cdisc.org/standards/foundational/sdtm-ig-md
- The Study Data Tabulation Model Implementation Guide: Associated Persons (SDTMIG-AP) https://www.cdisc.org/standards/foundational/sdtmig/sdtmig-ap
- The Standard for Exchange of Nonclinical Data Implementation Guide (SENDIG) https://www.cdisc.org/standards/foundational/send
- The Standard for Exchange of Nonclinical Data Implementation Guide: Developmental and Reproductive Toxicology (SENDIG-DART) https://www.cdisc.org/standards/foundational/send/sendig-dart
- The Standard for Exchange of Nonclinical Data Implementation Guide: Animal Rule (SENDIG-AR) https://www.cdisc.org/standards/foundational/send/sendig-animal-rule

In addition to the IGs, CDISC implementation advice is contained in:

- Multiple indication-specific therapeutic area user guides (TAUGs; https://www.cdisc.org/standards/therapeutic-areas), which provide examples and implementation advice for various therapeutic areas.
- Supplements for individual questionnaires, ratings, and scales (QRS; https://www.cdisc.org/foundational/qrs), which provide information on how to structure the data in a standard format for public domain and copyright-approved instruments.
- The CDISC Controlled Terminology website page (https://www.cdisc.org/standards/terminology/controlled-terminology).

## 1.3 Relationship to Prior CDISC Models

This document is a major release of the SDTM. The content of the model has been rearranged and revised to update explanatory text. Tables have been revised to separate material previously included in the Description column into separate metadata, as described in the next section.

The SDTM has evolved to support a broad range of study types and regulated products, and is expected to evolve further to support an even broader range of study data.

## 1.4 Significant Changes from Prior Versions

The SDTM has been designed for backward compatibility; datasets prepared with prior versions should be compatible with v2.0. In most cases, this means that later versions may add new variables or correct textual errors, but do not eliminate variables or structures incorporated in prior versions. There are, however, isolated instances where some older variables may be deprecated in favor of newer, more functional variables.

### Reorganization of Content

The content has been reorganized; the content of some sections has been relocated, some section names have changed, and some sections have been added, most notably:

- Content from Model Fundamentals has been moved to Section 2, Model Concepts and Terms – Organization of the SDTM, and Section 3, Study Subject Data.
- Content from Applying Model Fundamentals to Associated Persons is now in Section 4, Associated Persons Data and Section 6.6, Associated Persons Relationships.
- The table contained in Variables Used in Associated Persons Data is now in Section 4, Associated Persons Data.
- Content from Domain-specific Variables for General Observation Classes was moved to Section 3.1.1, The Interventions Observation Class, Section 3.1.2, The Events Observation Class, and Section 3.1.3, The Findings Observation Class.
- Content from SDTM Version History is now in Section 7, Changes from SDTM v1.8 to SDTM v2.0.
- The headings Representing Relationships among Datasets; Records and Datasets for Study References; and Variable, Dataset, and Section Changes and Additions were determined to be unnecessary extra section levels and were deleted.

In this version of the SDTM, tables are not numbered. No section contained more than 1 table, so table numbers added no information to section numbers.

### Changes to Structures of Tables

All tables have been updated to include the following columns:

- Variable Name
- Variable Label
- Type
- Format
- Role
- Variable Qualified (when Role is "Variable Qualifier" or "Synonym Qualifier")
- Usage Restrictions
- Variable C-code
- Definition
- Notes
- Examples

Information previously in the Description column has been moved into or replaced by text in new columns.

- Text indicating that variables are not to be used for human clinical trials now appears in the Usage Restrictions column.
- Examples formerly in the Description column were moved into the Examples column. Example values are enclosed in quotation marks.
- Other content in the Description column is now in the Notes column, except that for variables with definitions, definition-like text has been removed.
- Not all variables currently have approved definitions. Missing variable definitions will be added in future versions of the SDTM as they are developed and approved.
- Not all variables currently have approved c-codes. Missing c-codes will be added in future versions of the SDTM as they are developed and approved.

Variables that were previously represented in a separate table of Domain-Specific Variables for General Observation Classes have been moved to tables of variables for the appropriate general observation class, with a note in the Usage Restrictions column giving the domain(s) to which use is restricted. The role of the domain-specific variable --BEATNO was changed to Identifier, so it was included in Section 3.1.4, Identifiers for All Classes, rather than Section 3.1.3, The Findings Observation Class.

Usage Restrictions previously mentioned only in the SDTMIG and/or the Standard for Exchange of Nonclinical Data Implementation Guide (SENDIG) were added:

- --OCCUR may not be used in the AE domain.
- --STDTC, --STDY, --XSTDY, and --CHSTDY may not be used in Findings domains.

For each general observation class, 1 table of variables was created by combining former tables for the topic variable and the qualifier variables.

### Changes to Datasets and Variables

The Subject Visits domain, which was a special-purpose domain, has been moved to an Events class domain. The variable "SVUPDES" became a domain-specific Events class variable.

A new relationships domain, Related Specimens (RELSPEC), has been added. This domain, first introduced in the provisional SDTMIG-PGx (now deprecated), had not previously been a part of the SDTM. RELSPEC was added to this version of the SDTM because the domain was added to SDTMIG v3.4.

SDTM v2.0 does not identify any proposed deprecated variables, as there are no variables to be deprecated at this time.

The variable APID was removed from Section 3.1.4, Identifiers for All Classes, because APID is only allowed in AP domains. It is still listed in Section 4, Associated Persons Data.

New variables have been added to the following sections:

- Section 3.1.1, The Interventions Observation Class
- Section 3.1.2, The Events Observation Class
- Section 3.1.3, The Findings Observation Class
- Section 3.1.5, Timing Variables for All Classes
- Section 3.2.3.1, Subject Elements

The role of the --LOINC variable in Section 3.1.3, The Findings Observation Class, was changed from Synonym Qualifier of --TESTCD to Record Qualifier, because a single value of --TESTCD may be associated with multiple values of --LOINC, depending on the values of other variables, such as --SPEC and --METHOD.

The order of --METHOD within Interventions Variables in Section 3.1.1, The Interventions Observation Class, was changed so that the variable appears after --PORTOT, rather than after --LOC. This change was made so that --METHOD would appear after the variable qualifiers of --LOC rather than immediately after --LOC.

A number of changes are proposed for the next version of the SDTM. See Section 8, Proposed Future Changes to the SDTM, for the rationale for these proposed changes.

## 2 Model Concepts and Terms – Organization of the SDTM

The SDTM provides a general framework for describing the organization of information collected during human and animal studies. The model is built around the concept of **observations**, which consist of discrete pieces of information collected during a study. Observations normally correspond to rows in a dataset. A **domain** is a collection of observations on a particular topic (see Concept Map, below). For example, "Subject 101 had an adverse event of mild nausea starting on study day 6" is an observation belonging to the Adverse Events domain in a clinical trial.

The primary purpose of the SDTM is to represent data about study subjects—which may be humans or animals—or medical devices. The SDTM includes a general model for representing data in 3 "general observation" classes. Within those classes, data are grouped by topic into domains, represented in separate datasets. The 3 general observation classes (i.e., Interventions, Events, Findings) are described further in Section 3.1, The General Observation Classes. Additional special-purpose datasets about individuals are described in Section 3.2, Special-purpose Domains.

Studies sometimes include data about "associated persons" who are not study subjects; these data are represented in domains based on the domains used to represent data about study subjects. The structure of these domains is described in Section 4, Associated Persons Data.

The SDTM also includes a set of tables for representing data at the study level. These datasets are specified in Section 5, Study-level Data.

The last group of datasets in the SDTM are those that describe relationships among datasets and records. These datasets are specified in Section 6, Datasets for Representing Relationships.

### Concept Map. Relationships Between SDTM Domains

> KB note (not in SDTM v2.0): Mermaid rendering of the PDF figure "Concept Map. Relationships Between SDTM Domains" (p8). PDF key: green box = Group of individually specified datasets; yellow box = Extensible set of domains based on a common model.

```mermaid
graph TD
    SDTM["Study Data Tabulation Model"]

    SDTM -->|includes| SD["Domains for Subject Data"]
    SDTM -->|includes| AP["Domains for Associated Persons Data"]
    SDTM -->|includes| SL["Domains for Study-Level Data"]
    SDTM -->|includes| RD["Relationship Datasets"]:::individual

    SD -->|include| GOC["General Observation Class Domains"]
    SD -->|include| SPD["Special Purpose Domains"]:::individual
    AP -->|include| GOC
    AP -->|include| SPD

    SL -->|include| TDM["Trial Design Model"]:::individual
    SL -->|include| SRS["Study Reference Datasets"]:::individual

    GOC -->|include| EV["Events Domains"]:::extensible
    GOC -->|include| IV["Interventions Domains"]:::extensible
    GOC -->|include| FI["Findings Domains"]:::extensible

    FA["Findings About Domains"]:::extensible
    FA -->|subtype of| FI

    classDef individual fill:#c8e6c9,stroke:#388e3c,color:#1b5e20
    classDef extensible fill:#fff59d,stroke:#f9a825,color:#5d4037
```

## 2.1 Model Concepts and Terms – Variables

### Variable Roles

All datasets are structured as flat files with rows representing observations and columns representing variables; each dataset is described by metadata definitions that provide information about the variables used in the dataset. Metadata are described in the CDISC Define-XML specification, available at https://www.cdisc.org/standards/data-exchange/define-xml.

Each observation consists of a series of named variables. Each variable, which normally corresponds to a column in a dataset, can be classified according to its **role**. A role describes the type of information conveyed by the variable about each distinct observation and how it can be used. There are variables which play different roles in different datasets. This is most common for variables which appear in both trial design datasets and general observation class datasets. For example, ARMCD is the topic variable in Trial Arms (TA), but a record qualifier in Demographics (DM) and Trial Visits (TV). Variables which appear in multiple general observation classes have the same role, although the variable qualified by a variable qualifier or synonym qualifier can be different in different general observation classes. For example, --MODIFY qualifies --TRT in interventions, --TERM in events, and --ORRES in findings.

SDTM variables can be classified into 5 major roles:

- **Identifier variables**, such as those that identify the study, the subject involved in the study, the domain, and the sequence number of the record;
- **Topic variables**, which specify the focus of the observation (e.g., the name of a lab test);
- **Timing variables**, which describe the timing of an observation (e.g., start date, end date);
- **Qualifier variables**, which include additional illustrative text or numeric values that describe the results or additional traits of the observation (e.g., units, descriptive adjectives); and
- **Rule variables**, which describe the conditions for starting, ending, branching, or looping in the Trial Design model.

### Qualifier Variable Subclasses

The set of Qualifier variables can be further categorized into 5 subclasses:

- **Grouping Qualifiers**, used to group together a collection of observations within the same domain (e.g., categories or subcategories);
- **Result Qualifiers**, which describe the specific results associated with the topic variable in a Findings dataset and that answer the question raised by the topic variable;
- **Synonym Qualifiers** specifying an alternative name for a particular variable in an observation (e.g., coded version of a verbatim topic variable or the name associated with a test code);
- **Record Qualifiers**, which define additional attributes of the observation record as a whole, rather than describing a particular variable within a record (e.g., for a lab test, the specimen type and the name of lab that performed the test); and
- **Variable Qualifiers** used to further modify or describe 1 or more of a specific set of variables within an observation and which are only meaningful in the context of the variable they qualify (e.g., the unit for a numeric test result or a medication dose, the laterality of an anatomic location).

> KB note (not in SDTM v2.0): Example variables for each subclass:
> - Grouping Qualifiers: --CAT, --SCAT
> - Result Qualifiers: --ORRES, --STRESC, --STRESN
> - Synonym Qualifiers: --MODIFY, --DECOD (for --TRT or --TERM); --TEST (for --TESTCD)
> - Record Qualifiers: --REASND, AESLIFE, --BLFL, --POS, --LOC, --SPEC, --NAM
> - Variable Qualifiers: --ORRESU, --ORNRHI, --ORNRLO, --DOSU (Variable Qualifier of --DOSE)

The SDTM includes variable metadata for the standard variables; variable metadata attributes are described in Section 2.2, Table Structure.

All datasets for data about individuals and for data about a study include the variable DOMAIN, a code that should be used in the dataset name. Some relationship datasets include the variable RDOMAIN, to describe a relationship to a domain for data about individuals. The Comments special-purpose domain includes the variable RDOMAIN, but other special-purpose domains do not. The Device-subject Relationships dataset includes the variable DOMAIN, but other study reference datasets do not.

The SDTM is structured so that data can be represented in SAS v5 transport files, the file format accepted by the US Food and Drug Administration (FDA) and other regulatory authorities. This imposes certain restrictions on variables. Note that the SDTM type specified in this document is either character or numeric, as these are the only types supported by SAS v5 transport files. Define-XML provides more descriptive data types (e.g., integer, float, date, datetime); see the Define-XML specification for information about how to represent SDTM types using Define-XML data types.

## 2.2 Table Structure

Tables in this document include the following variable metadata:

- Variable Name
- Variable Label
- Type (i.e., SAS data type, as described in Section 2.1, Model Concepts and Terms – Variables)
- Format (an ISO format standard or a description such as "number-number")
- Role (as defined in Section 2.1)
- Variable(s) Qualified (for the variables with a role of Variable Qualifier or Synonym Qualifier)
- Usage Restrictions (rules for when a variable can or cannot be used in a particular kind of trial, a particular class, or a particular domain)
- Variable C-code (the concept code associated with a variable definition by the National Cancer Institute Enterprise Vocabulary Services (NCI-EVS))
- Definition (published as part of CDISC Controlled Terminology through the NCI-EVS)
- Notes (descriptive information not covered elsewhere)
- Examples (sample values or descriptions of kinds of information used to populate the variable)

Information on usage restrictions and examples that were in the Description column in SDTM v1.x tables have been moved to the Usage Restrictions and Examples columns. Other information previously in the Description column has been moved to the Notes column, except that definition-like information has been removed for variables which have approved definitions.

## Source: `model/04_associated_persons.md`

# SDTM v2.0 — Chapter 4: Associated Persons Data

Source: SDTM v2.0, Section 4 (Page 50)

## Overview

### 4 Associated Persons Data

Associated persons are individuals other than study subjects who can be associated with a study, a particular study subject, or a device used in the study. The structures of SDTM datasets that represent data about associated persons are based on the structures for data about study subjects, either general observation class structures or special-purpose domain structures. AP domains are created using SDTM variables, with the application of specific AP rules, including:

- Implementers creating AP domains will follow the AP assumptions for the Identifier variables.
- AP will be the prefix for the domain and dataset name, and will identify the dataset as AP data.
- The Associated Persons Identifier (APID) will be required in all AP datasets, and will identify records as AP data.

### AP Domain Rules

> KB note (not in SDTM v2.0):
> 1. **Prefix convention:** AP domains use the domain code prefix `AP` followed by the relevant domain code. For example, associated persons demographics would use `APDM`.
> 2. **APID:** The variable APID is used as an identifier in AP domains (instead of USUBJID for subjects).

> See [01_concepts_and_terms.md#changes-to-datasets-and-variables](01_concepts_and_terms.md#changes-to-datasets-and-variables) for the removal of APID from Section 3.1.4; RSUBJID, RDEVID, and SREL are described in the table below.

### Key Principles

The SDTM Implementation Guide: Associated Persons (SDTMIG-AP; available at https://www.cdisc.org/standards/foundational/sdtmig/sdtmig-ap) provides implementation rules, advice, and examples. Unless an exception is described in the SDTMIG-AP, all other general assumptions about SDTM and SDTMIG variables and domains apply to AP data.

> KB note (not in SDTM v2.0):
> - The same variables, roles, and controlled terminology apply
> - AP domains are not part of the core SDTMIG for human clinical trials

### Variables Used in Associated Persons Data

The variables in the following table are used in AP domains. APID is always included in each record in an AP domain. If the associated person is related to a study subject, RSUBJID identifies that subject; if the individual is related to a study device, RDEVID identifies the device. SREL describes the relationship of the associated person to a study subject, a study device, or the study.

**Associated Persons—Additional Identifier Variables**

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | APID | Associated Persons Identifier | Char | Identifier | Identifier for a single associated person, a group of associated persons, or a pool of associated persons. If APID identifies a pool, POOLDEF records must exist for each associated person (see Section 6.3, Pool Definition Dataset, and Section 4, Associated Persons Data). |
| 2 | RSUBJID | Related Subject or Pool Identifier | Char | Identifier | Identifier for a related subject or pool of subjects. RSUBJID may be populated with the USUBJID of the related subject or the POOLID of the related pool. RSUBJID will be null for data about associated persons who are related to the study but not to any study subjects. |
| 3 | RDEVID | Related Device Identifier | Char | Identifier | Identifier for a related device. RDEVID will be populated with the SPDEVID of the related device. |
| 4 | SREL | Subject, Device, or Study Relationship | Char | Identifier | If RSUBJID is populated, describes the relationship of the associated person(s) identified in APID to the subject or pool identified in RSUBJID. If RDEVID is populated, describes the relationship of the associated person(s) identified in APID to the device identified in RDEVID. If RSUBJID and RDEVID are null, SREL describes the relationship of the associated person(s) identified in APID to the study identified in STUDYID. |

Relationships of an associated person to study subjects may be represented in the Associated Persons Relationships dataset. When an individual has multiple collected relationships to a study subject or study subjects, those multiple relationships must be represented in that relationships dataset.

## Source: `model/05_study_level_data.md`

# SDTM v2.0 — Chapter 5: Study-level Data

Source: SDTM v2.0, Sections 5.1-5.2 (Pages 51-63)

## 5 Study-level Data

The SDTM includes 2 types of study-level data: trial design data and study reference data.

---

## 5.1 The Trial Design Model

The Trial Design Model defines a standard structure for representing the planned sequence of activities and the treatment plan for the trial. These include ways to represent:

- Planned treatment arms (Section 5.1.1, Trial Arms and Trial Elements)
- Planned groups of subjects (Section 5.1.2, Trial Sets)
- Planned sequences of reproductive stages (animal developmental and reproductive toxicology studies; Section 5.1.3, Trial Repro Stages and Trial Repro Paths)
- Planned schedules for activities and data collection (Section 5.1.4, Trial Planned Data Collection)
- Study eligibility criteria (Section 5.1.5, Trial Inclusion/Exclusion Criteria)
- Other aspects of a study, expressed as a series of parameters (Section 5.1.6, Trial Summary Information)
- Characteristics of a study challenge agent (Section 5.1.7, Challenge Agent Characterization)

Many Trial Design domains define study-specific terminology (e.g., for study arms, visits, and eligibility criteria), and variables and variable values from these domains are used in subject-level domains.

### 5.1.1 Trial Arms and Trial Elements

The Trial Arms dataset describes arms as sequences of trial elements, with trial elements described in the Trial Elements dataset.

#### 5.1.1.1 Trial Elements (TE)

Trial Elements describes the periods of times through which subjects pass in the course of a trial. The domain is identified by the domain code "TE".

**Trial Elements—One Record per Trial Element**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | ETCD | Element Code | Char | Topic |
| 4 | ELEMENT | Description of Element | Char | Synonym Qualifier (ETCD) |
| 5 | TESTRL | Rule for Start of Element | Char | Rule |
| 6 | TEENRL | Rule for End of Element | Char | Rule |
| 7 | TEDUR | Planned Duration of Element | Char | Timing |

#### 5.1.1.2 Trial Arms (TA)

Trial Arms describes each planned arm in a trial. An arm is an ordered sequence of elements; the same element may occur more than once in a given arm. In order to accommodate complex trial designs, this dataset allows for rules for branching from one element to another when a choice is available, and a rule for transitions to allow a subject to skip ahead to another element rather than proceed linearly.

Note that although the same element may occur more than once within an arm, each occurrence would have a different value for TAETORD and EPOCH, and may have different values for TABRANCH and TATRANS.

**Trial Arms—One Record per Planned Element per Arm**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | ARMCD | Planned Arm Code | Char | Topic |
| 4 | ARM | Description of Planned Arm | Char | Synonym Qualifier (ARMCD) |
| 5 | TAETORD | Planned Order of Element within Arm | Num | Timing |
| 6 | ETCD | Element Code | Char | Record Qualifier |
| 7 | ELEMENT | Description of Element | Char | Synonym Qualifier (ETCD) |
| 8 | TABRANCH | Branch | Char | Rule |
| 9 | TATRANS | Transition Rule | Char | Rule |
| 10 | EPOCH | Epoch | Char | Timing |

### 5.1.2 Trial Sets (TX)

Trial Sets allows the submission of detailed information about planned groups of subjects that results as a combination of experimental factors of interest for a study (including experimental parameters, inherent characteristics, and sponsor-defined attributes). A "set" may be a planned subdivision of a trial arm, or may comprise 1 or more trial arms. These datasets are essential to determining whether data comparisons are feasible across different studies.

**Trial Sets—One Record per Trial Set Parameter**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | SETCD | Set Code | Char | Identifier |
| 4 | SET | Set Description | Char | Synonym Qualifier (SETCD) |
| 5 | TXSEQ | Sequence Number | Num | Identifier |
| 6 | TXPARMCD | Trial Set Parameter Short Name | Char | Topic |
| 7 | TXPARM | Trial Set Parameter | Char | Synonym Qualifier (TXPARMCD) |
| 8 | TXVAL | Trial Set Parameter Value | Char | Result Qualifier |

### 5.1.3 Trial Repro Stages and Trial Repro Paths

**Note:** Not for use with human clinical trials.

The Trial Repro Paths dataset describes the series of reproductive stages planned for study subjects. The reproductive stages are defined in the Trial Repro Stages dataset. These datasets are relevant only for studies in which reproductive stages are part of the study plan.

#### 5.1.3.1 Trial Repro Stages (TT)

**Note:** Not for use with human clinical trials.

Trial Repro Stages describes the unique repro stages in a study, with repro stage description, code (short name), and rules for start and end.

**Trial Repro Stages—One Record per Planned Repro Stage**

> KB note (not in SDTM v2.0): the table below adds only the PDF Usage Restrictions column to the 5 base columns; rows 3-7 carry its value ("Not in human clinical trials"). Exception: the DOMAIN cell "TT" is not a Usage Restrictions value (that PDF cell is blank); it condenses the PDF Notes column.

| # | Variable | Label | Type | Role | Usage Restrictions |
|---|----------|-------|------|------|--------------------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "TT" |
| 3 | RSTGCD | Repro Stage Code | Char | Topic | Not in human clinical trials |
| 4 | RSTAGE | Description of Repro Stage | Char | Synonym Qualifier (RSTGCD) | Not in human clinical trials |
| 5 | TTSTRL | Rule for Start of Repro Stage | Char | Rule | Not in human clinical trials |
| 6 | TTENRL | Rule for End of Repro Stage | Char | Rule | Not in human clinical trials |
| 7 | TTDUR | Planned Duration of Repro Stage | Char | Timing | Not in human clinical trials |

#### 5.1.3.2 Trial Repro Paths (TP)

**Note:** Not for use with human clinical trials.

Trial Repro Paths describes each planned repro path in a repro study, with the ordered sequence of repro stages that comprise each repro path, as well as specification of repro phase and reference start day of the repro phase applicable to the repro stage within the repro path.

**Trial Repro Paths—One Record per Planned Repro Stage per Repro Path**

> KB note (not in SDTM v2.0): the table below adds only the PDF Usage Restrictions column to the 5 base columns; rows 3-10 carry its value ("Not in human clinical trials"). Exception: the DOMAIN cell "TP" is not a Usage Restrictions value (that PDF cell is blank); it condenses the PDF Notes column.

| # | Variable | Label | Type | Role | Usage Restrictions |
|---|----------|-------|------|------|--------------------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "TP" |
| 3 | RPATHCD | Planned Repro Path Code | Char | Topic | Not in human clinical trials |
| 4 | RPATH | Description of Planned Repro Path | Char | Synonym Qualifier (RPATHCD) | Not in human clinical trials |
| 5 | TPSTGORD | Order of Repro Stage within Repro Path | Num | Timing | Not in human clinical trials |
| 6 | RSTGCD | Repro Stage Code | Char | Topic | Not in human clinical trials |
| 7 | RSTAGE | Description of Repro Stage | Char | Synonym Qualifier (RSTGCD) | Not in human clinical trials |
| 8 | TPBRANCH | Branch | Char | Rule | Not in human clinical trials |
| 9 | RPHASE | Repro Phase | Char | Timing | Not in human clinical trials |
| 10 | RPRFDY | Repro Phase Start Reference Day | Num | Timing | Not in human clinical trials |

### 5.1.4 Trial Planned Data Collection

The datasets in this section describe parts of a study's schedule of activities.

- Trial Visits describes planned clinical encounters at which activities are scheduled.
- Trial Disease Assessments describes schedules for disease assessments which are not easily expressed as taking place at visits.
- Trial Disease Milestones describes plans to collect data when triggered by the occurrence of particular anticipated events, findings, or activities, rather than at scheduled times.

#### 5.1.4.1 Trial Visits (TV)

Trial Visits describes the planned order and number of visits in the study. Trial Visits also describes the allowable or planned values for VISIT, VISITNUM, and VISITDY in the trial (which are subsequently used as timing variables for the collected study data), and rules for starting and ending each visit. In most blinded trials, the timing of visits is the same for all subjects in all arms. In the case where visits vary for each arm, there would be a separate record per visit per arm.

**Trial Visits—One Record per Planned Trial Visit**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | VISITNUM | Visit Number | Num | Topic |
| 4 | VISIT | Visit Name | Char | Synonym Qualifier (VISITNUM) |
| 5 | VISITDY | Planned Study Day of Visit | Num | Timing |
| 6 | ARMCD | Planned Arm Code | Char | Record Qualifier |
| 7 | ARM | Description of Planned Arm | Char | Synonym Qualifier (ARMCD) |
| 8 | TVSTRL | Visit Start Rule | Char | Rule |
| 9 | TVENRL | Visit End Rule | Char | Rule |

#### 5.1.4.2 Trial Disease Assessments (TD)

Trial Disease Assessments provides information on the planned protocol-specified disease assessment schedule when those disease assessments cannot be expressed using Trial Visits.

In oncology studies, compliance with the disease-assessment schedule is essential to reduce the risk of assessment time bias. The TD domain makes possible an evaluation of assessment time bias from SDTM-based datasets by allowing comparison of the planned schedule of assessments against the actual occurrence of the efficacy assessments in order to determine the degree of compliance. TD has limited utility outside oncology (and indeed has limited utility within oncology studies). It was developed specifically with Response Evaluation Criteria in Solid Tumors (RECIST) in mind and, in particular, for studies with progression-free survival (PFS) endpoints where an assessment time bias analysis is appropriate.

**Trial Disease Assessments—One Record per Planned Constant Assessment Period**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | TDORDER | Sequence of Planned Assessment Schedule | Num | Timing |
| 4 | TDANCVAR | Anchor Variable Name | Char | Timing |
| 5 | TDSTOFF | Offset from the Anchor | Char | Timing |
| 6 | TDTGTPAI | Planned Assessment Interval | Char | Timing |
| 7 | TDMINPAI | Planned Assessment Interval Minimum | Char | Timing |
| 8 | TDMAXPAI | Planned Assessment Interval Maximum | Char | Timing |
| 9 | TDNUMRPT | Maximum Number of Actual Assessments | Num | Record Qualifier |

#### 5.1.4.3 Trial Disease Milestones (TM)

Trial Disease Milestones is used to describe observations or activities expected to occur in the course of the disease under study, the timing of which is of interest for the study.

**Trial Disease Milestones—One Record per Disease Milestone Type**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | MIDSTYPE | Disease Milestone Type | Char | Topic |
| 4 | TMDEF | Disease Milestone Definition | Char | Variable Qualifier (MIDSTYPE) |
| 5 | TMRPT | Disease Milestone Repetition Indicator | Char | Record Qualifier |

### 5.1.5 Trial Inclusion/Exclusion Criteria (TI)

Trial Inclusion/Exclusion contains 1 record for each of the inclusion and exclusion criterion for the trial. If eligibility criteria change during a trial, each version of the eligibility criteria may be represented.

**Trial Inclusion/Exclusion—One Record per Trial Inclusion or Exclusion Criterion**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | IETESTCD | Inclusion/Exclusion Criterion Short Name | Char | Topic |
| 4 | IETEST | Inclusion/Exclusion Criterion | Char | Synonym Qualifier (IETESTCD) |
| 5 | IECAT | Inclusion/Exclusion Category | Char | Grouping Qualifier |
| 6 | IESCAT | Inclusion/Exclusion Subcategory | Char | Grouping Qualifier |
| 7 | TIRL | Inclusion/Exclusion Criterion Rule | Char | Rule |
| 8 | TIVERS | Protocol Criteria Versions | Char | Record Qualifier |

### 5.1.6 Trial Summary Information (TS)

Trial Summary Information contains 1 record for each trial summary characteristic. Trial Summary is used to record basic information about the trial (e.g., trial phase, protocol title, design objectives).

**Trial Summary—One Record per Trial Summary Parameter**

> KB note (not in SDTM v2.0): the table below adds only the PDF Usage Restrictions column to the 5 base columns; rows 9-11 carry its value ("Not in nonclinical trials"); the other rows are blank in that PDF column.

| # | Variable | Label | Type | Role | Usage Restrictions |
|---|----------|-------|------|------|--------------------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | |
| 3 | TSSEQ | Sequence Number | Num | Identifier | |
| 4 | TSGRPID | Group ID | Char | Identifier | |
| 5 | TSPARMCD | Trial Summary Parameter Short Name | Char | Topic | |
| 6 | TSPARM | Trial Summary Parameter | Char | Synonym Qualifier (TSPARMCD) | |
| 7 | TSVAL | Parameter Value | Char | Result Qualifier | |
| 8 | TSVALNF | Parameter Null Flavor | Char | Result Qualifier | |
| 9 | TSVALCD | Parameter Value Code | Char | Result Qualifier | Not in nonclinical trials |
| 10 | TSVCDREF | Name of the Reference Terminology | Char | Result Qualifier | Not in nonclinical trials |
| 11 | TSVCDVER | Version of the Reference Terminology | Char | Result Qualifier | Not in nonclinical trials |

### 5.1.7 Challenge Agent Characterization (AC)

The Challenge Agent Characterization dataset allows the sponsor to provide information about challenge agents used in a trial in a structured format. Each record in the Challenge Agent Characterization dataset contains a parameter (a characteristic of the challenge agent) and its value.

**Challenge Agent Characterization—One Record per Challenge Agent Characterization Parameter Instance**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | ACSEQ | Sequence Number | Num | Identifier |
| 4 | ACGRPID | Group ID | Char | Identifier |
| 5 | ACPARMCD | Challenge Agent Parameter Short Name | Char | Topic |
| 6 | ACPARM | Challenge Agent Parameter | Char | Synonym Qualifier (ACPARMCD) |
| 7 | ACVAL | Parameter Value | Char | Result Qualifier |
| 8 | ACVALU | Parameter Units | Char | Variable Qualifier (ACVAL) |
| 9 | ACVALNF | Parameter Null Flavor | Char | Result Qualifier |
| 10 | ACVALCD | Parameter Value Code | Char | Result Qualifier |
| 11 | ACVCDREF | Name of the Reference Terminology | Char | Result Qualifier |
| 12 | ACVCDVER | Version of the Reference Terminology | Char | Result Qualifier |

---

## 5.2 Study References

There are occasions when it is necessary to establish study-specific identifiers that will be used in subject data. Two such situations have been identified thus far:

- Identifiers for devices
- Identifiers for non-host organisms

### 5.2.1 Device Identifiers Dataset (DI)

> KB note (not in SDTM v2.0): **Structure:** One record per device attribute per device

The identity of a device is established by means of a number of parameters, then assigned an identifier. The parameters used for identification of a device depend on the kind of device and the need of the study to distinguish among devices.

**Device Identifiers Dataset**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | SPDEVID | Sponsor Device Identifier | Char | Identifier |
| 4 | DISEQ | Sequence Number | Num | Identifier |
| 5 | DIPARMCD | Device Identifier Element Short Name | Char | Topic |
| 6 | DIPARM | Device Identifier Element Name | Char | Synonym Qualifier (DIPARMCD) |
| 7 | DIVAL | Device Identifier Element Value | Char | Result Qualifier |

**Concept Map. Relationships Between Device Identifier Variables**

> KB note (not in SDTM v2.0): Mermaid rendering of the PDF figure "Concept Map. Relationships Between Device Identifier Variables" (p62).

```mermaid
graph TD
    Study["Study"]
    Device["Device"]
    IC["Identifying Characteristic"]
    ID["identifier (SPDEVID)"]
    PARAM["parameter (DIPARM, DIPARMCD)"]
    VAL["value (DIVAL)"]

    Study -->|involves| Device
    Device -->|"has one or more"| IC
    Device -->|has| ID
    IC -->|"is represented using"| PARAM
    PARAM -->|has| VAL
```

### 5.2.2 Non-host Organism Identifiers Dataset (OI)

> KB note (not in SDTM v2.0): **Structure:** One record per taxon per non-host organism

The identity of a non-host organism is established by means of a number of *taxa* (categories used to classify living things), then assigned an identifier. The taxa used for identification of a non-host organism depend on the kind of organism and the needs of the study to distinguish among organisms.

**Non-host Organism Identifiers Dataset**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | NHOID | Non-Host Organism Identifier | Char | Identifier |
| 4 | OISEQ | Sequence Number | Num | Identifier |
| 5 | OIPARMCD | Non-Host Organism ID Element Short Name | Char | Topic |
| 6 | OIPARM | Non-Host Organism ID Element Name | Char | Synonym Qualifier (OIPARMCD) |
| 7 | OIVAL | Non-Host Organism ID Element Value | Char | Result Qualifier |

**Concept Map. Relationships Between Non-host Organism Identifier Variables**

> KB note (not in SDTM v2.0): Mermaid rendering of the PDF figure "Concept Map. Relationships Between Non-host Organism Identifier Variables" (p63).

```mermaid
graph TD
    Study["Study"]
    NHO["Non-Host Organism"]
    Taxon["Taxon"]
    ID["identifier (NHOID)"]
    PARAM["parameter (OIPARM, OIPARMCD)"]
    VAL["value (OIVAL)"]

    Study -->|involves| NHO
    NHO -->|"has one or more"| Taxon
    NHO -->|has| ID
    Taxon -->|"is represented using"| PARAM
    PARAM -->|has| VAL
```

## Source: `model/06_relationship_datasets.md`

# SDTM v2.0 — Chapter 6: Datasets for Representing Relationships

Source: SDTM v2.0, Sections 6.1-6.7 (Pages 64-69)

## 6 Datasets for Representing Relationships

There are many occasions when it is necessary or desirable to represent relationships among datasets or records. The SDTM includes the following relationship datasets:

- Related Records Dataset, which represents 2 types of relationships:
  - A relationship between independent records (usually in separate datasets) for a subject (e.g., a concomitant medication taken to treat an adverse event)
  - A relationship between 2 (or more) datasets where records of 1 (or more) dataset(s) are related to record(s) in another dataset (or datasets)
- Supplemental Qualifiers Dataset, which represents dependent relationships where data that cannot be represented by a standard variable within a general-observation class dataset record (or records) can be related back to that record
- Pool Definition Dataset, which represents relationships between a subject and a pool of subjects
- Related Subjects Dataset, which represents relationships between study subjects other than membership in a pool.
- Associated Persons Relationships Dataset, which represents relationships between associated person(s) and study subjects
- Device-subject Relationships Dataset, which represents relationships between devices and study subjects
- Related Specimens Dataset, which represents relationships between collected specimens and specimens derived from them

The implementation guides define specific details and examples for each of these relationships.

---

## 6.1 Related Records Dataset (RELREC)

> KB note (not in SDTM v2.0): **Structure:** One record per related record, group of records, or dataset
>
> The Related Records dataset describes relationships between records within a domain, between records across domains, or between entire datasets.

### Variables (10 variables)

**RELREC Dataset**

> KB note (not in SDTM v2.0): the Notes cells of USUBJID and POOLID in the table below are KB-authored; these PDF Notes cells are blank.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | RDOMAIN | Related Domain Abbreviation | Char | Identifier | 2-character abbreviation for the domain of the parent record(s). |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | Null for dataset-level relationships |
| 4 | APID | Associated Persons Identifier | Char | Identifier | Identifier for a single associated person, a group of associated persons, or a pool of associated persons. If APID identifies a pool, POOLDEF records must exist for each associated person (see Section 6.3, Pool Definition Dataset, and Section 4, Associated Persons Data). |
| 5 | POOLID | Pool Identifier | Char | Identifier | For pooled subject data |
| 6 | SPDEVID | Sponsor Device Identifier | Char | Identifier | |
| 7 | IDVAR | Identifying Variable | Char | Identifier | Name of the identifying variable in the general-observation-class dataset that identifies the related record(s). |
| 8 | IDVARVAL | Identifying Variable Value | Char | Identifier | Value of identifying variable described in IDVAR. If --SEQ is the variable being used to describe this record, then the value of --SEQ is entered here. |
| 9 | RELTYPE | Relationship Type | Char | Record Qualifier | Identifies the hierarchical level of the records in the relationship. Values should be either ONE or MANY. However, values are only necessary when identifying a relationship between datasets. |
| 10 | RELID | Relationship Identifier | Char | Record Qualifier | RELID value should be unique within the ID variable (e.g., USUBJID, APID, POOLID, SPDEVID) that is the subject of the relationship. All records with this ID variable that have the same RELID are considered related/associated. RELID can be any value the sponsor chooses, and is only meaningful within the RELREC dataset to identify the related/associated Domain records. |

> See [ch08_relationships.md §8.3.1](../chapters/ch08_relationships.md#831-relrec-dataset-relationship-example) for the dataset-level RELTYPE combinations (SDTMIG v3.4).

---

## 6.2 Supplemental Qualifiers Dataset (SUPP--)

For information on the naming of supplemental qualifier datasets, see the SDTMIG, SENDIG, and SDTMIG-AP.

> KB note (not in SDTM v2.0): **Structure:** One record per supplemental qualifier per related parent domain record(s)
>
> The Supplemental Qualifiers datasets provide a mechanism for including non-standard variables that cannot be accommodated in the standard domain datasets.

### Variables (13 variables)

**SUPP-- Dataset**

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | RDOMAIN | Related Domain Abbreviation | Char | Identifier | 2-character abbreviation for the domain of the parent record(s). |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 4 | APID | Associated Persons Identifier | Char | Identifier | Identifier for a single associated person, a group of associated persons, or a pool of associated persons. If APID identifies a pool, POOLDEF records must exist for each associated person (see Section 6.3, Pool Definition Dataset, and Section 4, Associated Persons Data). |
| 5 | POOLID | Pool Identifier | Char | Identifier | |
| 6 | SPDEVID | Sponsor Device Identifier | Char | Identifier | |
| 7 | IDVAR | Identifying Variable | Char | Identifier | Identifying variable in the parent dataset that identifies the related record(s). |
| 8 | IDVARVAL | Identifying Variable Value | Char | Identifier | Value of identifying variable of the parent record(s). |
| 9 | QNAM | Qualifier Variable Name | Char | Topic | The short name of the qualifier variable, which is used as a column name in a domain view with data from the parent domain. The value in QNAM cannot be longer than 8 characters, nor can it start with a number (e.g., "1TEST"). QNAM cannot contain characters other than letters, numbers, or underscores. This will often be the column name in the sponsor's operational dataset. QNAM should not be the name of any standard ADaM variable. |
| 10 | QLABEL | Qualifier Variable Label | Char | Synonym Qualifier (QNAM) | This is the long name or label associated with QNAM. The value in QLABEL cannot be longer than 40 characters. This will often be the column label in the sponsor's original dataset. |
| 11 | QVAL | Data Value | Char | Result Qualifier | Result of, response to, or value associated with QNAM. A value for this column is required; no records can be in a SUPP-- dataset with a null value for QVAL. |
| 12 | QORIG | Origin | Char | Record Qualifier | Because QVAL can represent a mixture of collected (on a CRF), derived, or assigned items, QORIG is used to indicate the origin of this data. |
| 13 | QEVAL | Evaluator | Char | Record Qualifier | Used only for results that are subjective (e.g., assigned by a person or a group). Should be null for records that contain objectively collected or derived data. |

### Naming Convention

> KB note (not in SDTM v2.0): Separate Supplemental Qualifier datasets of the form `supp--.xpt` are required (e.g., `suppae.xpt`, `suppcm.xpt`). The RDOMAIN variable identifies which parent domain the supplemental data belongs to.

---

## 6.3 Pool Definition Dataset (POOLDEF)

This dataset identifies individual subjects included in a pool of subjects for which a single observation record (pool level) is captured.

> KB note (not in SDTM v2.0): **Structure:** One record per pooled subject per pool

**POOLDEF Dataset**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | POOLID | Pool Identifier | Char | Identifier |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier |
| 4 | APID | Associated Persons Identifier | Char | Identifier |

---

## 6.4 Related Subjects Dataset (RELSUB)

Some studies include subjects who are related to each other, and in some cases it is important to record those relationships. Studies in which pregnant women are treated and both the mother and her child(ren) are study subjects are the most common case in which relationships between subjects are collected. There are also studies of genetically based diseases where subjects who are related to each other are enrolled, and the relationships between subjects are recorded.

> KB note (not in SDTM v2.0): **Structure:** One record per relationship per subject

**RELSUB Dataset**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | USUBJID | Unique Subject Identifier | Char | Identifier |
| 3 | POOLID | Pool Identifier | Char | Identifier |
| 4 | RSUBJID | Related Subject or Pool Identifier | Char | Identifier |
| 5 | SREL | Subject Relationship | Char | Record Qualifier |

---

## 6.5 Device-subject Relationships Dataset (DR)

The Device-subject Relationships (DR) domain is a special-purpose domain that links each subject to the associated devices. Information in this domain may have been collected and submitted in other domains (e.g., Device Exposure, Device Tracking and Disposition, Device Events). This domain, however, provides a single, consistent location to find the relationship between a subject and a device, regardless of the device or the domain in which subject-related data may have been collected or submitted.

> KB note (not in SDTM v2.0): **Structure:** One record per device-subject relationship

**Device-subject Relationships Dataset**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier |
| 4 | SPDEVID | Sponsor Device Identifier | Char | Identifier |

---

## 6.6 Associated Persons Relationships (APRELSUB)

To justify collection of AP data, some sort of a relationship is necessary between the associated person and a study, a subject, or a device. However, a single value in SREL is inadequate to describe relationships to multiple subjects or devices and/or multiple relationships to a single subject or device. In such cases, the value MULTIPLE should appear in SREL. MULTIPLE may also appear in RSUBJID to describe relationships with multiple subjects. When other SDTM variables are populated with MULTIPLE, the multiple values are stored in supplemental qualifiers.

However, this approach has been found to be an indirect and cumbersome way to handle multiple associated person-subject relationships. In addition, when there is AP data in multiple domains, the supplemental qualifier approach would require the same set of supplemental qualifiers to be repeated for each domain. The APRELSUB dataset, which parallels the structure of the RELSUB dataset, was created as a more efficient and simpler way to record these multiple relationships. The APRELSUB dataset is required for studies in which SREL values of MULTIPLE appear, but would not be needed if each associated person has only 1 relationship to a study, a subject, or a device.

> KB note (not in SDTM v2.0): **Structure:** One record per associated person relationship

**APRELSUB Dataset**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | APID | Associated Persons Identifier | Char | Identifier |
| 3 | RSUBJID | Related Subject or Pool Identifier | Char | Identifier |
| 4 | RDEVID | Related Device Identifier | Char | Identifier |
| 5 | SREL | Subject, Device, or Study Relationship | Char | Record Qualifier |

---

## 6.7 Related Specimens Dataset (RELSPEC)

> KB note (not in SDTM v2.0): **Structure:** One record per specimen identifier per subject
>
> Describes relationships between specimens, enabling representation of specimen lineage (e.g., parent specimen to derived aliquots or processed specimens).

**RELSPEC Dataset**

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 3 | REFID | Reference ID | Char | Identifier | |
| 4 | SPEC | Specimen Type | Char | Variable Qualifier (REFID) | |
| 5 | PARENT | Specimen Parent | Char | Identifier | Identifies the REFID of the parent of a specimen to support tracking its genealogy. |
| 6 | LEVEL | Specimen Level | Num | Variable Qualifier (REFID) | Identifies the generation number of the sample where the collected sample is considered the first generation. |

> See [01_concepts_and_terms.md#changes-to-datasets-and-variables](01_concepts_and_terms.md#changes-to-datasets-and-variables) for the addition of RELSPEC in SDTM v2.0.

---

## Summary of Relationship Datasets

> KB note (not in SDTM v2.0): this summary table is KB-authored.

| Dataset | Code | Purpose | Subject-level? |
|---------|------|---------|----------------|
| Related Records | RELREC | Link records/datasets | Both |
| Supplemental Qualifiers | SUPP-- | Non-standard variables | Parent record (USUBJID, APID, POOLID, or SPDEVID) |
| Pool Definition | POOLDEF | Pool membership | Yes |
| Related Subjects | RELSUB | Subject relationships | Yes |
| Device-subject Relationships | DR | Device-subject links | Yes |
| AP Related Subjects | APRELSUB | AP-subject links | AP |
| Related Specimens | RELSPEC | Specimen lineage | Yes |

<!-- source: knowledge_base/model/01_concepts_and_terms.md -->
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

<!-- source: knowledge_base/model/02_observation_classes.md -->
# SDTM v2.0 — Sections 3-3.1: Study Subject Data; The General Observation Classes

Source: SDTM v2.0, Sections 3-3.1 (Pages 11-39)

## 3 Study Subject Data

Observations about study subjects are normally represented in a series of domains. A domain is defined as a collection of logically related observations with a common topic. The logic of the relationship may pertain to the scientific subject matter of the data or to its role in the trial. For example, "Subject 101 had an adverse event of mild nausea starting on study day 6" is an observation belonging to the Adverse Events (AE) domain in a clinical trial.

SDTM datasets that represent data about study subjects are of 2 types: general observation class datasets and special-purpose datasets. General observation class domains conform to general structures for 1 of 3 classes: findings, events, and interventions. The data for a study would generally include multiple domains in each general observation class. In contrast to general observation class models on which individual domains can be based, special-purpose domains are specified completely.

Domains based on the general observation classes are specified in SDTM implementation guides (see Section 1.2, Implementation Advice for this Model).

Each study subject domain dataset is distinguished by a unique 2-character code. This code, which is stored in the SDTM variable named DOMAIN, is used in the dataset name, as the value of the DOMAIN variable in that dataset, and as a prefix for most variable names in that dataset.

Domain codes are also used in RDOMAIN, a variable that is included in several relationship datasets and in the Comments special-purpose domain.

## 3.1 The General Observation Classes

The majority of observations collected during a study can be divided among 3 general observation classes: Interventions, Events, and Findings.

- The Interventions Observation Class represents investigational, therapeutic, and other treatments that are administered to or used by a subject (with some actual or expected physiological effect). This includes treatments specified by the study protocol (i.e., "exposure").
- The Events Observation Class represents planned protocol milestones such as randomization and study completion, and occurrences, conditions, or incidents independent of planned study evaluations occurring during the study (e.g., adverse events) or prior to the study (e.g., medical history).
- The Findings Observation Class represents observations resulting from planned evaluations to address specific tests or questions such as laboratory tests, electrocardiogram (ECG) testing, and questions listed on questionnaires. The Findings class also includes a subtype, Findings About, which is used to record findings related to observations in the Interventions or Events classes.

Datasets based on any of the general observation classes share a set of common identifier and timing variables (see Section 3.1.4, Identifiers for All Classes, and Section 3.1.5, Timing Variables for All Classes). As a general rule, any valid identifier or timing variable is permissible for use in any dataset based on a general observation class.

The SDTM is the foundation for many implementations. SDTM implementation guides specify particular domains based on the general observation classes. Domain specification tables in the implementation guides describe which variables must be included in the domain. Not all variables described in the tables in this document (SDTM tables) are appropriate for all domains in all implementations. The SDTM includes information on variables which are not to be used in human clinical trials. Refer to the implementation guides for specific information on any identifier or timing variables that are not allowed in a particular observation class domain.

In the tables in this document, the presence of 2 hyphens before the variable name (e.g., --TRT) is used to indicate the required use of a prefix based on the 2-character domain code. The domain code is used as a variable prefix to minimize the risk of difficulty when merging or joining domains for reporting purposes. The variable with 2 hyphens may be referred to as a "root" variable.

Domain-specific variables, a concept introduced in SDTM v1.5, are for use in a limited number of designated domains based on general observation classes and will be identified in the appropriate implementation guide. The variable names include the specific domain prefix. Domain-specific variables are included in the table of general observation class variables; the Usage Restrictions column of the table indicates the domains in which the variable is allowed.

In addition to the 3 general observation classes, a study will generally include a set of other special-purpose datasets; see Section 3.2, Special-purpose Domains.

## 3.1.1 The Interventions Observation Class

### Topic and Qualifier Variables (43 variables)

**Interventions—Topic and Qualifier Variables—One Record per Constant-dosing Interval or Intervention Episode**

> KB note (not in SDTM v2.0): The Key Notes column is KB-written: most cells quote or condense the PDF Definition, Notes, Examples and Usage Restrictions columns, and some cells add KB wording or example values not given in SDTM v2.0.

| # | Variable | Label | Type | Role | Key Notes |
|---|----------|-------|------|------|-----------|
| 1 | --TRT | Name of Treatment | Char | Topic | The reported name of the intervention drug, procedure, or therapy |
| 2 | --MODIFY | Modified Treatment Name | Char | Synonym Qualifier (--TRT) | Alteration to collected value for coding purposes |
| 3 | --DECOD | Standardized Treatment Name | Char | Synonym Qualifier (--TRT) | Equivalent to WHODrug generic drug name, SNOMED term, ICD-9 |
| 4 | --MOOD | Mood | Char | Record Qualifier | State applied to a record: "SCHEDULED", "PERFORMED" |
| 5 | --CAT | Category | Char | Grouping Qualifier | Grouping or classification of the topic |
| 6 | --SCAT | Subcategory | Char | Grouping Qualifier | Further grouping; category is in --CAT |
| 7 | --PRESP | Pre-Specified | Char | Variable Qualifier (--TRT) | Values: "Y" or null. Not in nonclinical trials |
| 8 | --OCCUR | Occurrence Indicator | Char | Record Qualifier | Whether a prespecified event or intervention has occurred |
| 9 | --REASOC | Reason for Occur Value | Char | Record Qualifier | --REASOC is the reason the intervention did or did not occur, according to the value in --OCCUR. This does not replace --INDC. |
| 10 | --STAT | Completion Status | Char | Record Qualifier | "NOT DONE" or null |
| 11 | --REASND | Reason Not Done | Char | Record Qualifier | Used with --STAT when value is "NOT DONE" |
| 12 | --CNTMOD | Contact Mode | Char | Record Qualifier | Way in which event, visit, or contact was conducted |
| 13 | --EPCHGI | Epi/Pandemic Related Change Indicator | Char | Record Qualifier | Whether intervention was changed due to epidemic or pandemic |
| 14 | --INDC | Indication | Char | Record Qualifier | Sign, symptom, or condition that is the basis for treatment initiation |
| 15 | --CLAS | Class | Char | Variable Qualifier (--TRT) | Standardized or dictionary-derived name for a grouping of drugs |
| 16 | --CLASCD | Class Code | Char | Variable Qualifier (--TRT) | Short sequence of characters to represent --CLAS |
| 17 | --DOSE | Dose | Num | Record Qualifier | Quantity of agent taken or absorbed at a single administration |
| 18 | --DOSTXT | Dose Description | Char | Record Qualifier | Textual description when --DOSE is not populated. E.g., "200-400" |
| 19 | --DOSU | Dose Units | Char | Variable Qualifier (--DOSE/--DOSTXT/--DOSTOT) | Unit of measure: "ng", "mg", "mg/kg" |
| 20 | --TDOSD | Toxic/Physiologic Dose Descr | Char | Record Qualifier | E.g., "LD50", "ED90" |
| 21 | --FTDOSD | Factor for Toxic/Physiologic Dose Descr | Num | Variable Qualifier (--TDOSD) | The quantity given for the multiplier of --TDOSD. |
| 22 | --DOSFRM | Dose Form | Char | Variable Qualifier (--TRT) | "TABLET", "CAPSULE" |
| 23 | --DOSFRQ | Dosing Frequency per Interval | Char | Record Qualifier | "Q2H", "QD", "PRN" |
| 24 | --DOSTOT | Total Daily Dose | Num | Record Qualifier | Uses units in --DOSU |
| 25 | --DOSRGM | Intended Dose Regimen | Char | Record Qualifier | "TWO WEEKS ON, TWO WEEKS OFF" |
| 26 | --ROUTE | Route of Administration | Char | Record Qualifier | "ORAL", "INTRAVENOUS" |
| 27 | --LOT | Lot Number | Char | Record Qualifier | Identifier assigned by manufacturer or distributor |
| 28 | --LOC | Location of Administration | Char | Record Qualifier | "ARM" for an injection site |
| 29 | --METHOD | Method of Administration | Char | Record Qualifier | "INFUSION" when ROUTE is "INTRAVENOUS". Not in human clinical trials; EX domain only |
| 30 | --LAT | Laterality | Char | Variable Qualifier (--LOC) | "RIGHT", "LEFT", "BILATERAL" |
| 31 | --DIR | Directionality | Char | Variable Qualifier (--LOC) | "ANTERIOR", "LOWER", "PROXIMAL" |
| 32 | --PORTOT | Portion or Totality | Char | Variable Qualifier (--LOC) | "ENTIRE", "SINGLE", "SEGMENT", "MANY" |
| 33 | --FAST | Fasting Status | Char | Record Qualifier | "Y", "N", "U", or null if not relevant |
| 34 | --PSTRG | Pharmaceutical Strength | Num | Record Qualifier | Amount of active ingredient: "50", "300" |
| 35 | --PSTRGU | Pharmaceutical Strength Units | Char | Variable Qualifier (--PSTRG) | "mg/TABLET", "mg/mL" |
| 36 | --TRTV | Treatment Vehicle | Char | Record Qualifier | Carrier or inert medium: "SALINE" |
| 37 | --VAMT | Treatment Vehicle Amount | Num | Record Qualifier | Amount of the prepared product (treatment plus vehicle) administered. Note: Should not be diluent amount alone. |
| 38 | --VAMTU | Treatment Vehicle Amount Units | Char | Variable Qualifier (--VAMT) | "mL", "mg" |
| 39 | --ADJ | Reason for Dose Adjustment | Char | Record Qualifier | "ADVERSE EVENT", "INSUFFICIENT RESPONSE" |
| 40 | --RSDISC | Reason for Treatment Discontinuation | Char | Record Qualifier | Reason the treatment was discontinued |
| 41 | --USCHFL | Unscheduled Flag | Char | Record Qualifier | "Y" or null. Not in human clinical trials |
| 42 | --RSTIND | Restraint Indicator | Char | Record Qualifier | Whether animal subject was restrained. Not in human clinical trials |
| 43 | --RSTMOD | Restraint Mode | Char | Record Qualifier | Physical and/or chemical restraint. Not in human clinical trials |

## 3.1.2 The Events Observation Class

### Topic and Qualifier Variables (56 variables)

**Events—Topic and Qualifier Variables—One Record per Event**

> KB note (not in SDTM v2.0): The Key Notes column is KB-written: most cells quote or condense the PDF Definition, Notes, Examples and Usage Restrictions columns, and some cells add KB wording or example values not given in SDTM v2.0.

| # | Variable | Label | Type | Role | Key Notes |
|---|----------|-------|------|------|-----------|
| 1 | --TERM | Reported Term | Char | Topic | The collected name for an event observation |
| 2 | --MODIFY | Modified Reported Term | Char | Synonym Qualifier (--TERM) | Alteration to collected value for coding purposes |
| 3 | --LLT | Lowest Level Term | Char | Variable Qualifier (--TERM) | Lowest-level term from MedDRA. Not in nonclinical trials |
| 4 | --LLTCD | Lowest Level Term Code | Num | Variable Qualifier (--LLT) | Lowest-level code from MedDRA. Not in nonclinical trials |
| 5 | --DECOD | Dictionary-Derived Term | Char | Synonym Qualifier (--TERM) | Equivalent to Preferred Term ("PT" in MedDRA) |
| 6 | --EVDTYP | Medical History Event Date Type | Char | Variable Qualifier (--STDTC/--ENDTC) | "DIAGNOSIS", "SYMPTOM ONSET", "DISEASE RELAPSE". MH domain only |
| 7 | --PTCD | Preferred Term Code | Num | Variable Qualifier (--DECOD) | Preferred term code from MedDRA. Not in nonclinical trials |
| 8 | --HLT | High Level Term | Char | Variable Qualifier (--TERM) | High-level term from MedDRA. Not in nonclinical trials |
| 9 | --HLTCD | High Level Term Code | Num | Variable Qualifier (--HLT) | Not in nonclinical trials |
| 10 | --HLGT | High Level Group Term | Char | Variable Qualifier (--TERM) | Not in nonclinical trials |
| 11 | --HLGTCD | High Level Group Term Code | Num | Variable Qualifier (--HLGT) | Not in nonclinical trials |
| 12 | --CAT | Category | Char | Grouping Qualifier | Grouping or classification |
| 13 | --SCAT | Subcategory | Char | Grouping Qualifier | Further grouping; category is in --CAT |
| 14 | --PRESP | Pre-Specified | Char | Variable Qualifier (--TERM) | "Y" for prespecified events, null for spontaneously reported |
| 15 | --OCCUR | Occurrence Indicator | Char | Record Qualifier | Not in AE domain |
| 16 | --REASOC | Reason for Occur Value | Char | Record Qualifier | Not in AE domain |
| 17 | --STAT | Completion Status | Char | Record Qualifier | Not in AE domain |
| 18 | --REASND | Reason Not Done | Char | Record Qualifier | Not in AE domain |
| 19 | --BODSYS | Body System or Organ Class | Char | Record Qualifier | "GASTROINTESTINAL DISORDERS" |
| 20 | --BDSYCD | Body System or Organ Class Code | Num | Variable Qualifier (--BODSYS) | MedDRA SOC code. Not in nonclinical trials |
| 21 | --SOC | Primary System Organ Class | Char | Variable Qualifier (--TERM) | SOC from MedDRA. Not in nonclinical trials |
| 22 | --SOCCD | Primary System Organ Class Code | Num | Variable Qualifier (--SOC) | Not in nonclinical trials |
| 23 | --CNTMOD | Contact Mode | Char | Record Qualifier | "IN PERSON", "TELEPHONE", "IVRS" |
| 24 | --EPCHGI | Epi/Pandemic Related Change Indicator | Char | Record Qualifier | |
| 25 | --LOC | Location of Event | Char | Record Qualifier | "ARM" for skin rash |
| 26 | --LAT | Laterality | Char | Variable Qualifier (--LOC) | "RIGHT", "LEFT", "BILATERAL" |
| 27 | --DIR | Directionality | Char | Variable Qualifier (--LOC) | "ANTERIOR", "LOWER", "PROXIMAL" |
| 28 | --PORTOT | Portion or Totality | Char | Variable Qualifier (--LOC) | "ENTIRE", "SINGLE", "SEGMENT", "MANY" |
| 29 | --PARTY | Accountable Party | Char | Record Qualifier | Not in nonclinical trials |
| 30 | --PRTYID | Identification of Accountable Party | Char | Variable Qualifier (--PARTY) | Not in nonclinical trials |
| 31 | --SEV | Severity/Intensity | Char | Record Qualifier | "MILD", "MODERATE", "SEVERE" |
| 32 | --SER | Serious Event | Char | Record Qualifier | "Y" and "N" |
| 33 | --ACN | Action Taken with Study Treatment | Char | Record Qualifier | "DOSE INCREASED", "DOSE NOT CHANGED" |
| 34 | --ACNOTH | Other Action Taken | Char | Record Qualifier | Action unrelated to study treatment |
| 35 | --ACNDEV | Action Taken with Device | Char | Record Qualifier | An action taken with a device as the result of the event. |
| 36 | --REL | Causality | Char | Record Qualifier | "NOT RELATED", "UNLIKELY RELATED", "POSSIBLY RELATED", "RELATED" |
| 37 | --RLDEV | Relationship of Event to Device | Char | Record Qualifier | "CAUSAL", "UNLIKELY" |
| 38 | --RELNST | Relationship to Non-Study Treatment | Char | Record Qualifier | "MORE LIKELY RELATED TO ASPIRIN USE" |
| 39 | --PATT | Pattern of Event | Char | Record Qualifier | "INTERMITTENT", "CONTINUOUS", "SINGLE EVENT" |
| 40 | --OUT | Outcome of Event | Char | Record Qualifier | "RECOVERED/RESOLVED", "FATAL" |
| 41 | --SCAN | Involves Cancer | Char | Record Qualifier | "Y", "N", and null. Not in nonclinical trials |
| 42 | --SCONG | Congenital Anomaly or Birth Defect | Char | Record Qualifier | "Y", "N", and null. Not in nonclinical trials |
| 43 | --SDISAB | Persist or Signif Disability/Incapacity | Char | Record Qualifier | Not in nonclinical trials |
| 44 | --SDTH | Results in Death | Char | Record Qualifier | Not in nonclinical trials |
| 45 | --SHOSP | Requires or Prolongs Hospitalization | Char | Record Qualifier | Not in nonclinical trials |
| 46 | --SLIFE | Is Life Threatening | Char | Record Qualifier | Not in nonclinical trials |
| 47 | --SOD | Occurred with Overdose | Char | Record Qualifier | Not in nonclinical trials |
| 48 | --SMIE | Other Medically Important Serious Event | Char | Record Qualifier | Not in nonclinical trials |
| 49 | --SINTV | Needs Intervention to Prevent Impairment | Char | Record Qualifier | AE domain only; for medical device-related trials |
| 50 | --UNANT | Unanticipated Adverse Device Effect | Char | Record Qualifier | AE domain only |
| 51 | --RLPRT | Rel of AE to Device-Related Procedure | Char | Record Qualifier | AE domain only. "CAUSAL", "UNLIKELY" |
| 52 | --RLPRC | Rel of AE to Non-Dev-Rel Study Activity | Char | Record Qualifier | AE domain only. "CAUSAL", "UNLIKELY" |
| 53 | --CONTRT | Concomitant or Additional Trtmnt Given | Char | Record Qualifier | "Y", "N", and null |
| 54 | --TOX | Toxicity | Char | Variable Qualifier (--TOXGR) | An NCI CTCAE Short Name |
| 55 | --TOXGR | Toxicity Grade | Char | Record Qualifier | A toxicity grade from NCI CTCAE |
| 56 | --USCHFL | Unscheduled Flag | Char | Record Qualifier | Not in human clinical trials |

## 3.1.3 The Findings Observation Class

### Topic and Qualifier Variables (100 variables)

> KB note (not in SDTM v2.0): The Findings class has the largest number of variables due to the wide range of measurement types it supports.

**Findings—Topic and Qualifier Variables—One Record per Finding**

> KB note (not in SDTM v2.0): The Key Notes column is KB-written: most cells quote or condense the PDF Definition, Notes, Examples and Usage Restrictions columns, and some cells add KB wording or example values not given in SDTM v2.0. Cells that state only a domain restriction quote the PDF Usage Restrictions column; a blank cell means the PDF Usage Restrictions column is also blank.

| # | Variable | Label | Type | Role | Key Notes |
|---|----------|-------|------|------|-----------|
| 1 | --TESTCD | Short Name of Measurement, Test, or Exam | Char | Topic |  |
| 2 | --TEST | Name of Measurement, Test, or Exam | Char | Synonym Qualifier (--TESTCD) |  |
| 3 | --SBMRKS | Sublineage Marker String | Char | Variable Qualifier (--TESTCD) | CP domain only |
| 4 | --CELSTA | Cell State | Char | Variable Qualifier (--TESTCD) | CP domain only |
| 5 | --CSMRKS | Cell State Marker String | Char | Variable Qualifier (--TESTCD) | CP domain only |
| 6 | --CNTMOD | Contact Mode | Char | Record Qualifier |  |
| 7 | --EPCHGI | Epi/Pandemic Related Change Indicator | Char | Record Qualifier |  |
| 8 | --TSTCND | Test Condition | Char | Variable Qualifier (--TESTCD) | CP, IS, and LB domains only |
| 9 | --CNDAGT | Test Condition Agent | Char | Record Qualifier | CP, IS, and LB domains only |
| 10 | --BDAGNT | Binding Agent | Char | Variable Qualifier (--TESTCD) | CP, IS, and LB domains only |
| 11 | --ABCLID | Antibody Clone Identifier | Char | Record Qualifier | CP domain only |
| 12 | --MRKSTR | Marker String | Char | Record Qualifier | CP domain only |
| 13 | --GATE | Gate | Char | Record Qualifier | CP domain only |
| 14 | --GATDEF | Gate Definition | Char | Record Qualifier | CP domain only |
| 15 | --TSTOPO | Test Operational Objective | Char | Variable Qualifier (--TESTCD) |  |
| 16 | --MSCBCE | Molecule Secreted by Cells | Char | Variable Qualifier (--TESTCD) | IS domain only |
| 17 | --AGENT | Agent Name | Char | Record Qualifier | MS Domain only |
| 18 | --CONC | Agent Concentration | Num | Variable Qualifier (--AGENT) | MS Domain only |
| 19 | --CONCU | Agent Concentration Units | Char | Variable Qualifier (--CONC) | MS Domain only |
| 20 | --MODIFY | Modified Result Term | Char | Synonym Qualifier (--ORRES) |  |
| 21 | --TSTDTL | Measurement, Test, or Examination Detail | Char | Variable Qualifier (--TESTCD) |  |
| 22 | --SPTSTD | Sponsor Test Description | Char | Record Qualifier | CP domain only |
| 23 | --CAT | Category | Char | Grouping Qualifier |  |
| 24 | --SCAT | Subcategory | Char | Grouping Qualifier |  |
| 25 | --TSTPNL | Test Panel | Char | Grouping Qualifier | CP domain only |
| 26 | --POS | Position of Subject During Observation | Char | Record Qualifier |  |
| 27 | --BODSYS | Body System or Organ Class | Char | Record Qualifier |  |
| 28 | --ORRES | Result or Finding in Original Units | Char | Result Qualifier | Original collected result |
| 29 | --ORRESU | Original Units | Char | Variable Qualifier (--ORRES/--ORNRLO/--ORNRHI/--ORREF) |  |
| 30 | --RESSCL | Result Scale | Char | Record Qualifier |  |
| 31 | --RESTYP | Result Type | Char | Record Qualifier |  |
| 32 | --COLSRT | Collected Summary Result Type | Char | Variable Qualifier (--TESTCD) |  |
| 33 | --ORNRLO | Normal Range Lower Limit-Original Units | Char | Variable Qualifier (--ORRES) | Original units |
| 34 | --ORNRHI | Normal Range Upper Limit-Original Units | Char | Variable Qualifier (--ORRES) | Original units |
| 35 | --ORREF | Reference Result in Original Units | Char | Variable Qualifier (--ORRES) |  |
| 36 | --LLOD | Lower Limit of Detection | Char | Variable Qualifier (--TESTCD) |  |
| 37 | --STRESC | Result or Finding in Standard Format | Char | Result Qualifier | Standardized result |
| 38 | --IMPLBL | Implantation Site Label | Char | Record Qualifier | Not in human clinical trials; IC Domain only |
| 39 | --STRESN | Numeric Result/Finding in Standard Units | Num | Result Qualifier | Numeric standardized result |
| 40 | --STRESU | Standard Units | Char | Variable Qualifier (--STRESC/--STRESN/--STNRLO/--STNRHI/--STREFC/--STREFN/--LLOQ/--ULOQ) |  |
| 41 | --STNRLO | Normal Range Lower Limit-Standard Units | Num | Variable Qualifier (--STRESC/--STRESN) | Standard units |
| 42 | --STNRHI | Normal Range Upper Limit-Standard Units | Num | Variable Qualifier (--STRESC/--STRESN) | Standard units |
| 43 | --STNRC | Normal Range for Character Results | Char | Variable Qualifier (--STRESC) | Char reference range |
| 44 | --STREFC | Reference Result in Standard Format | Char | Variable Qualifier (--STRESC) |  |
| 45 | --STREFN | Numeric Reference Result in Std Units | Num | Variable Qualifier (--STRESN) |  |
| 46 | --NRIND | Normal/Reference Range Indicator | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | "NORMAL", "HIGH", "LOW" |
| 47 | --RESCAT | Result Category | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) |  |
| 48 | --INHERT | Inheritability | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 49 | --GENREF | Genome Reference | Char | Variable Qualifier (--METHOD) | GF domain only |
| 50 | --CHROM | Chromosome Identifier | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 51 | --SYM | Genomic Symbol | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 52 | --SYMTYP | Genomic Symbol Type | Char | Variable Qualifier (--SYM) | GF domain only |
| 53 | --GENLOC | Genetic Location | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 54 | --GENSR | Genetic Sub-Region | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 55 | --SEQID | Sequence Identifier | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 56 | --PVRID | Published Variant Identifier | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 57 | --COPYID | Copy Identifier | Char | Variable Qualifier (--ORRES/--STRESC/--STRESN) | GF domain only |
| 58 | --CHRON | Chronicity of Finding | Char | Variable Qualifier (--STRESC) |  |
| 59 | --DISTR | Distribution Pattern of Finding | Char | Variable Qualifier (--STRESC) |  |
| 60 | --RESLOC | Result Location of Finding | Char | Record Qualifier | Not in human clinical trials |
| 61 | --STAT | Completion Status | Char | Record Qualifier |  |
| 62 | --REASND | Reason Not Done | Char | Record Qualifier |  |
| 63 | --XFN | External File Path | Char | Record Qualifier |  |
| 64 | --NAM | Laboratory/Vendor Name | Char | Record Qualifier |  |
| 65 | --LOINC | LOINC Code | Char | Record Qualifier |  |
| 66 | --SPEC | Specimen Material Type | Char | Record Qualifier | "BLOOD", "URINE", "TISSUE" |
| 67 | --ANTREG | Anatomical Region | Char | Variable Qualifier (--SPEC) |  |
| 68 | --SPCCND | Specimen Condition | Char | Record Qualifier | "HEMOLYZED", "LIPEMIC" |
| 69 | --SPCUFL | Specimen Usability for the Test | Char | Record Qualifier | The value will be "N" if the specimen is not usable, and null if the specimen is usable. |
| 70 | --LOC | Location Used for the Measurement | Char | Record Qualifier |  |
| 71 | --LAT | Laterality | Char | Variable Qualifier (--LOC/--SPEC) |  |
| 72 | --DIR | Directionality | Char | Variable Qualifier (--LOC/--SPEC) |  |
| 73 | --PORTOT | Portion or Totality | Char | Variable Qualifier (--LOC/--SPEC) |  |
| 74 | --METHOD | Method of Test or Examination | Char | Record Qualifier |  |
| 75 | --RUNID | Run ID | Char | Record Qualifier |  |
| 76 | --ANMETH | Analysis Method | Char | Record Qualifier |  |
| 77 | --TMTHSN | Test Method Sensitivity | Char | Record Qualifier |  |
| 78 | --LEAD | Lead Identified to Collect Measurements | Char | Record Qualifier |  |
| 79 | --CSTATE | Consciousness State | Char | Record Qualifier |  |
| 80 | --LOBXFL | Last Observation Before Exposure Flag | Char | Record Qualifier |  |
| 81 | --BLFL | Baseline Flag | Char | Record Qualifier |  |
| 82 | --FAST | Fasting Status | Char | Record Qualifier |  |
| 83 | --DRVFL | Derived Flag | Char | Record Qualifier |  |
| 84 | --EVAL | Evaluator | Char | Record Qualifier | Not in QS, FT, and clinical classifications use case of RS |
| 85 | --EVALID | Evaluator Identifier | Char | Variable Qualifier (--EVAL) | Not in QS, FT, and clinical classifications use case of RS |
| 86 | --ACPTFL | Accepted Record Flag | Char | Record Qualifier |  |
| 87 | --TOX | Toxicity | Char | Variable Qualifier (--TOXGR) |  |
| 88 | --TOXGR | Toxicity Grade | Char | Record Qualifier |  |
| 89 | --SEV | Severity/Intensity | Char | Record Qualifier |  |
| 90 | --CLSIG | Clinically Significant, Collected | Char | Record Qualifier |  |
| 91 | --DTHREL | Relationship to Death | Char | Record Qualifier | Not in human clinical trials |
| 92 | --LLOQ | Lower Limit of Quantitation | Num | Variable Qualifier (--STRESC/--STRESN) |  |
| 93 | --ULOQ | Upper Limit of Quantitation | Num | Variable Qualifier (--STRESC/--STRESN) |  |
| 94 | --REASPF | Reason Test Performed | Char | Record Qualifier |  |
| 95 | --EXCLFL | Exclude from Statistics | Char | Record Qualifier | Not in human clinical trials |
| 96 | --REASEX | Reason for Exclusion from Statistics | Char | Record Qualifier | Not in human clinical trials |
| 97 | --USCHFL | Unscheduled Flag | Char | Record Qualifier | Not in human clinical trials |
| 98 | --REPNUM | Repetition Number | Num | Record Qualifier |  |
| 99 | --RSTIND | Restraint Indicator | Char | Record Qualifier | Not in human clinical trials |
| 100 | --RSTMOD | Restraint Mode | Char | Record Qualifier | Not in human clinical trials |

### 3.1.3.1 Findings About Events or Interventions

Findings About Events or Interventions is a specialization of the Findings class that utilizes the Findings general observation class variables with the addition of the --OBJ variable, as described in the following table. The order of the --OBJ variable among Findings qualifiers is immediately after the --TEST variable.

**Findings About—Additional Qualifier Variables**

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | --OBJ | Object of the Observation | Char | Record Qualifier | Used in domains modeled as Findings About Events or Findings About Interventions. Describes the event or intervention whose property is being measured in --TESTCD/--TEST. |

## 3.1.4 Identifiers for All Classes

STUDYID, DOMAIN, and --SEQ are required in all domains based on one of the 3 general observation classes. Each general class domain must also include at least 1 of the following subject identifiers: USUBJID, SPDEVID, or POOLID.

All identifier variables are allowed for any domain based on one of the 3 general observation classes, unless otherwise noted in the Usage Restrictions.

**All Observation Classes—Identifiers**

> KB note (not in SDTM v2.0): The Notes column is KB-written: most cells quote or condense the PDF Definition, Notes, Examples and Usage Restrictions columns, and some cells add KB wording or example values not given in SDTM v2.0.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | Two-character abbreviation for the domain |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | Unique identifier for a subject across all studies for the submission |
| 4 | POOLID | Pool Identifier | Char | Identifier | Used for results that are not assignable to a specific subject |
| 5 | SPDEVID | Sponsor Device Identifier | Char | Identifier | |
| 6 | NHOID | Non-Host Organism Identifier | Char | Identifier | Sponsor-defined identifier for a non-host organism |
| 7 | FETUSID | Fetus Identifier | Char | Identifier | Not in human clinical trials |
| 8 | FOCID | Focus of Study-Specific Interest | Char | Identifier | Identification of a focus of study-specific interest |
| 9 | --SEQ | Sequence Number | Num | Identifier | Unique within STUDYID, USUBJID, and DOMAIN |
| 10 | --GRPID | Group ID | Char | Identifier | Used to tie together a block of related records |
| 11 | --REFID | Reference ID | Char | Identifier | Internal or external identifier (e.g., specimen ID, ECG ID) |
| 12 | --RECID | Invariant Record Identifier | Char | Identifier | Identifier for a record that is unique within a domain for a study and remains invariant through subsequent versions |
| 13 | --SPID | Sponsor-Defined Identifier | Char | Identifier | Sponsor-defined reference number |
| 14 | --LNKID | Link ID | Char | Identifier | Used with RELREC dataset-to-dataset linking |
| 15 | --LNKGRP | Link Group ID | Char | Identifier | Used with RELREC to link groups of records |
| 16 | --BEATNO | ECG Beat Number | Num | Identifier | EG Domain only |

## 3.1.5 Timing Variables for All Classes

The following timing variables are available for use in any domain based on one of the 3 general observation classes, except where restricted in the assumptions for the standard domain models in the implementation guides. See Section 3.2, Special-purpose Domains, for additional guidance relating to special-purpose domains.

**All Observation Classes—Timing Variables**

> KB note (not in SDTM v2.0): The PDF presents the 48 timing variables as one table; the KB splits it into the sub-tables below (row numbers follow the PDF).
>
> KB note (not in SDTM v2.0): In the timing sub-tables, the Notes column is KB-written: most cells quote or condense the PDF Format, Definition, Notes, Examples and Usage Restrictions columns, and some cells add KB wording or value lists not given in SDTM v2.0.

### Visit and Epoch Variables

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | VISITNUM | Visit Number | Num | Timing | Numeric version of VISIT for sorting |
| 2 | VISIT | Visit Name | Char | Timing | Protocol-defined visit name |
| 3 | VISITDY | Planned Study Day of Visit | Num | Timing | Protocol-defined study day |
| 4 | TAETORD | Planned Order of Element Within Arm | Num | Timing | Value for the element within the subject's assigned arm |
| 5 | EPOCH | Epoch | Char | Timing | Time period defined in the protocol with a study-specific purpose |
| 6 | RPHASE | Repro Phase | Char | Timing | Not in human clinical trials |
| 7 | RPPLDY | Planned Repro Phase Day of Observation | Num | Timing | Not in human clinical trials |
| 8 | RPPLSTDY | Planned Repro Phase Day of Obs Start | Num | Timing | Not in human clinical trials |
| 9 | RPPLENDY | Planned Repro Phase Day of Obs End | Num | Timing | Not in human clinical trials |

### Date/Time Variables

| # | Variable | Label | Type | Format | Role | Notes |
|---|----------|-------|------|--------|------|-------|
| 10 | --DTC | Date/Time of Collection | Char | ISO 8601 datetime or interval | Timing | Primary date/time for the observation |
| 11 | --STDTC | Start Date/Time of Observation | Char | ISO 8601 datetime or interval | Timing | Not in Findings class domains |
| 12 | --ENDTC | End Date/Time of Observation | Char | ISO 8601 datetime or interval | Timing |  |

### Study Day Variables

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 13 | --DY | Study Day of Visit/Collection/Exam | Num | Timing | Derived from --DTC and RFSTDTC |
| 14 | --STDY | Study Day of Start of Observation | Num | Timing | Not in Findings class domains |
| 15 | --ENDY | Study Day of End of Observation | Num | Timing |  |
| 16 | --NOMDY | Nominal Study Day for Tabulations | Num | Timing | Not in human clinical trials |
| 17 | --NOMLBL | Label for Nominal Study Day | Char | Timing | Not in human clinical trials |
| 18 | --RPDY | Actual Repro Phase Day of Observation | Num | Timing | Not in human clinical trials |
| 19 | --RPSTDY | Actual Repro Phase Day of Obs Start | Num | Timing | Not in human clinical trials |
| 20 | --RPENDY | Actual Repro Phase Day of Obs End | Num | Timing | Not in human clinical trials |
| 21 | --XDY | Day of Obs Relative to Exposure | Num | Timing | Derived relative to RFXSTDTC |
| 22 | --XSTDY | Start Day of Obs Relative to Exposure | Num | Timing | Not in Findings class domains |
| 23 | --XENDY | End Day of Obs Relative to Exposure | Num | Timing |  |
| 24 | --CHDY | Day of Obs Rel to Challenge Agent | Num | Timing | Derived relative to RFCSTDTC |
| 25 | --CHSTDY | Start Day of Obs Rel to Challenge Agent | Num | Timing | Not in Findings class domains |
| 26 | --CHENDY | End Day of Obs Rel to Challenge Agent | Num | Timing |  |
| 27 | --DUR | Collected Duration | Char | Timing | ISO 8601 duration |

### Time Point Variables

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 28 | --TPT | Planned Time Point Name | Char | Timing | Protocol-defined time point description |
| 29 | --TPTNUM | Planned Time Point Number | Num | Timing | Numeric version for sorting |
| 30 | --ELTM | Planned Elapsed Time from Time Point Ref | Char | Timing | ISO 8601 duration |
| 31 | --TPTREF | Time Point Reference | Char | Timing | Description of the reference point |
| 32 | --RFTDTC | Date/Time of Reference Time Point | Char | Timing | ISO 8601 |

### Relative Timing Variables

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 33 | --STRF | Start Relative to Reference Period | Char | Timing | BEFORE, DURING, DURING/AFTER, AFTER, UNKNOWN |
| 34 | --ENRF | End Relative to Reference Period | Char | Timing | Same values as --STRF |
| 35 | --EVLINT | Evaluation Interval | Char | Timing | ISO 8601 duration or interval |
| 36 | --EVINTX | Evaluation Interval Text | Char | Timing | Text description when interval cannot be represented in ISO 8601 |
| 37 | --STRTPT | Start Relative to Reference Time Point | Char | Timing | BEFORE, COINCIDENT, AFTER, UNKNOWN |
| 38 | --STTPT | Start Reference Time Point | Char | Timing | Text description of start anchor |
| 39 | --ENRTPT | End Relative to Reference Time Point | Char | Timing | BEFORE, COINCIDENT, AFTER, ONGOING, UNKNOWN |
| 40 | --ENTPT | End Reference Time Point | Char | Timing | Text description of end anchor |

### Disease Milestone Variables

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 41 | MIDS | Disease Milestone Instance Name | Char | Timing | Unique name of a disease milestone instance |
| 42 | RELMIDS | Temporal Relation to Milestone Instance | Char | Timing | How observation relates to MIDS |
| 43 | MIDSDTC | Disease Milestone Instance Date/Time | Char | Timing | Date/time of the disease milestone |

### Assessment Interval and Other Timing Variables

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 44 | --STINT | Planned Start of Assessment Interval | Char | Timing | ISO 8601 duration |
| 45 | --ENINT | Planned End of Assessment Interval | Char | Timing | ISO 8601 duration |
| 46 | --DETECT | Time in Days to Detection | Num | Timing | Not in human clinical trials |
| 47 | --PTFL | Point in Time Flag | Char | Timing | Only in Findings class specimen-based domains: BS, CP, GF, IS, LB, MB, MS, MI, PC, PP |
| 48 | --PDUR | Planned Duration | Char | Timing | Only in Findings class specimen-based domains: BS, CP, GF, IS, LB, MB, MS, MI, PC, PP |

<!-- source: knowledge_base/model/03_special_purpose_domains.md -->
# SDTM v2.0 — Chapter 3.2: Special-purpose Domains

Source: SDTM v2.0, Section 3.2 (Pages 40-49)

## Overview

### 3.2 Special-purpose Domains

In addition to the 3 general observation classes, a submission will generally include a set of other special-purpose datasets of specific standardized structures to represent additional important information. A Demographics special-purpose domain is included with human and animal studies (see Section 3.2.1, Demographics). Other special-purpose domains may be included.

## 3.2.1 Demographics

Each study must include 1 standardized set of observations in a specific structure; this is the Demographics domain described here. Demographics is the parent domain for all other observations for subjects and should be identified with the domain code of "DM". The DM domain describes the essential characteristics of the study subjects, and is used by reviewers for selecting subsets of subjects for analysis. The DM domain, as with other datasets, includes identifiers, a topic variable, timing variables, and qualifiers. See the respective implementation guides for further guidance regarding use of additional identifier and timing variables.

> KB note (not in SDTM v2.0): **Structure:** One record per subject

### Variables (38 variables)

**Subject Demographics Domain Variables**

> KB note (not in SDTM v2.0): The Notes column is KB-written: most cells quote or condense the PDF Format, Notes and Usage Restrictions columns, and some cells add KB wording or example values not given in SDTM v2.0.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "DM" |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 4 | SUBJID | Subject Identifier for the Study | Char | Topic | Subject identifier, which must be unique within the study |
| 5 | RFSTDTC | Subject Reference Start Date/Time | Char | Record Qualifier | Usually first dose date |
| 6 | RFENDTC | Subject Reference End Date/Time | Char | Record Qualifier | Usually equivalent to the date/time when a subject was determined to have ended the trial. |
| 7 | RFXSTDTC | Date/Time of First Study Treatment | Char | Record Qualifier | |
| 8 | RFXENDTC | Date/Time of Last Study Treatment | Char | Record Qualifier | |
| 9 | RFCSTDTC | Date/Time of First Challenge Agent Admin | Char | Record Qualifier | |
| 10 | RFCENDTC | Date/Time of Last Challenge Agent Admin | Char | Record Qualifier | |
| 11 | RFICDTC | Date/Time of Informed Consent | Char | Record Qualifier | Not in nonclinical trials |
| 12 | RFPENDTC | Date/Time of End of Participation | Char | Record Qualifier | Not in nonclinical trials |
| 13 | DTHDTC | Date/Time of Death | Char | Record Qualifier | Not in nonclinical trials |
| 14 | DTHFL | Subject Death Flag | Char | Record Qualifier | "Y" or null. Not in nonclinical trials |
| 15 | SITEID | Study Site Identifier | Char | Record Qualifier | |
| 16 | INVID | Investigator Identifier | Char | Record Qualifier | Not in nonclinical trials |
| 17 | INVNAM | Investigator Name | Char | Synonym Qualifier (INVID) | Not in nonclinical trials |
| 18 | BRTHDTC | Date/Time of Birth | Char | Record Qualifier | |
| 19 | AGE | Age | Num | Record Qualifier | May be derived as (RFSTDTC-BRTHDTC), but BRTHDTC may not be available in all cases (due to subject privacy concerns). |
| 20 | AGETXT | Age Text | Char | Record Qualifier | Used when exact age is unknown; e.g., "18-25" |
| 21 | AGEU | Age Units | Char | Variable Qualifier (AGE/AGETXT) | "YEARS", "MONTHS", "DAYS" |
| 22 | SEX | Sex | Char | Record Qualifier | Subject to controlled terminology |
| 23 | RACE | Race | Char | Record Qualifier | Not in nonclinical trials |
| 24 | ETHNIC | Ethnicity | Char | Record Qualifier | Not in nonclinical trials |
| 25 | SPECIES | Species | Char | Record Qualifier | **Not in human clinical trials** |
| 26 | STRAIN | Strain/Substrain | Char | Record Qualifier | **Not in human clinical trials** |
| 27 | SBSTRAIN | Strain/Substrain Details | Char | Variable Qualifier (STRAIN) | **Not in human clinical trials** |
| 28 | ARMCD | Planned Arm Code | Char | Record Qualifier | Short version of ARM |
| 29 | ARM | Description of Planned Arm | Char | Synonym Qualifier (ARMCD) | |
| 30 | ACTARMCD | Actual Arm Code | Char | Record Qualifier | Not in nonclinical trials |
| 31 | ACTARM | Description of Actual Arm | Char | Synonym Qualifier (ACTARMCD) | Not in nonclinical trials |
| 32 | ARMNRS | Reason Arm and/or Actual Arm is Null | Char | Record Qualifier | The reason why the actual arm variables are null or why both the planned and actual arm variables are null. |
| 33 | ACTARMUD | Description of Unplanned Actual Arm | Char | Record Qualifier | |
| 34 | SETCD | Set Code | Char | Record Qualifier | Use with extreme caution |
| 35 | RPATHCD | Planned Repro Path Code | Char | Record Qualifier | **Not in human clinical trials** |
| 36 | COUNTRY | Country | Char | Record Qualifier | ISO 3166-1 Alpha-3. Not in nonclinical trials |
| 37 | DMDTC | Date/Time of Collection | Char | Timing | |
| 38 | DMDY | Study Day of Collection | Num | Timing | |

### Key Reference Date Variables

> KB note (not in SDTM v2.0): This table is a KB summary of the reference date variables in the table above: the Description column repeats the PDF Variable Label, and the Typical Use column is KB-written (RFENDTC and RFPENDTC quote the PDF Notes column).

| Variable | Description | Typical Use |
|----------|-------------|-------------|
| RFSTDTC | Subject Reference Start Date/Time | Usually first dose; basis for study day calculation |
| RFENDTC | Subject Reference End Date/Time | Usually equivalent to the date/time when a subject was determined to have ended the trial. |
| RFXSTDTC | Date/Time of First Study Treatment | First exposure to study treatment |
| RFXENDTC | Date/Time of Last Study Treatment | Last exposure to study treatment |
| RFCSTDTC | Date/Time of First Challenge Agent Admin | First exposure to challenge agent |
| RFCENDTC | Date/Time of Last Challenge Agent Admin | Last exposure to challenge agent |
| RFICDTC | Date/Time of Informed Consent | Consent date |
| RFPENDTC | Date/Time of End of Participation | Should correspond to the last known date of contact. |

## 3.2.2 Comments

Comments are collected during the conduct of many studies. These are normally supplied by a principal investigator, but might also be collected from other sources such as central reviewers. When collected, comments should be submitted in a single Comments domain, defined here.

See the implementation guides for further guidance regarding use of additional identifier and timing variables.

> KB note (not in SDTM v2.0): **Structure:** One record per comment per subject (or per study). The Comments special-purpose domain is used to capture free-text comments that are not a part of normal domain data.

### Variables (15 variables)

**Comments Domain Variables**

| # | Variable | Label | Type | Role |
|---|----------|-------|------|------|
| 1 | STUDYID | Study Identifier | Char | Identifier |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier |
| 3 | RDOMAIN | Related Domain Abbreviation | Char | Record Qualifier |
| 4 | USUBJID | Unique Subject Identifier | Char | Identifier |
| 5 | POOLID | Pool Identifier | Char | Identifier |
| 6 | SPDEVID | Sponsor Device Identifier | Char | Identifier |
| 7 | COSEQ | Sequence Number | Num | Identifier |
| 8 | IDVAR | Identifying Variable | Char | Record Qualifier |
| 9 | IDVARVAL | Identifying Variable Value | Char | Record Qualifier |
| 10 | COREF | Comment Reference | Char | Record Qualifier |
| 11 | COVAL | Comment | Char | Topic |
| 12 | COEVAL | Evaluator | Char | Record Qualifier |
| 13 | COEVALID | Evaluator Identifier | Char | Variable Qualifier (COEVAL) |
| 14 | CODTC | Date/Time of Comment | Char | Timing |
| 15 | CODY | Study Day of Comment | Num | Timing |

## 3.2.3 Subject Summary Domains

Several special-purpose domains are designed to provide summaries of a subject's progress over time. Each dataset is based on a study-level dataset in Section 5.1, The Trial Design Model.

### 3.2.3.1 Subject Elements

Subject Elements describes the actual order of elements that were traversed by the subject, together with the start date or start date and time and end date/time for each. Planned elements are described in the Trial Design Model (see Section 5.1.1, Trial Arms and Trial Elements). Because actual data does not always follow the plan, the SDTM allows for descriptions of an unplanned element for subjects (SEUPDES).

See the implementation guides for further guidance regarding use of additional identifier and timing variables.

> KB note (not in SDTM v2.0): Elements are blocks of time.

### Variables (13 variables)

**Subject Elements—One Record per Actual Element per Subject**

> KB note (not in SDTM v2.0): The Notes column is KB-written: the DOMAIN and SEUPDES cells quote or condense the PDF Notes column, the TAETORD and EPOCH cells give the PDF Variable C-code, and the ETCD cell adds KB wording not given in SDTM v2.0.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "SE" |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 4 | SESEQ | Sequence Number | Num | Identifier | |
| 5 | ETCD | Element Code | Char | Topic | Code for the Element (from TE) |
| 6 | ELEMENT | Description of Element | Char | Synonym Qualifier (ETCD) | |
| 7 | TAETORD | Planned Order of Element within Arm | Num | Timing | C83438 |
| 8 | EPOCH | Epoch | Char | Timing | C71738 |
| 9 | SESTDTC | Start Date/Time of Element | Char | Timing | |
| 10 | SEENDTC | End Date/Time of Element | Char | Timing | |
| 11 | SESTDY | Study Day of Start of Element | Num | Timing | |
| 12 | SEENDY | Study Day of End of Element | Num | Timing | |
| 13 | SEUPDES | Description of Unplanned Element | Char | Synonym Qualifier (ETCD) | Used only if ETCD has a value of "UNPLAN" |

### 3.2.3.2 Subject Repro Stages

Subject Repro Stages (not for use with human clinical trials) describes the actual order of repro stages experienced by the subject, together with the start date or start date and time and end date/time for each. Planned repro stages are described in the Trial Design Model (see Section 5.1.3.1, Trial Repro Stages). Because actual data does not always follow the plan, the SDTM allows for descriptions of an unplanned repro stage for subjects (SJUPDES).

### Variables (10 variables)

**Subject Repro Stages—One Record per Actual Repro Stage per Subject**

> KB note (not in SDTM v2.0): The Notes column is KB-written: the DOMAIN cell condenses the PDF Notes column, and the other non-blank cells quote the PDF Usage Restrictions column.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "SJ" |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 4 | SJSEQ | Sequence Number | Num | Identifier | Not in human clinical trials |
| 5 | RSTGCD | Repro Stage Code | Char | Topic | Not in human clinical trials |
| 6 | RSTAGE | Description of Repro Stage | Char | Synonym Qualifier (RSTGCD) | Not in human clinical trials |
| 7 | SJSTDTC | Start Date/Time of Repro Stage | Char | Timing | Not in human clinical trials |
| 8 | SJENDTC | End Date/Time of Repro Stage | Char | Timing | Not in human clinical trials |
| 9 | RPHASE | Repro Phase | Char | Timing | Not in human clinical trials |
| 10 | SJUPDES | Description of Unplanned Repro Stage | Char | Synonym Qualifier (RSTGCD) | Not in human clinical trials |

### 3.2.3.3 Subject Visits

Subject Visits describes the actual start and end date/time for each visit of each individual subject. Planned trial visits are described in the Trial Design Model (see Section 5.1.4.1, Trial Visits). Because actual data does not always follow the plan, the SDTM allows for descriptions of unplanned visits for subjects (SVUPDES).

See the implementation guides for further guidance regarding use of additional identifier and timing variables.

### Variables (16 variables)

**Subject Visits—One Record per Subject Visit, per Subject**

> KB note (not in SDTM v2.0): The Notes column is KB-written: the DOMAIN cell condenses the PDF Notes column; the other cells are blank.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "SV" |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 4 | VISITNUM | Visit Number | Num | Topic | |
| 5 | VISIT | Visit Name | Char | Synonym Qualifier (VISITNUM) | |
| 6 | SVPRESP | Pre-Specified | Char | Variable Qualifier (VISITNUM) | |
| 7 | SVOCCUR | Occurrence | Char | Record Qualifier | |
| 8 | SVREASOC | Reason for Occur Value | Char | Record Qualifier | |
| 9 | SVCNTMOD | Contact Mode | Char | Record Qualifier | |
| 10 | SVEPCHGI | Epi/Pandemic Related Change Indicator | Char | Record Qualifier | |
| 11 | VISITDY | Planned Study Day of Visit | Num | Timing | |
| 12 | SVSTDTC | Start Date/Time of Visit | Char | Timing | |
| 13 | SVENDTC | End Date/Time of Visit | Char | Timing | |
| 14 | SVSTDY | Study Day of Start of Visit | Num | Timing | |
| 15 | SVENDY | Study Day of End of Visit | Num | Timing | |
| 16 | SVUPDES | Description of Unplanned Visit | Char | Record Qualifier | |

### 3.2.3.4 Subject Disease Milestones

Subject Disease Milestones is designed to record the timing, for each subject, of defined trial disease milestones (see Section 5.1.4.3, Trial Disease Milestones).

See the implementation guides for further guidance regarding use of additional identifier and timing variables.

> KB note (not in SDTM v2.0): Examples of disease milestones: diagnosis, progression, relapse, remission.

### Variables (10 variables)

**Subject Disease Milestones—One Record per Disease Milestone, per Subject**

> KB note (not in SDTM v2.0): The Notes column is KB-written: the DOMAIN and MIDS cells quote or condense the PDF Notes column, and the MIDSTYPE cell adds KB wording not given in SDTM v2.0.

| # | Variable | Label | Type | Role | Notes |
|---|----------|-------|------|------|-------|
| 1 | STUDYID | Study Identifier | Char | Identifier | |
| 2 | DOMAIN | Domain Abbreviation | Char | Identifier | "SM" |
| 3 | USUBJID | Unique Subject Identifier | Char | Identifier | |
| 4 | SMSEQ | Sequence Number | Num | Identifier | |
| 5 | MIDS | Disease Milestone Instance Name | Char | Topic | Name of the specific disease milestone. For disease milestones that can occur multiple times, the name will end with a sequence number. |
| 6 | MIDSTYPE | Disease Milestone Type | Char | Record Qualifier | From Trial Disease Milestones (TM) |
| 7 | SMSTDTC | Start Date/Time of Milestone | Char | Timing | |
| 8 | SMENDTC | End Date/Time of Milestone | Char | Timing | |
| 9 | SMSTDY | Study Day of Start of Milestone | Num | Timing | |
| 10 | SMENDY | Study Day of End of Milestone | Num | Timing | |

<!-- source: knowledge_base/model/04_associated_persons.md -->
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

<!-- source: knowledge_base/model/05_study_level_data.md -->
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

<!-- source: knowledge_base/model/06_relationship_datasets.md -->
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

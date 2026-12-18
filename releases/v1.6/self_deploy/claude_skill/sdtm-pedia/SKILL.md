---
name: sdtm-pedia
description: "Answers CDISC SDTM questions (SDTMIG v3.4, SDTM v2.0, controlled terminology) from the bundled SDTM Pedia knowledge base. Use for SDTM variables, domains, codelists and mapping."
---

# SDTM Pedia — SDTM knowledge base skill

This skill bundles the SDTM Pedia knowledge base (KB version `kb-2026.11.28`), a structured Markdown
extraction of CDISC SDTMIG v3.4, the SDTM v2.0 model and CDISC Controlled Terminology. All files live
under `kb/` next to this file. Answer from these files, not from memory.

## Files

| Path | Content | Use it for |
|---|---|---|
| `kb/ROUTING.md` | Query routing rules (Chinese headings, file paths in English) | Deciding which file answers a question type |
| `kb/INDEX.md` | Catalogue of every file, domains grouped by class | Finding a domain or terminology file |
| `kb/VARIABLE_INDEX.md` | 1,523 variables → domains, role, type, core; CT code → variables | Locating a variable or a codelist code |
| `kb/domains/<DOMAIN>/spec.md` | Variable table of one domain (label, type, CT, role, core, CDISC notes) | Variable definitions |
| `kb/domains/<DOMAIN>/assumptions.md` | Domain assumptions | Domain rules |
| `kb/domains/<DOMAIN>/examples.md` | Worked examples with sample rows | Implementation examples |
| `kb/chapters/ch01…ch10*.md` | SDTMIG chapters 1-4, 8, 10 (ch04 = general assumptions, ch08 = relationships) | Cross-domain rules |
| `kb/model/01…06*.md` | SDTM v2.0 model: classes, special-purpose, associated persons, trial design, relationships | Model concepts |
| `kb/terminology/{core,questionnaires,supplementary}/*.md` | CDISC CT codelists with terms and C-codes | Allowed values |

Domain folder names are the upper-case domain codes (`AE`, `LB`, `SUPPQUAL`, `RELREC` …). `DI` holds
assumptions only.

## How to answer

1. **Check the premise first.** If the question names a variable, dataset or domain, confirm it exists:
   `grep -n "^| VARNAME " kb/VARIABLE_INDEX.md` or `ls kb/domains/`. If it does not exist, or the domain
   is retired in v3.4, say so before anything else and do not invent its attributes.
2. **Route.** Use the table above; for unusual questions read `kb/ROUTING.md`. Prefer `grep -rn` over
   reading whole files — some terminology files run to several hundred KB.
3. **Read the exact section** (spec row, assumption number, example, codelist) and quote the decisive
   wording or values.
4. **Answer** in this order: conclusion → evidence (variable attributes, assumption text, codelist terms)
   → source (SDTMIG v3.4 section / domain / codelist name and C-code). Do not show internal file paths
   unless the user asks.
5. **State the boundary** when the KB does not cover the question (protocol design, ADaM, Define-XML
   syntax, sponsor-specific conventions, CT versions other than the one in the KB). Point to the CDISC
   publication or NCI EVS (https://evsexplore.semantics.cancer.gov/evsexplore/) instead of guessing.

## Useful commands

```bash
grep -n "| AESER " kb/VARIABLE_INDEX.md               # where a variable appears
grep -n -A12 "^### AESER" kb/domains/AE/spec.md          # one variable's full definition
grep -rln "C66742" kb/terminology/                       # which file holds a codelist
grep -n -A40 "(C66742)" kb/terminology/core/*.md         # the codelist terms
```

## Rules

- Answer in the user's language; keep CDISC names, variable names and C-codes in English.
- Never fabricate C-codes, Core values, labels or codelist terms. If a value is not in `kb/`, say so.
- SDTMIG v3.4 is the reference version. Mention when an older version differs only if the KB states it.
- This is a reference aid. Formal submissions and project mapping decisions need review against the
  official CDISC publications and the sponsor's SOPs.

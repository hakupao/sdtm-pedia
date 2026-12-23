# SDTM Pedia — Reference

[中文](REFERENCE_CN.md) · Back to the [README](../README.md)

Detailed material moved out of the README on 2026-12-10, unchanged in substance: how the two repositories stay in sync, ways to use the knowledge base, verification figures, repository layout, domain list, the archived four-platform deployment, source documents and the roadmap.

## Ecosystem

| Piece | Where | What it is |
|-------|-------|------------|
| **Knowledge base** | [`knowledge_base/`](../knowledge_base/) (this repo) | 293 content files + 3 navigation indexes — the product |
| **Knowledge base site** | [sdtm.bojiangz.com](https://sdtm.bojiangz.com/) (also [sdtm-pedia.pages.dev](https://sdtm-pedia.pages.dev/)) | Primary entry: project overview, the 63 domains, evaluation, documentation and the four platform deployment options (Chinese / English / Japanese; the browser language is selected by default). Built from [`web/`](../web/) |
| **Release bundles** | [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) — v1.0, v1.1, v1.4 (v1.5 to be published) | Per-platform zips (v1.5: Claude Projects, ChatGPT Projects, Gemini Skills, Gemini Notebook); sources in [`releases/`](../releases/) |
| **Q&A service** | [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag) | RAG + knowledge-graph Q&A built on this knowledge base (pins it as a git submodule). Q&A site: [sdtm.bojiang.org](https://sdtm.bojiang.org) — questions in any language, answered in the same language; every answer lists the knowledge-base sources it retrieved. |

**How the two repos stay in sync**

```mermaid
graph LR
    P[sdtm-pedia<br/>knowledge_base/] -- "git submodule<br/>vendor/sdtm-pedia" --> R[sdtm-rag<br/>index + KG + API]
    R -- "wrong / missing answer<br/>traced to KB content" --> P
```

- Fixes to SDTM content land **here** first (traceable to the source PDF, link-checked), then tagged `kb-YYYY.MM.DD` (first tag: `kb-2026.11.25`). sdtm-rag pins its submodule to such a tag and re-indexes, so each deployment maps to a named KB version.
- Problems with retrieval, ranking or answer generation belong in [sdtm-rag issues](https://github.com/hakupao/sdtm-rag/issues); problems with the content itself belong in [this repo's issues](https://github.com/hakupao/sdtm-pedia/issues).

## How to Use the Knowledge Base

- **As plain Markdown** — point Claude Code, Cursor or any file-aware LLM at `knowledge_base/`. Start from `INDEX.md`, then `ROUTING.md` (question → file) and `VARIABLE_INDEX.md` (variable → domain).
- **On an AI platform** — use a hosted instance or self-deploy a release bundle; see [Quick Start](#quick-start).
- **Read it yourself** — every domain folder has `spec.md` (variables), `assumptions.md` (business rules) and `examples.md` (worked data examples).

## Quality & Verification

How the knowledge base was built and checked is documented in [METHODOLOGY.md](../METHODOLOGY.md): authoritative sources, construction pipeline, how to audit a single answer against the source PDF, and the non-conformances found and closed.

A separate literal-level audit compared the knowledge base atom by atom with the source PDF. Final figures, from [`archive/deep_verification/RETROSPECTIVE.md`](../archive/deep_verification/RETROSPECTIVE.md):

| Metric | Value |
|--------|-------|
| PDF atoms extracted | 12,487 |
| Knowledge-base atoms | 10,435 |
| Coverage (adjusted denominator) | 99.02% |
| Atoms judged HALLUCINATED | 0 |
| Issues found and repaired | 12 (Issues 5–16) |
| Content error rate in final spot-check | 3.3% (2/60) |

Per-batch evidence is in [`archive/deep_verification/evidence/checkpoints/`](../archive/deep_verification/evidence/checkpoints/).

## Project Structure

```
sdtm-pedia/
├── knowledge_base/              # The knowledge base (293 content files + 3 indexes)
│   ├── INDEX.md                 # Master index — navigation entry point
│   ├── model/                   # SDTM v2.0 conceptual model (6 files)
│   │   ├── concepts_and_terms.md
│   │   ├── observation_classes.md
│   │   ├── special_purpose_domains.md
│   │   ├── associated_persons.md
│   │   ├── study_level_data.md
│   │   └── relationship_datasets.md
│   ├── chapters/                # SDTMIG v3.4 general chapters (6 files)
│   │   ├── ch01_introduction.md
│   │   ├── ch02_fundamentals.md
│   │   ├── ch03_submitting_data.md
│   │   ├── ch04_general_assumptions.md
│   │   ├── ch08_relationships.md
│   │   └── ch10_appendices.md
│   ├── domains/                 # 63 domains × 3 files each
│   │   ├── AE/
│   │   │   ├── spec.md          # Variable specification table
│   │   │   ├── assumptions.md   # Domain-specific business rules
│   │   │   └── examples.md      # Implementation examples with data
│   │   ├── CM/
│   │   ├── DM/
│   │   ├── LB/
│   │   └── ...                  # 63 domains total
│   ├── terminology/             # CDISC Controlled Terminology (91 files)
│   │   ├── core/                # Core codelists (42 files)
│   │   ├── questionnaires/      # Questionnaire codelists (43 files)
│   │   └── supplementary/       # Supplementary codelists (6 files)
│   ├── ROUTING.md               # Query routing index (Phase 6.1)
│   └── VARIABLE_INDEX.md        # Variable-level reverse index (Phase 6.3)
│
├── releases/v1.{0,1,2,3,4,5}/   # Self-contained platform release bundles (latest: v1.5, 2026-12-10)
├── web/                         # Astro website (prod: sdtm.bojiangz.com)
├── tools/                       # build_release.sh (bundles + manifest), check_links.py
├── docs/                        # PROGRESS.md, TRACEABILITY.md, PATH_MAP.md (old → new paths)
│
├── archive/                     # Closed work tracks (read-only)
│   ├── deep_verification/       # PDF→KB literal-level audit — COMPLETE (coverage 99.02%)
│   ├── ai_platforms/            # 4-platform AI deployment workspace (CLOSED)
│   ├── jp_delivery/             # Japanese delivery documents (CLOSED)
│   └── legacy/                  # Superseded v0 knowledge base + legacy logs
│
├── .work/                       # Process records: plans, verification, work logs, change chains
│
├── METHODOLOGY.md · DISCLAIMER.md · LICENSE (CC BY 4.0)
└── source/                      # CDISC source PDFs/xlsx — local only, not redistributed
```

## Domain Coverage

<details>
<summary><b>Special-Purpose Domains (5)</b></summary>

| Domain | Name |
|--------|------|
| CO | Comments |
| DM | Demographics |
| SE | Subject Elements |
| SM | Subject Disease Milestones |
| SV | Subject Visits |

</details>

<details>
<summary><b>Interventions Domains (7)</b></summary>

| Domain | Name |
|--------|------|
| AG | Procedure Agents |
| CM | Concomitant/Prior Medications |
| EC | Exposure as Collected |
| EX | Exposure |
| ML | Meal Data |
| PR | Procedures |
| SU | Substance Use |

</details>

<details>
<summary><b>Events Domains (7)</b></summary>

| Domain | Name |
|--------|------|
| AE | Adverse Events |
| BE | Biospecimen Events |
| CE | Clinical Events |
| DS | Disposition |
| DV | Protocol Deviations |
| HO | Healthcare Encounters |
| MH | Medical History |

</details>

<details>
<summary><b>Findings Domains (32)</b></summary>

| Domain | Name |
|--------|------|
| BS | Biospecimen Findings |
| CP | Cell Phenotype Findings |
| CV | Cardiovascular System Findings |
| DA | Product Accountability |
| DD | Death Details |
| EG | ECG Test Results |
| FA | Findings About Events or Interventions |
| FT | Functional Tests |
| GF | Genomics Findings |
| IE | Inclusion/Exclusion Criteria Not Met |
| IS | Immunogenicity Specimen Assessments |
| LB | Laboratory Test Results |
| MB | Microbiology Specimen |
| MI | Microscopic Findings |
| MK | Musculoskeletal System Findings |
| MS | Microbiology Susceptibility |
| NV | Nervous System Findings |
| OE | Ophthalmic Examinations |
| PC | Pharmacokinetics Concentrations |
| PE | Physical Examination |
| PP | Pharmacokinetics Parameters |
| QS | Questionnaires |
| RE | Respiratory System Findings |
| RP | Reproductive System Findings |
| RS | Disease Response and Clin Classification |
| SC | Subject Characteristics |
| SR | Skin Response |
| SS | Subject Status |
| TR | Tumor/Lesion Results |
| TU | Tumor/Lesion Identification |
| UR | Urinary System Findings |
| VS | Vital Signs |

</details>

<details>
<summary><b>Trial Design Domains (7)</b></summary>

| Domain | Name |
|--------|------|
| TA | Trial Arms |
| TD | Trial Disease Assessments |
| TE | Trial Elements |
| TI | Trial Inclusion/Exclusion Criteria |
| TM | Trial Disease Milestones |
| TS | Trial Summary |
| TV | Trial Visits |

</details>

<details>
<summary><b>Relationship & Study Reference Domains (5)</b></summary>

| Domain | Name |
|--------|------|
| OI | Non-host Organism Identifiers |
| RELREC | Related Records |
| RELSPEC | Related Specimens |
| RELSUB | Related Subjects |
| SUPPQUAL | Supplemental Qualifiers |

</details>

## Quick Start

### Ask a question (no setup)

Open the Q&A site **[sdtm.bojiang.org](https://sdtm.bojiang.org)** and ask in any language, for example *"What is the difference between AESER and AESEV?"* or *「AESER と AESEV の違いは何ですか？」*. The answer is returned in the same language and lists the knowledge-base sources it retrieved, each of which can be opened and checked. To browse the knowledge base itself, start at **[sdtm.bojiangz.com](https://sdtm.bojiangz.com/)**.

### Use the hosted instance (no setup)

The ChatGPT GPT and Gemini Gem instances were withdrawn ahead of the scheduled retirement of GPTs (2026-12-11) and the replacement of Gems with skills. The Gemini Notebook (formerly NotebookLM) instance remains, built from the v1.4 bundle (knowledge base as of 2026-05-22); a Google sign-in is required.

| Platform | Direct link |
|----------|-------------|
| **Gemini Notebook** | [Open ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> The other deployment options cannot be opened by a public link — deploy your own via Option A below.

### Option A — Self-deploy an archived platform bundle (frozen 2026-06-15)

Release bundles for **4 deployment options** (Claude Projects, ChatGPT Projects, Gemini Skills, Gemini Notebook) ship at [`releases/v1.6/`](../releases/v1.6/) (released 2026-12-18; deployment methods as updated in v1.5 after the platforms retired ChatGPT GPTs and Gemini Gems). Each sub-directory is self-contained: instructions + files + step-by-step tutorial in 3 languages (zh/en/ja). All four were regenerated from knowledge base `kb-2026.11.28`; they were not regenerated for `kb-2026.12.23`. A Claude Skills bundle (`kb-2026.11.28`) stays in the repo unpublished: claude.ai caps a skill ZIP at 200 files. Earlier releases (`releases/v1.{0,1,2,3,4,5}/`) remain immutable for reference; zips appear on [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) once published. Gemini has not been regression-tested since v1.4; users self-verify.

1. **Clone the repo** (or download a platform zip from GitHub Releases)
   ```bash
   git clone https://github.com/hakupao/sdtm-pedia.git
   cd sdtm-pedia/releases/v1.6
   ```

2. **Pick a platform** — Read `README.en.md` and `PLATFORM_COMPARISON.en.md` (capacity, sharing, audio overview, etc.)

3. **Follow the tutorial** under `self_deploy/<platform>/tutorial.en.md` — all upload files and prompts are co-located in the same directory

4. **Verify with the demo question set** in `DEMO_QUESTIONS.md` (10 questions × 3 languages, expected answers included)

> See `USER_GUIDE.en.md` for the consumer-side overview, `KNOWN_LIMITATIONS.en.md` for caveats, and `CHANGELOG.md` for release history.

### Option B — Use with Claude Code

Point Claude Code at the `knowledge_base/` directory — it will use `INDEX.md` + `ROUTING.md` + `VARIABLE_INDEX.md` to navigate and read relevant files on demand.

```
What Required variables does AE have?
How should DM's RFSTDTC be populated?
Which codelist is SEX bound to?
```

### Option C — Use with Other LLMs

The knowledge base is plain Markdown — it works with any LLM that supports file-based context (Cursor, Windsurf, GitHub Copilot, etc.).

## Source Documents

| Document | Version | Content |
|----------|---------|---------|
| SDTM Implementation Guide | v3.4 | 461 pages — domain specs, assumptions, examples |
| SDTM (Study Data Tabulation Model) | v2.0 Final (2021-11-29) | 74 pages — conceptual model |
| SDTMIG v3.4 xlsx | — | 1,917 variables across 63 domains |
| SDTM Terminology xlsx | — | 1,005 codelists / 37,939 terms |

## Roadmap

- [x] Phase 1 — xlsx auto-generation (spec.md + terminology)
- [x] Phase 2 — PDF page indexing
- [x] Phase 3 — PDF batch extraction (assumptions + examples)
- [x] Phase 4 — Supplementary content (model + chapters)
- [x] Phase 5 — Validation & INDEX.md
- [x] Phase 6.1 — Query routing index (`knowledge_base/ROUTING.md`)
- [x] Phase 6.2 — Cross-references between domains (in `spec.md` of each domain)
- [x] Phase 6.3 — Variable-level reverse index (`knowledge_base/VARIABLE_INDEX.md`, 1,523 variables)
- [x] Phase 6.5 — Multi-platform AI deployment + Releases v1.0 → v1.4 (4 platforms; Gemini MAINTAINED_NO_SANITY_TEST from v1.4); v1.5 refresh 2026-12-10 (4 deployment options, `releases/v1.5/`)
- [x] Deep verification — literal-level PDF→KB atom-by-atom audit (COMPLETE: P1–P7, coverage 99.02%, see [Quality & Verification](#quality--verification))
- [x] Phase 7 — RAG Q&A + knowledge graph service: moved to [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag) (see [Ecosystem](#ecosystem))
- [x] Tier B content repair — 174 sections, released as `kb-2026.11.28` (see [TRACEABILITY §7](TRACEABILITY.md))
- [x] Variable index regenerated, navigation pointers corrected on 13 lines — released as `kb-2026.12.23` (see [TRACEABILITY §8](TRACEABILITY.md))

<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/banner-en-dark.svg">
  <img src="docs/assets/brand/banner-en-light.svg" width="100%" alt="sdtm-pedia: a multilingual knowledge base and source-grounded Q&amp;A for CDISC SDTM">
</picture>

<br>

[![Knowledge base site](https://img.shields.io/badge/Knowledge_base-sdtm.bojiangz.com-4f46e5?style=flat-square)](https://sdtm.bojiangz.com/en/)
[![Q&A site](https://img.shields.io/badge/Q%26A_site-sdtm.bojiang.org-0891b2?style=flat-square)](https://sdtm.bojiang.org)
[![KB release](https://img.shields.io/badge/KB-kb--2026.11.28-0f172a?style=flat-square)](https://github.com/hakupao/sdtm-pedia/tree/kb-2026.11.28)
[![SDTMIG v3.4](https://img.shields.io/badge/SDTM_IG-v3.4-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtmig)
[![SDTM v2.0](https://img.shields.io/badge/SDTM-v2.0-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtm)
[![Stack](https://img.shields.io/badge/Stack-Markdown_%C2%B7_Astro_6-0f172a?style=flat-square&logo=astro&logoColor=white)](web/)
[![UI](https://img.shields.io/badge/UI-%E4%B8%AD%E6%96%87_%7C_English_%7C_%E6%97%A5%E6%9C%AC%E8%AA%9E-0f172a?style=flat-square)](https://sdtm.bojiangz.com/en/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-475569?style=flat-square)](LICENSE)

**[Browse the knowledge base](https://sdtm.bojiangz.com/en/)** · **[Try the Q&A site](https://sdtm.bojiang.org)** · [Methodology](METHODOLOGY.md) · [中文](README_CN.md)

</div>

---

## Overview

**SDTM Pedia** turns the CDISC SDTM standard (Study Data Tabulation Model) — published as long English-only PDFs and specification workbooks — into a structured, navigable Markdown knowledge base: 63 domains, the complete controlled terminology, the SDTM model and the implementation-guide chapters, with every file traceable to an official CDISC publication.

It can be read directly, handed to any AI tool as plain files, or explored on the knowledge-base site, where the 63 domains can be filtered by observation class and opened on GitHub. It is also the corpus of [sdtm-rag](https://github.com/hakupao/sdtm-rag), the source-grounded Q&A service that answers in the user's language and lists the knowledge-base sources it retrieved, each of which can be opened and checked. Content changes are released as `kb-YYYY.MM.DD` tags (currently `kb-2026.11.28`), and sdtm-rag pins each deployment to one of them.

## The problem

SDTMIG v3.4 and the SDTM v2.0 model together run to 535 PDF pages, and CDISC Controlled Terminology adds 1,005 codelists with 37,939 terms. Answering an everyday question — which domain a variable belongs to, whether it is required, which codelist applies — typically means cross-referencing several PDFs and spreadsheets. For readers whose first language is not English, the cost is higher still.

SDTM Pedia puts the standard into one consistently structured set of files, so that each answer is a file lookup away and can be checked against its source.

## Highlights

| | Figure | What it means |
|---|---|---|
| **Coverage** | **63** domains · **1,917** variable definitions across domains (**1,523** unique names) · **1,005** codelists · **37,939** terms | Every SDTMIG v3.4 domain with `spec.md` (variables), `assumptions.md` (business rules) and `examples.md` (worked data), plus the full CDISC Controlled Terminology |
| **Verified against the source** | **99.02%** atom-level coverage of **12,487** PDF atoms · **0** atoms judged hallucinated | An independent audit (May 2026) reconciled the knowledge base with the PDFs atom by atom; the denominator excludes content deliberately out of scope, and 437 knowledge-base atoms not located in the PDF remain individually unadjudicated ([METHODOLOGY.md](METHODOLOGY.md)) |
| **Plain files** | **293** Markdown content files + **3** navigation indexes | `INDEX.md`, `ROUTING.md` (question → file) and `VARIABLE_INDEX.md` (variable → domain); no vector database or embedding pipeline is required |
| **Versioned releases** | `kb-YYYY.MM.DD` tags (current: `kb-2026.11.28`) | Corrections land here first; sdtm-rag moves its submodule to the new tag, so every deployment maps to a named knowledge-base version |
| **Multilingual** | Site in Chinese, English and Japanese; questions in any language | The knowledge-base site follows the browser language; the Q&A site answers in the language of the question |

Figures were checked on 2026-12-10 against the repository: `find knowledge_base -name '*.md'` gives 296 = 293 content files + 3 indexes (63 domains × 3 files, the `DI` study-reference assumptions file, 91 terminology, 6 model and 6 chapter files); codelist headings and term rows under `knowledge_base/terminology/`; the header of `knowledge_base/VARIABLE_INDEX.md`. Audit figures: [archive/deep_verification/RETROSPECTIVE.md](archive/deep_verification/RETROSPECTIVE.md).

## Try it online

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-site-en-dark.png">
  <img src="docs/assets/screenshots/kb-site-en-light.png" width="100%" alt="The knowledge base site sdtm.bojiangz.com: project overview with a sample answer and the knowledge-base sources it retrieved">
</picture>

- **Knowledge base site: [sdtm.bojiangz.com](https://sdtm.bojiangz.com/en/)** — project overview, the 63 domains by observation class, the method, evaluation results and documentation.
- **Q&A site: [sdtm.bojiang.org](https://sdtm.bojiang.org)** — questions in any language; 10 free questions per day, or use your own API key.

<table>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-domains-en-dark.png">
        <img src="docs/assets/screenshots/kb-domains-en-light.png" width="100%" alt="The 63 domains on the knowledge base site, filterable by observation class">
      </picture>
      <p align="center"><sub>63 domains, filterable by observation class</sub></p>
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/qa-site-en-dark.png">
        <img src="docs/assets/screenshots/qa-site-en-light.png" width="100%" alt="The Q&amp;A site sdtm.bojiang.org: questions in any language, answers listing the knowledge-base sources they retrieved">
      </picture>
      <p align="center"><sub>Source-grounded Q&amp;A built on this knowledge base</sub></p>
    </td>
  </tr>
</table>

Answers on the Q&A site are generated by a model and can be wrong; the documents CDISC publishes are the authority.

## Architecture

```mermaid
flowchart LR
    subgraph S["CDISC sources (not redistributed)"]
        A["SDTMIG v3.4 PDF<br/>461 pages"]
        B["SDTM v2.0 PDF<br/>74 pages"]
        C["SDTMIG v3.4 xlsx<br/>1,917 variables"]
        D["Terminology xlsx<br/>1,005 codelists"]
    end
    subgraph P["Build pipeline"]
        E["Python scripts<br/>generate and validate"]
        F["AI-assisted extraction<br/>assumptions and examples"]
    end
    subgraph K["knowledge_base/ (293 files + 3 indexes)"]
        G["domains/ 63"]
        H["terminology/ 91"]
        I["model/ 6 · chapters/ 6"]
    end
    A --> F
    B --> F
    C --> E
    D --> E
    E --> K
    F --> K
    V["Atom-level audit<br/>99.02% coverage"] -. "audits" .-> K
    K --> W["Knowledge base site<br/>sdtm.bojiangz.com"]
    K -- "git submodule at kb-* tag" --> R["sdtm-rag<br/>sdtm.bojiang.org"]
    K --> L["Any AI tool<br/>Claude Code, Cursor, …"]
```

## Quickstart

**Ask a question — no setup.** Open [sdtm.bojiang.org](https://sdtm.bojiang.org) and ask in any language, for example *"What is the difference between AESER and AESEV?"* The answer comes back in the same language and lists the knowledge-base sources it retrieved, each of which can be opened and checked.

**Use the files with an AI tool.** Clone the repository and point Claude Code, Cursor or any file-aware model at `knowledge_base/`:

```bash
git clone https://github.com/hakupao/sdtm-pedia.git
cd sdtm-pedia/knowledge_base
# Start from INDEX.md, then ROUTING.md (question → file) and VARIABLE_INDEX.md (variable → domain).
```

**Read it yourself.** Each domain folder, for example [`knowledge_base/domains/AE/`](knowledge_base/domains/AE/), holds `spec.md`, `assumptions.md` and `examples.md`.

The archived release bundles for Claude Projects, ChatGPT GPTs, Gemini Gems and NotebookLM ([`releases/v1.4/`](releases/v1.4/), released 2026-05-22; the platform line was frozen on 2026-06-15) and their hosted instances are described in [docs/REFERENCE.md](docs/REFERENCE.md#quick-start).

## Related project

| Repository | Role | Site |
|---|---|---|
| **hakupao/sdtm-pedia** (this repository) | The knowledge base: SDTM and SDTMIG converted to structured Markdown and verified against the source documents | [sdtm.bojiangz.com](https://sdtm.bojiangz.com/en/) |
| **[hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag)** | The Q&A service built on this knowledge base (pinned as a git submodule) | [sdtm.bojiang.org](https://sdtm.bojiang.org) |

Problems with the knowledge-base content belong in [sdtm-pedia issues](https://github.com/hakupao/sdtm-pedia/issues); problems with retrieval, ranking or answer generation belong in [sdtm-rag issues](https://github.com/hakupao/sdtm-rag/issues).

## Documentation

- [Methodology](METHODOLOGY.md) — sources, construction pipeline, traceability, and how to audit an answer against the source PDF
- [Reference](docs/REFERENCE.md) — repository sync, usage options, verification figures, repository layout, domain list, archived platform deployment, source documents, roadmap
- [Disclaimer](DISCLAIMER.md) — relationship to CDISC and limitations of use
- [Releases](https://github.com/hakupao/sdtm-pedia/releases) and [tags](https://github.com/hakupao/sdtm-pedia/tags) — archived platform bundles (v1.0, v1.1, v1.4) and knowledge-base versions (`kb-*`)

## Author and license

Developed by **Bojiang Zhang**, Clinical Data Engineer, Oncology · [bojiang.org](https://bojiang.org) · [GitHub @hakupao](https://github.com/hakupao)

Content is released under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) ([LICENSE](LICENSE)). The license covers the original structuring and formatting work only; the underlying standard definitions remain the intellectual property of CDISC. Built with AI-assisted extraction and validation (Claude), checked against the source documents as described in [METHODOLOGY.md](METHODOLOGY.md).

The content is derived from standards published by [CDISC](https://www.cdisc.org/); CDISC is a registered trademark of the Clinical Data Interchange Standards Consortium. This is a personal open-source project. It is not affiliated with, sponsored by or endorsed by CDISC. The original CDISC source files are not included in this repository; for regulatory submissions, always refer to the official CDISC publications ([DISCLAIMER.md](DISCLAIMER.md)).

<div align="right"><a href="#top">Back to top ↑</a></div>

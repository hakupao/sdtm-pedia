<a id="top"></a>

<div align="center">
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/banner-en-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/banner-en-light.svg">
    <img alt="sdtm-pedia — A multilingual knowledge base and source-grounded Q&amp;A for CDISC SDTM." src="docs/assets/brand/banner-en-light.svg" width="100%">
  </picture>
</p>

[![Knowledge base site](https://img.shields.io/badge/site-sdtm.bojiangz.com-4f46e5?style=flat-square)](https://sdtm.bojiangz.com/en/)
[![Q&A site](https://img.shields.io/badge/Q%26A-sdtm.bojiang.org-0891b2?style=flat-square)](https://sdtm.bojiang.org)
[![SDTMIG v3.4](https://img.shields.io/badge/SDTM_IG-v3.4-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtmig)
[![SDTM v2.0](https://img.shields.io/badge/SDTM-v2.0-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtm)
[![KB release](https://img.shields.io/badge/KB-kb--2026.11.28-0f172a?style=flat-square)](https://github.com/hakupao/sdtm-pedia/releases/tag/kb-2026.11.28)
[![Site: Astro](https://img.shields.io/badge/built_with-Astro_6-0f172a?style=flat-square)](web/)
[![Related: sdtm-rag](https://img.shields.io/badge/related-sdtm--rag-0891b2?style=flat-square)](https://github.com/hakupao/sdtm-rag)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC_BY_4.0-475569?style=flat-square)](LICENSE)

**English** · [中文](README_CN.md)

</div>

SDTM Pedia turns the CDISC SDTM standard — published as long English-only PDFs and specification workbooks — into a structured, navigable Markdown knowledge base: 63 domains, the complete controlled terminology, the SDTM model and the implementation-guide chapters, every file traceable to an official CDISC publication. It is the corpus behind the source-grounded Q&A service [sdtm-rag](https://github.com/hakupao/sdtm-rag), and it can be read directly or handed to any AI tool as plain files.

## The problem

SDTMIG v3.4 and the SDTM v2.0 model together run to 535 PDF pages, and CDISC Controlled Terminology adds 1,005 codelists with 37,939 terms. Answering an everyday question — which domain a variable belongs to, whether it is required, which codelist applies — typically means cross-referencing several PDFs and spreadsheets. For readers whose first language is not English, the cost is higher still.

## Highlights

| Highlight | Details |
|---|---|
| **Complete coverage** | All 63 SDTMIG v3.4 domains, each with `spec.md` (variables), `assumptions.md` (business rules) and `examples.md` (worked data) — 1,917 variable entries, 1,523 unique variable names. |
| **Full controlled terminology** | 1,005 codelists and 37,939 terms in 91 files, indexed by codelist code and by the variables that use them. |
| **Verified against the source** | An independent atom-level audit reconciled 12,487 PDF atoms with the knowledge base: 99.02% coverage (the denominator excludes content deliberately out of scope), 0 atoms judged hallucinated; 437 knowledge-base atoms not located in the PDF remain individually unadjudicated. See [METHODOLOGY.md](METHODOLOGY.md). |
| **Plain files, no infrastructure** | 293 Markdown content files plus three navigation indexes (`INDEX.md`, `ROUTING.md`, `VARIABLE_INDEX.md`). No vector database or embedding pipeline is required. |
| **Versioned releases** | Content changes are tagged `kb-YYYY.MM.DD` (current: `kb-2026.11.28`); sdtm-rag pins each deployment to such a tag. |
| **Multilingual access** | The knowledge-base site is available in Chinese, English and Japanese; the Q&A site accepts questions in any language and answers in the same language, citing the files it used. |

<sub>Counts are taken from the repository: <code>find knowledge_base -name '*.md'</code> (296 = 293 + 3 indexes; the 293 are 63 domains × 3 files, the <code>DI</code> study-reference assumptions file, 91 terminology, 6 model and 6 chapter files), the codelist headings and term rows under <code>knowledge_base/terminology/</code>, and the header of <code>knowledge_base/VARIABLE_INDEX.md</code>. Audit figures: <a href="archive/deep_verification/RETROSPECTIVE.md">archive/deep_verification/RETROSPECTIVE.md</a>.</sub>

## Try it online

| Site | What you will find |
|---|---|
| **Knowledge base site** — [sdtm.bojiangz.com](https://sdtm.bojiangz.com/en/) | Project overview, the 63 domains by observation class, the method, evaluation results and documentation. |
| **Q&A site** — [sdtm.bojiang.org](https://sdtm.bojiang.org) | Ask in any language; 10 free questions per day, or use your own API key. |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-site-en-dark.png">
    <img alt="The knowledge base site sdtm.bojiangz.com: project overview with a sample source-cited answer" src="docs/assets/screenshots/kb-site-en-light.png" width="100%">
  </picture>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-domains-en-dark.png">
        <img alt="The 63 domains on the knowledge base site, filterable by observation class" src="docs/assets/screenshots/kb-domains-en-light.png" width="100%">
      </picture>
      <p align="center"><sub>63 domains, filterable by observation class</sub></p>
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/qa-site-en-dark.png">
        <img alt="The Q&amp;A site sdtm.bojiang.org: questions in any language, answers with sources" src="docs/assets/screenshots/qa-site-en-light.png" width="100%">
      </picture>
      <p align="center"><sub>Source-grounded Q&amp;A built on this knowledge base</sub></p>
    </td>
  </tr>
</table>

Answers on the Q&A site are generated by a language model; always confirm them against the CDISC originals.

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

## Quick start

**Ask a question — no setup.** Open [sdtm.bojiang.org](https://sdtm.bojiang.org) and ask in any language, for example *"What is the difference between AESER and AESEV?"* The answer comes back in the same language, together with the knowledge-base files it cites.

**Use the files with an AI tool.** Clone the repository and point Claude Code, Cursor or any file-aware model at `knowledge_base/`:

```bash
git clone https://github.com/hakupao/sdtm-pedia.git
cd sdtm-pedia/knowledge_base
# Start from INDEX.md, then ROUTING.md (question → file) and VARIABLE_INDEX.md (variable → domain).
```

**Read it yourself.** Each domain folder, for example [`knowledge_base/domains/AE/`](knowledge_base/domains/AE/), holds `spec.md`, `assumptions.md` and `examples.md`.

The archived release bundles for Claude Projects, ChatGPT GPTs, Gemini Gems and NotebookLM ([`releases/v1.4/`](releases/v1.4/), released 2026-05-22; the platform line was frozen on 2026-06-15) and their hosted instances are described in [docs/REFERENCE.md](docs/REFERENCE.md#quick-start).

## Related project

| Repository | Role |
|---|---|
| **sdtm-pedia** (this repository) | The knowledge base: content, verification and the knowledge-base site. |
| **[sdtm-rag](https://github.com/hakupao/sdtm-rag)** | The Q&A service: hybrid retrieval, a knowledge graph and source-cited answers, built on this knowledge base (pinned as a git submodule). |

Corrections to SDTM content are made here first and released under a `kb-*` tag; sdtm-rag then moves its submodule to that tag. Report content problems in [this repository's issues](https://github.com/hakupao/sdtm-pedia/issues), and retrieval or answer problems in [sdtm-rag issues](https://github.com/hakupao/sdtm-rag/issues).

## Documentation

| Document | Contents |
|---|---|
| [METHODOLOGY.md](METHODOLOGY.md) | Sources, construction pipeline, traceability, and how to audit an answer against the source PDF. |
| [docs/REFERENCE.md](docs/REFERENCE.md) | Repository sync, usage options, verification figures, repository layout, domain list, archived platform deployment, source documents, roadmap. |
| [docs/TRACEABILITY.md](docs/TRACEABILITY.md) | Change traceability for knowledge-base content. |
| [DISCLAIMER.md](DISCLAIMER.md) | Relationship to CDISC and limitations of use. |
| [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) · [Tags](https://github.com/hakupao/sdtm-pedia/tags) | Archived platform bundles (v1.0, v1.1, v1.4); knowledge-base versions as `kb-*` tags. |

## Author and license

**Bojiang Zhang** — Clinical Data Engineer, Oncology · [bojiang.org](https://bojiang.org) · GitHub [@hakupao](https://github.com/hakupao)

This work is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) ([LICENSE](LICENSE)). The license covers the original structuring and formatting work only; the underlying standard definitions remain the intellectual property of CDISC.

Built with AI-assisted extraction and validation (Claude), checked against the source documents as described in [METHODOLOGY.md](METHODOLOGY.md).

The content is derived from standards published by [CDISC](https://www.cdisc.org/). CDISC is a registered trademark of the Clinical Data Interchange Standards Consortium. This is an independent, personal open-source project, **not** affiliated with, endorsed by or sponsored by CDISC. The original CDISC source files are not included in this repository; for regulatory submissions, always refer to the official CDISC publications. See [DISCLAIMER.md](DISCLAIMER.md).

<p align="right"><a href="#top">Back to top ↑</a></p>

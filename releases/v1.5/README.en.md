---
lang: en
slug: readme
order: 0
title: "README"
---

# SDTM Pedia v1.5

SDTM Pedia is an AI-assisted knowledge base for clinical research data standards. It helps users look up CDISC SDTM variables, domains, controlled terminology, and cross-domain relationships more quickly, while keeping answers traceable to reviewable sources.

It is intended for SDTM mapping, standards lookup, variable-definition checks, domain-boundary questions, terminology review, and team training. For regulatory submissions, formal standards interpretation, and organization-level data governance, CDISC publications, controlled-terminology sources, and internal SOPs remain authoritative.

## What You Can Use It For

- Look up SDTM domains, variables, Core attributes, controlled terminology, and common cross-domain relationships.
- Clarify boundaries between similar domains, such as LB, MB, and IS, or AE, MH, and CE.
- Check common false premises, such as non-standard variables, deprecated domains, or an inapplicable supplemental qualifier path.
- Ask for traceable support so a responsible person can verify the answer.

## Recommended Reading Order

1. [User Guide](./USER_GUIDE.en.md): use cases, workflow, and platform choice.
2. [Platform Selection](./PLATFORM_COMPARISON.en.md): choose an entry point based on access, sharing, and review needs.
3. [Example Questions](./DEMO_QUESTIONS.en.md): try representative questions.
4. [Glossary](./GLOSSARY.en.md): review SDTM and clinical data standards terms.
5. [Known Limitations](./KNOWN_LIMITATIONS.en.md): understand boundaries and when to return to official sources.
6. [Methodology](./METHODOLOGY.en.md): review source basis, validation principles, and intended use.

## Platform Entry Points

This release offers five deployment options: Claude Projects, Claude Skills, ChatGPT Projects, Gemini Skills, and Gemini Notebook (formerly NotebookLM). ChatGPT custom GPTs are scheduled to retire on 2026-12-11, and on personal accounts Gemini Gems became read-only on 2026-11-17 and are removed on 2026-12-17, so v1.5 uses the replacements above. Most users only need access to an already configured instance. Administrators who need to configure or maintain an instance can use the platform-specific administrator guides.

Knowledge base version: the Claude Skills bundle contains the knowledge base as of 2026-11-28 (`kb-2026.11.28`). The bundles for the other four platforms reuse the files shipped in v1.4 (knowledge base as of 2026-05-22; the Gemini reference files reflect 2026-05-20) and do not yet include the 194 files revised on 2026-11-28.

## Important Boundary

SDTM Pedia is a reference aid. It is not CDISC itself, and it does not replace medical judgment, statistical programming review, data-management SOPs, or formal quality control before submission. Any decision that affects a formal deliverable should be checked against official standards and internal procedures.

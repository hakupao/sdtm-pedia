---
lang: en
slug: platform-comparison
order: 20
title: "Platform Selection"
---

# Platform Selection

SDTM Pedia offers four deployment options. They differ mainly in plan requirements, team sharing, knowledge base version, and how conservatively they handle questions outside the knowledge base. Platform conditions on this page follow the official documentation as checked on 2026-12-10 and may change afterwards.

## Quick Recommendation

| If You Need | Start With |
| --- | --- |
| Complex variable judgment, cross-domain explanation, and multi-step reasoning | Claude Projects |
| Team collaboration, daily lookup, and a familiar ChatGPT entry point | ChatGPT Projects |
| Broader synthesis and exploratory comparison (observed as a Gem; not verified for skills) | Gemini Skills |
| Strict source boundaries, easy citation review, and no paid plan | Gemini Notebook (formerly NotebookLM) |

## Platform Overview

| Option | Plan Requirement | Sharing | Knowledge Base | Notes |
| --- | --- | --- | --- | --- |
| Claude Projects | Pro / Max / Ultra / Team / Enterprise (this bundle relies on project retrieval, which Free lacks) | Organization sharing on Team / Enterprise only | 2026-11-28 | Use classic projects; projects on the new version (beta) cannot be shared |
| ChatGPT Projects | Go / Plus or higher (Free allows only 5 files per project) | Invitation or join by link; collaborators: Free 5, Go / Plus 10, Pro and business plans 100 | 2026-11-28 | Custom GPTs scheduled to retire on 2026-12-11; a shared project is collaboration, not a public demo |
| Gemini Skills | Signed-in personal Google account, aged 18 or over; free and paid plans not distinguished | Web app only, by email (Viewer / Editor) | 2026-11-28 | Gems replaced by skills; not regression-tested since v1.4 |
| Gemini Notebook | Free (50 sources); paid plans raise limits | By email (up to 50 people on personal accounts) or public link (Google sign-in required) | 2026-11-28 | Answers only from uploaded sources; says so when a question is out of scope |

All four bundles were regenerated from the knowledge base as of 2026-11-28 (`kb-2026.11.28`); the hand-written Gemini business scenario file was revised in full against the knowledge base (see Known Limitations).

## How To Choose

If you are an end user, start with the default entry point your team provides. Switch platforms only when your workflow needs a specific strength, such as stricter citations or easier team sharing.

If you are an administrator, first maintain one stable, access-controlled, lightly verified instance. Multiple platforms are useful because they complement one another; users do not need to use all of them at once.

## Quality Context

The 17-question test-set scores are historical records from April–May 2026 on the former deployment methods (Claude Projects, ChatGPT GPT, Gemini Gem, NotebookLM). The deployment methods used since v1.5 have not been re-run on the test set; the v1.5 bundles had only a Basic Verification smoke test on 2026-12-10, and the v1.6 bundles were checked on 2026-12-18 with four questions per platform (16/16 correct). Platforms differ in style and conservatism, so formal work should be verified against official standards and team procedures.

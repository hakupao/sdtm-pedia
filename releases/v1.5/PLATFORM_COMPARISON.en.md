---
lang: en
slug: platform-comparison
order: 20
title: "Platform Selection"
---

# Platform Selection

SDTM Pedia offers five deployment options. They differ mainly in plan requirements, team sharing, knowledge base version, and how conservatively they handle questions outside the knowledge base. Platform conditions on this page follow the official documentation as checked on 2026-12-10 and may change afterwards.

## Quick Recommendation

| If You Need | Start With |
| --- | --- |
| Full variable definitions and controlled terminology values, with the latest knowledge base | Claude Skills |
| Complex variable judgment, cross-domain explanation, and multi-step reasoning | Claude Projects |
| Team collaboration, daily lookup, and a familiar ChatGPT entry point | ChatGPT Projects |
| Broader synthesis and exploratory comparison (observed as a Gem; not verified for skills) | Gemini Skills |
| Strict source boundaries, easy citation review, and no paid plan | Gemini Notebook (formerly NotebookLM) |

## Platform Overview

| Option | Plan Requirement | Sharing | Knowledge Base | Notes |
| --- | --- | --- | --- | --- |
| Claude Skills | Help Center lists all plans (developer docs list paid plans); code execution must be on | Team / Enterprise can share with colleagues or publish to the organization; on other plans each user uploads it | 2026-11-28 | Full knowledge base, files read as needed; only a local self-test in Claude Code |
| Claude Projects | Pro / Max / Ultra / Team / Enterprise (this bundle relies on project retrieval, which Free lacks) | Organization sharing on Team / Enterprise only | 2026-05-22 | Use classic projects; projects on the new version (beta) cannot be shared |
| ChatGPT Projects | Go / Plus or higher (Free allows only 5 files per project) | Invitation or join by link; collaborators: Free 5, Go / Plus 10, Pro and business plans 100 | 2026-05-22 | Custom GPTs scheduled to retire on 2026-12-11; a shared project is collaboration, not a public demo |
| Gemini Skills | Signed-in personal Google account, aged 18 or over; free and paid plans not distinguished | Web app only, by email (Viewer / Editor) | 2026-05-22 | Gems replaced by skills; not regression-tested since v1.4 |
| Gemini Notebook | Free (50 sources); paid plans raise limits | By email (up to 50 people on personal accounts) or public link (Google sign-in required) | 2026-05-22 | Answers only from uploaded sources; says so when a question is out of scope |

The four bundles at the 2026-05-22 version do not yet include the 194 files revised in the 2026-11-28 knowledge base repair.

## How To Choose

If you are an end user, start with the default entry point your team provides. Switch platforms only when your workflow needs a specific strength, such as stricter citations, easier team sharing, or the latest knowledge base.

If you are an administrator, first maintain one stable, access-controlled, lightly verified instance. Multiple platforms are useful because they complement one another; users do not need to use all of them at once.

## Quality Context

The 17-question test-set scores are historical records from April–May 2026 on the former deployment methods (Claude Projects, ChatGPT GPT, Gemini Gem, NotebookLM). The v1.5 deployment methods have not been re-tested; Claude Skills has only a 3-question local self-test. Platforms differ in style and conservatism, so formal work should be verified against official standards and team procedures.

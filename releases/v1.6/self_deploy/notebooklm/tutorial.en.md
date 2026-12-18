# Gemini Notebook (formerly NotebookLM) Deployment Guide

This guide is for administrators who deploy SDTM Pedia in Gemini Notebook themselves. You create a notebook, add 42 source files, and set the instructions through the custom chat configuration.

> **Platform change**: NotebookLM was renamed **Gemini Notebook** on 2026-07-16 and remains a standalone product; Google's Workspace update notes that existing shared notebooks and links redirect automatically (tested on 2026-12-10: an old `notebooklm.google.com/notebook/…` link opens the same notebook at `notebook.google.com/notebook/…`). The deployment steps are largely the same as in v1.4. The main changes are the name and the fact that the free plan can hold this bundle.
>
> **Knowledge base version**: the source files in this bundle were generated for v1.4 from the knowledge base as of 2026-05-22. They do not yet include the knowledge base repair of 2026-11-28 (`kb-2026.11.28`, 194 files revised). For the latest content, see `knowledge_base/` in this project's GitHub repository.

## Before You Start

| Item | Details |
| --- | --- |
| Account | Any Google account can use it at no charge. The free plan allows up to 50 sources per notebook, which is enough for this bundle. Paid plans (Plus / Pro / Ultra) raise the source and usage limits. |
| Material | `instructions.md` (chat instructions, about 8,100 characters) and the 42 source files in `uploads/`, about 9.4 MB in total. `uploads/MANIFEST.md` is a list of contents; do not upload it. |
| Data compliance | Confirm that your organization permits this material to be used in Gemini Notebook and that data-security requirements are met. |

## Platform Limits and This Bundle

| Platform limit (checked 2026-12-10) | This bundle |
| --- | --- |
| Sources per notebook (excluding notes): free 50, Plus 100, Pro 300, Ultra 500 or 600 | 42 sources |
| Up to 500,000 words per source; local uploads up to 200 MB | Largest source about 300,000 words |
| Markdown (`.md`) is supported | All files are `.md` |
| Character limit for custom chat instructions: not stated officially | About 8,100 characters |

## Deployment Steps

1. Open Gemini Notebook (https://notebook.google.com/) and create a notebook, for example `SDTM Pedia - Internal Reference`.
2. Click **Add sources** on the left (or **Upload a source** in the creation dialog) and upload the 42 source files from `uploads/`. Do not upload `MANIFEST.md`.
3. Wait until all sources finish processing and confirm that the source list shows 42 items. When upgrading a v1.4 notebook, no source needs replacing (the files are byte-identical to v1.4); only notebooks from v1.2 or earlier need the old source `25_td_meta_ti_ts_oi.md` deleted (the new file is `25_td_meta_ti_ts_oi_di.md`).
4. In the **Chat** panel, select **Configure Chat**, choose **Custom**, paste the full contents of `instructions.md`, choose a response length if needed, and save.
5. Ask the questions in Basic Verification below.

## Basic Verification

- Ask about the meaning and Core status of `AESER` in the AE domain. The answer should cite its sources.
- Ask about the controlled terminology for `LBNRIND`. The answer should give the codelist.
- Ask about a variable that does not exist, such as `AESEVGR`. The answer should state that it is not a standard variable rather than invent attributes.

Note: Gemini Notebook answers only from the sources you added and states when a question falls outside them. The official help page also lists experimental agentic actions such as web search; their default setting is not documented.

## Team Sharing

- Share by email: give each person **Viewer** or **Editor** access. Personal Gmail accounts can share a notebook with up to 50 people and cannot share with Google Groups.
- Public link: you can make the notebook public; anyone with a Google account can open it through the link after signing in. You can also use **Copy link to chat view**, but viewers may still be able to see the sources.
- Give Editor access to a small number of maintainers and make clear that confidential project information, patient-level data and non-deidentified data must not be entered.

## Maintenance

- Before an update, verify the change in a separate test notebook; update the production notebook's sources or instructions only after verification.
- Record the update date, maintainer, change summary and verification result.

## Boundary of Use

This notebook is an aid for SDTM lookup and explanation. Formal submissions, medical coding, project-level mapping and quality control still require review by responsible staff under your organization's process.

## Official Documentation (checked 2026-12-10)

- Rename announcement: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
- Workspace update (redirects): https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
- Plans and limits: https://support.google.com/notebooklm/answer/16213268
- Sources: https://support.google.com/gemininotebook/answer/16215270
- Create and share a notebook: https://support.google.com/gemininotebook/answer/16206563
- Chat settings: https://support.google.com/gemininotebook/answer/16179559

Platform screens and plan conditions may change; the official documentation takes precedence.

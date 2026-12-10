# Gemini Skills Deployment Guide

This guide is for administrators who deploy SDTM Pedia in Gemini themselves. The deployment uses a Gemini skill: you upload the `sdtm-pedia` folder in this bundle (`SKILL.md` instructions plus 4 reference files) to create your own skill.

> **Platform change**: Gemini Gems have been replaced by skills. On personal Google accounts, Gems became read-only on 2026-11-17 and are removed from the Gemini app on 2026-12-17; on Workspace business, enterprise and non-profit accounts Gems remain until March 2027, and on education accounts until June 2027. The Gem deployment described in v1.4 no longer applies to personal accounts; this version uses a skill instead. The skill converted automatically from our former Gem is not offered as a demo for this project; please create your own by following this guide.
>
> **Knowledge base version**: the reference files in this bundle were generated for v1.3 from the knowledge base as of 2026-05-20 and were not regenerated in v1.4, so they lack the v1.4 addition to the PP examples. They also do not yet include the knowledge base repair of 2026-11-28 (`kb-2026.11.28`, 194 files revised). For the latest content, see `knowledge_base/` in this project's GitHub repository.

## Before You Start

| Item | Details |
| --- | --- |
| Account | A personal Google account signed in to the Gemini web app (gemini.google.com), aged 18 or over. The official help pages do not distinguish free and paid plans. For Workspace work and school accounts, skills are described as coming soon. |
| Material | The `sdtm-pedia/` folder in this bundle: `SKILL.md` (name, description and instructions) and 4 Markdown reference files, about 2.2 MB in total. |
| Data compliance | Confirm that your organization permits this material to be used in Gemini and that data-security requirements are met. |

## Platform Limits and This Bundle

| Platform limit (checked 2026-12-10) | This bundle |
| --- | --- |
| All files in a skill up to 100 MB in total | About 2.2 MB |
| Up to 100 files; `SKILL.md` up to 10 MB | 5 files; `SKILL.md` about 20 KB |
| `SKILL.md` must be in the root folder; the name uses lowercase letters, numbers and hyphens, up to 64 characters; the description is up to 1,024 characters | Name `sdtm-pedia`, matching the folder name; description about 340 characters |
| `.md` is supported | All files are `.md` |

## Deployment Steps

1. Open the Gemini web app (gemini.google.com), click **Customize** in the left sidebar, then click the **Skills** tab at the top of the page.
2. Click **Create** and choose **Upload**.
3. In the upload dialog, select the `sdtm-pedia` folder from this bundle, or open that folder and select all 5 files at once (`SKILL.md` plus the 4 reference files). `SKILL.md` must be at the root of what you select; do not rename the folder or the files.
4. The name, description and instructions are read from `SKILL.md`. Confirm that the name shows `sdtm-pedia` and that the attachments list 5 files, then click **Create**. It takes a few seconds before the skill appears in the list of installed skills.
5. Start a chat and type `@` (Gemini has replaced `/` with `@` for skills), for example `@sdtm`, select `sdtm-pedia`, and ask your question. Gemini may also use installed skills automatically. Ask the questions in Basic Verification below.

## Basic Verification

- Ask about the meaning and Core status of `AESER` in the AE domain. The answer should cite its basis.
- Ask when to use the `LB`, `MB` and `IS` domains. The answer should distinguish them.
- Ask about a variable that does not exist, such as `AESEVGR`. The answer should state that it is not a standard variable rather than invent attributes.

Note: this bundle does not include the full controlled terminology values; for specific term values, the answer directs you to the NCI EVS Browser. This platform has had no 17-question regression test since v1.4. On 2026-12-10 the bundle was deployed with a personal account following this guide and given a 4-question smoke test (the three questions above plus one AE example question): the answers were correct and quoted details from the examples in `03_domains_examples.md`. Google does not document how a skill reads its reference files, so please verify the deployment yourself.

## Team Sharing

- Skills can currently be shared and managed only in the Gemini web app. On the Skills page, share the skill, add people by email, and choose **Viewer** or **Editor**; an expiration date can be set.
- Sharing creates a copy of the skill in Google Drive. Google does not document an "anyone with the link" option for skills.
- Skills with a notebook attached cannot be shared; this bundle does not attach a notebook.
- Give Editor access to a small number of maintainers and make clear that confidential project information, patient-level data and non-deidentified data must not be entered.

## Maintenance

- Before an update, upload a test skill under another name (for example `sdtm-pedia-test`, changing both the folder name and `name` in `SKILL.md`); update the production skill only after verification.
- Record the update date, maintainer, change summary and verification result.

## Boundary of Use

This skill is an aid for SDTM lookup and explanation. Formal submissions, medical coding, project-level mapping and quality control still require review by responsible staff under your organization's process.

## Official Documentation (checked 2026-12-10)

- Create & manage skills: https://support.google.com/gemini/answer/17094296
- Transition from Gems to skills: https://support.google.com/gemini/answer/18560919
- Transfer skills (file format and limits): https://support.google.com/gemini/answer/18977944

Platform screens and plan conditions may change; the official documentation takes precedence.

# ChatGPT Projects Deployment Guide

This guide is for administrators who deploy SDTM Pedia in ChatGPT themselves. The deployment uses ChatGPT Projects: the project instructions and 9 knowledge files are added to one project.

> **Platform change**: ChatGPT custom GPTs are scheduled to retire on 2026-12-11 (2027-02-28 for FedRAMP workspaces and some enterprise workspaces with an approved deferral); after retirement, GPTs and their pages can no longer be opened. Personal accounts can no longer create GPTs. The GPT deployment described in v1.4 no longer applies; this version uses Projects instead. Migrating an existing GPT to a plugin is outside the scope of this guide.
>
> **Knowledge base version**: the knowledge files in this bundle were generated for v1.4 from the knowledge base as of 2026-05-22. They do not yet include the knowledge base repair of 2026-11-28 (`kb-2026.11.28`, 194 files revised). For the latest content, see `knowledge_base/` in this project's GitHub repository.

## Before You Start

| Item | Details |
| --- | --- |
| Account | ChatGPT Go, Plus, Pro, Business, Enterprise or Edu. The Free plan allows 5 files per project, which is not enough for the 9 files in this bundle. |
| Material | `system_prompt.md` (project instructions, about 6,000 characters) and the 9 Markdown files in `uploads/`, about 9.3 MB in total. |
| Data compliance | Confirm that your organization permits this material to be used in ChatGPT and that data-security requirements are met. |

## Platform Limits and This Bundle

| Platform limit (checked 2026-12-10) | This bundle |
| --- | --- |
| Files per project: Free 5, Go / Plus 25, Pro / Business / Enterprise / Edu 40 | 9 files |
| Up to 10 files per upload | All 9 files fit in one upload |
| Text files up to 2 million tokens each; documents up to 512 MB each | Largest file about 1.03 million tokens (estimated), about 4.0 MB |
| Character limit for project instructions: not stated officially | About 6,000 characters |
| Markdown (`.md`) is supported | All files are `.md` |

## Deployment Steps

1. In the ChatGPT web app, hover over **Projects** in the left sidebar and click **+** (New project).
2. Enter a project name such as `SDTM Pedia - Internal Reference` and click **Create project**.
3. Click **•••** in the upper-right corner of the project, choose **Project settings**, and paste the full contents of `system_prompt.md` into the **Instructions** field. A save button appears only after you edit the field; click it, or the instructions are not kept.
4. On the project page, add files and upload all 9 files from `uploads/` at once. In the 2026-12-10 test this was done from the project's sources tab; button names can differ by interface language. Keep the file names unchanged; the instructions refer to the files by name.
5. Start a conversation in the project and ask the questions in Basic Verification below.

## Basic Verification

- Ask about the meaning, Core status and controlled terminology of `AESER` in the AE domain. The answer should cite its basis.
- Ask when to use the `LB`, `MB` and `IS` domains. The answer should distinguish them.
- Ask about a variable that does not exist, such as `AESEVGR`. The answer should state that it is not a standard variable rather than invent attributes.

If answers are clearly off, check that the instructions were pasted in full and that all 9 files were uploaded and appear in the project's source list.

## Team Sharing

- Click **Share** in the project. You can invite members by email (Business / Enterprise / Edu can also invite by name or workspace group) with **Chat** permission (use the project and see its files and instructions) or **Edit** permission (also change instructions, add or remove files, and invite others).
- You can also set the link to **Anyone with a link**: any logged-in ChatGPT user who has the link can join the project.
- The collaborator limit depends on the owner's plan: Free 5, Go / Plus 10, Pro / Business / Enterprise / Edu 100. Shared projects automatically use project-only memory.
- A shared project is an invitation to collaborate, not a public demo page; members can see the project's chats, files and instructions. Give Edit permission to a small number of maintainers and make clear that confidential project information, patient-level data and non-deidentified data must not be entered.

## Maintenance

- Before an update, verify the change in a separate test project; update the production project only after verification.
- Record the update date, maintainer, change summary and verification result.

## Boundary of Use

This project is an aid for SDTM lookup and explanation. Formal submissions, medical coding, project-level mapping and quality control still require review by responsible staff under your organization's process.

## Official Documentation (checked 2026-12-10)

- Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Custom GPT retirement and migration FAQ: https://help.openai.com/en/articles/20001519
- Uploading files to ChatGPT: https://help.openai.com/en/articles/8555545

Platform screens and plan conditions may change; the official documentation takes precedence.

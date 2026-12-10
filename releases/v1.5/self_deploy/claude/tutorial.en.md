# Claude Projects Deployment Guide

This guide is for administrators who deploy SDTM Pedia in Claude themselves. The deployment uses a classic Claude Project: the project instructions and 19 knowledge files are added to one project.

> **Knowledge base version**: the knowledge files in this bundle were generated for v1.4 from the knowledge base as of 2026-05-22. They do not yet include the knowledge base repair of 2026-11-28 (`kb-2026.11.28`, 194 files revised). For the latest content, see `knowledge_base/` in this project's GitHub repository.

## Before You Start

| Item | Details |
| --- | --- |
| Account | A paid individual plan (Pro / Max / Ultra) or Team / Enterprise. |
| Why a paid plan | Free accounts can create projects (up to five), but this bundle is about 1.28 million tokens (estimated), more than the context window, so it relies on project retrieval (RAG). RAG is available on paid plans only. |
| Project type | Use a **classic** project. Projects on the new version (beta) cannot be shared with others. |
| Material | `system_prompt.md` (project instructions) and the 19 Markdown files in `uploads/`, about 4.6 MB in total. |
| Data compliance | Confirm that your organization permits this material to be used in Claude and that data-security requirements are met. |

## Platform Limits and This Bundle

| Platform limit (checked 2026-12-10) | This bundle |
| --- | --- |
| Project files up to 30 MB each | Largest file about 1.0 MB |
| No limit on file count, but content must fit the context window; RAG activates automatically near the limit and expands capacity by up to about 10 times | 19 files, about 1.28 million tokens (estimated); relies on RAG |
| The official file-type list does not include `.md` | Tested on 2026-12-10: `.md` files upload directly (all 19 in one go); if an upload is rejected, rename the extension to `.txt` and upload again |

## Deployment Steps

1. Open Claude, go to Projects and create a new project (claude.ai/projects/create). In a test on 2026-12-10 the creation screen had only the name and goal fields and no **Project coordinator** switch, and the result was a classic project. If your screen does show that switch, turn it off.
2. Enter a project name such as `SDTM Pedia - Internal Reference` and create the project.
3. In the project's right-hand panel, click **Add** next to **Instructions**, paste the full contents of `system_prompt.md`, and click **Save instructions**.
4. In the same panel, click **Add** next to **Context** (the current name of the project knowledge area), choose **Upload from device**, and select all 19 files from `uploads/` at once. The panel should then show "Context · 19 files". Keep the file names unchanged; the instructions refer to the files by name.
5. Start a conversation in the project and ask the questions in Basic Verification below.

## Basic Verification

- Ask about the meaning, Core status and controlled terminology of `AESER` in the AE domain. The answer should cite its basis.
- Ask when to use the `LB`, `MB` and `IS` domains. The answer should distinguish them.
- Ask about a variable that does not exist, such as `AESEVGR`. The answer should state that it is not a standard variable rather than invent attributes.

If answers are clearly off, check that the instructions were pasted in full, that all 19 files were uploaded, and that the project was not created on the new version.

The answer language can follow the personal preferences in your Claude account settings: if those preferences ask for a particular language, Claude may answer in it even when you ask in another language.

## Team Sharing

- Classic projects can be shared within an organization on **Team / Enterprise** plans only: click **Share project** in the project, add members by email or share with the whole organization, and choose **Can view** or **Can edit**. Organization owners can turn project sharing off in the organization settings.
- Individual plans (Free / Pro / Max / Ultra) have no project sharing; each user deploys their own project.
- Give edit permission to a small number of maintainers. Before sharing, make clear that confidential project information, patient-level data and non-deidentified data must not be entered.

## Maintenance

- Before an update, verify the change in a separate test project; update the production project only after verification.
- Record the update date, maintainer, change summary and verification result.

## Boundary of Use

This project is an aid for SDTM lookup and explanation. Formal submissions, medical coding, project-level mapping and quality control still require review by responsible staff under your organization's process.

## Official Documentation (checked 2026-12-10)

- What are projects?: https://support.claude.com/en/articles/9517075-what-are-projects
- How can I create and manage projects?: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects
- RAG for projects: https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects
- Upload files to Claude: https://support.claude.com/en/articles/8241126-upload-files-to-claude
- Control project sharing: https://support.claude.com/en/articles/9927533-control-project-sharing-for-your-organization

Platform screens and plan conditions may change; the official documentation takes precedence.

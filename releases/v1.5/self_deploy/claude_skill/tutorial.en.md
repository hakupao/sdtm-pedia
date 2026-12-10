# Claude Skills Deployment Guide

This guide is for administrators who deploy SDTM Pedia as a Claude skill. The skill consists of `SKILL.md` (name, description and usage rules) and the complete knowledge base (the `kb/` folder, 296 Markdown files). Based on its description, Claude loads the skill automatically for SDTM questions and reads the relevant files as needed.

> **Knowledge base version**: this skill contains the knowledge base as of 2026-11-28 (`kb-2026.11.28`), the newest content among the v1.5 bundles; the bundles for the other four platforms remain at the 2026-05-22 version. Unlike the other bundles, this skill is not compressed or merged: it includes the full variable definitions, assumptions, examples and controlled terminology values.

## Before You Start

| Item | Details |
| --- | --- |
| Account | The Claude Help Center lists skills for Free, Pro, Max, Ultra, Team and Enterprise. The Claude developer documentation lists custom skills for paid plans only. The two sources differ; what your account shows takes precedence. |
| Code execution | Code execution must be on. On individual plans, turn on **Code execution and file creation** (called **Create and edit files** in the updated layout) under **Settings > Capabilities**. On Team / Enterprise plans, organization owners control it (on by default for Team). |
| Material | `sdtm-pedia-skill_v1.5.zip` from the release page (about 1.8 MB; the ZIP root is the `sdtm-pedia/` folder), or the `sdtm-pedia/` folder in this bundle, zipped yourself with the folder at the root of the ZIP. |
| Data compliance | Confirm that your organization permits this material to be used in Claude and that data-security requirements are met. |

## Platform Requirements and This Bundle

| Platform requirement (checked 2026-12-10) | This bundle |
| --- | --- |
| The ZIP must have the skill folder at its root, containing `SKILL.md` | `sdtm-pedia/SKILL.md` |
| Name up to 64 characters, lowercase letters, numbers and hyphens only, without "claude" or "anthropic" | `sdtm-pedia` |
| Description up to 200 characters (Help Center; the developer documentation allows 1,024) | 177 characters |
| `SKILL.md` body recommended under 500 lines | 56 lines |
| ZIP size and file-count limits: no figures published | ZIP about 1.8 MB, 297 files (about 9.5 MB unzipped) |

## Deployment Steps (claude.ai)

1. Turn on code execution as described above.
2. Click **Plugins** in the left sidebar (or go to claude.ai/plugins), click **Add**, choose **Upload plugin**, and select `sdtm-pedia-skill_v1.5.zip`. If your sidebar still shows **Customize**, go to **Customize > Skills**, click **+**, choose **+ Create skill**, then **Upload a skill**.
3. After the upload, confirm that `sdtm-pedia` appears in the list and that its switch is on. Claude does not use a skill whose switch is off.
4. Start a conversation and ask an SDTM question. According to the official documentation, Claude invokes the skill automatically based on its description; you do not need to select it. Ask the questions in Basic Verification below.

> Note: this project has tested the skill only in Claude Code; uploading and automatic invocation on claude.ai have not yet been tested by this project. If the upload reports a missing `skill.md`, rename `SKILL.md` to lowercase `skill.md`, zip the folder again, upload it, and let the maintainers know.

## Using the Skill in Claude Code (optional)

Copy the `sdtm-pedia/` folder to `~/.claude/skills/` (available in all projects) or to a project's `.claude/skills/`. In a self-test on 2026-12-10 with Claude Code 2.1.341, all three questions (a variable's values, a variable that does not exist, and a question in Japanese) invoked the skill automatically and were answered consistently with the knowledge base.

## Basic Verification

- Ask for the allowed values and Core status of `AESER` in the AE domain. The answer should give Y / N and Core Exp, with its basis.
- Ask about the controlled terminology for `LBNRIND`. The answer should give codelist C78736 and its values.
- Ask about a variable that does not exist, such as `AESEVGR`. The answer should first state that it is not a standard variable rather than invent attributes.

If Claude does not invoke the skill, check that code execution is on and the skill's switch is on, and mention SDTM explicitly in the question.

The answer language can follow the personal preferences in your Claude account settings: if those preferences ask for a particular language, Claude may answer in it even when you ask in another language.

## Team Sharing

- **Team / Enterprise**: you can share skills you created with specific colleagues (sharing with groups is Enterprise only) or publish them to the organization (Publish to org).
- **Other plans**: each user uploads the skill to their own account.
- Make clear that confidential project information, patient-level data and non-deidentified data must not be entered.

## Maintenance

- Before an update, upload a test skill under another name (for example, change both the folder name and `name` in `SKILL.md` to `sdtm-pedia-test`); replace the production skill only after verification.
- Record the update date, maintainer, change summary and verification result.

## Boundary of Use

This skill is an aid for SDTM lookup and explanation. Formal submissions, medical coding, project-level mapping and quality control still require review by responsible staff under your organization's process.

## Official Documentation (checked 2026-12-10)

- Use skills in Claude: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- How to create custom skills: https://support.claude.com/en/articles/12512198
- Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

Platform screens and plan conditions may change; the official documentation takes precedence.

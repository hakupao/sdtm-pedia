# S14 R1 — oh-my-claudecode:critic (全文)

You are an independent reviewer (read-only: do not edit files). Repo: /Users/bojiangzhang/orca/workspaces/sdtm-pedia/osprey, branch hakupao/docs-multi-platform-web. Today is 2026-12-10.

Context (owner decisions, already settled — do not re-litigate): the multi-platform deployment line was unfrozen; tutorials rewritten for current platform methods: Claude Projects (classic), new Claude Skills, ChatGPT Projects (custom GPTs retire 2026-12-11), Gemini Skills (Gems replaced), Gemini Notebook (NotebookLM renamed). Release v1.5 in releases/v1.5/ (v1.4 must stay untouched). Four bundles reuse v1.4 knowledge files (KB as of 2026-05-22) and must say they lack the 194-file KB repair of 2026-11-28 (kb-2026.11.28); the Claude Skill uses kb-2026.11.28 and must be marked as the latest. Old test scores (2026-04/05) must be kept as historical records, labelled with test date and the old deployment names, never presented as current. Retired live-demo links (ChatGPT GPT, Gemini Gem) must be removed. The Gemini auto-converted skill must NOT be offered as a demo. Tutorials must be formal written style in zh / en / ja (正式书面语 / formal English / です・ます調).

Ground truth for platform facts: .work/13_platforms_refresh/evidence/official_docs/*.md (excerpts of official pages fetched 2026-12-10). Treat anything not supported there as unverified; unverified facts must be phrased as such or omitted.

Review scope:
1. releases/v1.5/self_deploy/*/tutorial.{zh,en,ja}.md (15 files), releases/v1.5/self_deploy/gemini/sdtm-pedia/SKILL.md frontmatter, tools/claude_skill/SKILL.md.
2. releases/v1.5/{README,USER_GUIDE,PLATFORM_COMPARISON,KNOWN_LIMITATIONS,CHANGELOG}.*.md and CHANGELOG.md (only the v1.5 parts).
3. Site data/copy: web/src/data/{platforms.json,compare-dimensions.json,downloads.json,platform-names.ts,platform-metrics.ts}, web/src/i18n/{metrics.ts,ui.zh.json,ui.en.json,ui.ja.json,landing.ts (platformsLink only)}, web/src/components/astro/{PlatformsSection,PlatformMetrics,DownloadsSection}.astro.
Use `git diff main -- <path>` to see what changed.

Check: (a) factual claims vs the evidence files (numbers, dates, menu names, plan names, sharing rules); (b) internal consistency across zh/en/ja and across tutorial / release docs / site (same numbers everywhere, e.g. file counts, sizes, character counts — verify numbers by running commands such as wc / python char counts / du where useful); (c) KB-version and historical-score labelling requirements above; (d) overclaims (e.g. stating untested behaviour as fact, tense issues around 2026-12-11 which is tomorrow); (e) style: formal register, natural phrasing in each language, no machine-translation smell, no internal jargon in user-facing text.

Output: a findings list, each with severity (BLOCKER / MAJOR / MINOR), file:line, what is wrong, and the evidence. End with an overall verdict PASS / PASS-WITH-FIXES / FAIL. Be concrete and strict; do not pad.

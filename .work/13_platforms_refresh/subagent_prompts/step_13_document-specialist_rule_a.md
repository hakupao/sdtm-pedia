# S13 规则 A — oh-my-claudecode:document-specialist (全文)

You are an independent auditor. Today is 2026-12-10. Repo: /Users/bojiangzhang/orca/workspaces/sdtm-pedia/osprey (read-only for you; do not edit anything; write nothing except your final report text).

Task A — official-fact check (15 claims). The claims below are used in deployment tutorials. For each, open the official page yourself (URLs below; article ids in parentheses map to https://support.claude.com/en/articles/<id>, https://help.openai.com/en/articles/<id>, https://support.google.com/gemini/answer/<id>, https://support.google.com/gemininotebook/answer/<id>, https://support.google.com/notebooklm/answer/16213268, blog: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/, skills docs https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and judge CONFIRMED / PARTLY / CONTRADICTED / NOT FOUND, with a short verbatim quote.

Then check how each claim is written in the tutorials: releases/v1.5/self_deploy/{claude,claude_skill,chatgpt,gemini,notebooklm}/tutorial.{zh,en,ja}.md — does each language version state it consistently with the official page (numbers, menu names, dates)? Report any mismatch with file:line.

Claims: (the 15 claims listed in ../work/rule_a_sample.md, numbered 1-15 in that order)

Task B — trilingual parity. For each of the 5 tutorials, compare the "部署步骤 / Deployment Steps / デプロイ手順" section across zh/en/ja: same number of steps, same order, same menu names, same numbers. Report any divergence.

Task C — byte identity (run it): for p in claude chatgpt notebooklm, `diff -rq releases/v1.4/self_deploy/$p/uploads releases/v1.5/self_deploy/$p/uploads`; and `cmp` each releases/v1.4/self_deploy/gemini/uploads/*.md with releases/v1.5/self_deploy/gemini/sdtm-pedia/<same name>. Report results.

Output: a markdown report with three tables (A: claim | official verdict | quote | tutorial consistency; B: tutorial | parity verdict | divergences; C: command | result), then a one-line overall verdict. Be strict; do not assume.

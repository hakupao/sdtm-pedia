// Quantified four-platform comparison (platforms page + compare page).
// Every number is copied from a frozen record in this repo; nothing is estimated.
// Re-check with the commands in web/qa/redesign-2026-12/round3/REPORT.md §3.
//
// Test set: smoke v4, 17 questions, strict scoring (correct 1 / partly correct 0.5 / wrong 0).
//   archive/ai_platforms/SMOKE_V4.md §3 "总分汇总" (R1, 2026-04-22): Claude 17, ChatGPT 16.5,
//   NotebookLM 15, Gemini 12.0. Gemini was re-run after a prompt revision (R2, 2026-04-23):
//   archive/ai_platforms/gemini_gems/dev/evidence/smoke_v4_r2_results.md → 16.0/17.
//   Per-group split from the per-question matrix (SMOKE_V4.md §3 "评分矩阵") and, for Gemini R2,
//   archive/ai_platforms/retrospectives/R2_RETROSPECTIVE.md §1 (Q1-Q10 9.5, AHP 3/3, bonus 3.5).
// v1.4 regression check (4 targeted questions, 2026-05-20, after the v1.4 prompt rewrite):
//   .work/07_release_v1_4/b1_sanity/b1_UI_aggregate.md — Claude / ChatGPT / NotebookLM 4/4;
//   Gemini 3/4, then its prompt was changed again and testing stopped by owner decision
//   (releases/v1.4/BUILD_MANIFEST.json "MAINTAINED_NO_SANITY_TEST"): shown as 3/4 + "not re-tested".
// Gemini's R2 prompt (v6) added explicit rules for the three false-premise probes it failed in R1
//   (archive/ai_platforms/gemini_gems/dev/archive/drafts/v6_draft/system_prompt_v6.md L151/L173/L186-192), so its re-test is not independent; the
//   copy says so and its premise cell gets no "best" mark.
// Deployed bundle: releases/v1.6/self_deploy/<platform>/uploads/ (file count; NotebookLM excludes
//   MANIFEST.md); sizes in MiB from .work/14_platforms_kb_refresh/evidence/step_04_limits.md.

export type PlatformKey = 'claude' | 'chatgpt' | 'gemini' | 'notebooklm';

export const SMOKE_TOTAL = 17;
export const GROUP_TOTALS = { core: 10, premise: 3, extended: 4 } as const;
export const CHECK_TOTAL = 4;

export interface PlatformMetric {
  key: PlatformKey;
  score: number; // out of SMOKE_TOTAL
  retest?: { first: number }; // score shown is a re-run; `first` is the first-round score
  core: number; // Q1-Q10
  premise: number; // 3 false-premise probes
  premiseTuned?: boolean; // score obtained after instructions were revised for these probes
  extended: number; // Q11-Q14
  check: number; // v1.4 check, out of CHECK_TOTAL
  checkStale?: boolean; // instructions changed after the check and were not re-tested
  files: number; // files (NotebookLM: sources) in the v1.6 upload set
  sizeMB: number;
}

export const PLATFORM_METRICS: PlatformMetric[] = [
  { key: 'claude', score: 17, core: 10, premise: 3, extended: 4, check: 4, files: 19, sizeMB: 4.7 },
  { key: 'chatgpt', score: 16.5, core: 9.5, premise: 3, extended: 4, check: 4, files: 9, sizeMB: 9.5 },
  { key: 'gemini', score: 16, retest: { first: 12 }, core: 9.5, premise: 3, premiseTuned: true, extended: 3.5, check: 3, checkStale: true, files: 4, sizeMB: 2.4 },
  { key: 'notebooklm', score: 15, core: 9, premise: 3, extended: 3, check: 4, files: 42, sizeMB: 9.6 },
];

export const metricOf = (key: string) => PLATFORM_METRICS.find((m) => m.key === key);
export const pct = (n: number, total: number) => Math.round((n / total) * 100);
export const fmt = (n: number) => (Number.isInteger(n) ? String(n) : n.toFixed(1));

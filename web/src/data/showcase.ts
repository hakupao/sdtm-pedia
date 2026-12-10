// Landing-page facts. Every number is written at build time and carries its
// measurement scope; see the comment beside each for how it was checked.
export const KB_TAG = 'kb-2026.11.28'; // `git tag | grep kb-` (latest KB tag)
export const KB_SITE = 'https://sdtm.bojiangz.com'; // this site (primary entry)
export const QA_URL = 'https://sdtm.bojiang.org'; // sdtm-rag Q&A site
export const REPO_KB = 'https://github.com/hakupao/sdtm-pedia';
export const REPO_RAG = 'https://github.com/hakupao/sdtm-rag';
export const kbBlob = (path: string) => `${REPO_KB}/blob/${KB_TAG}/knowledge_base/${path}`;
export const kbTree = (path: string) => `${REPO_KB}/tree/${KB_TAG}/knowledge_base/${path}`;

export const STATS = {
  // sdtm-rag data/meta/meta.yaml (generated from knowledge_base/): domains with
  // counts_toward_63, sum of their variables, codelists and sum of term_count.
  domains: 63,
  variables: 1917,
  uniqueVariables: 1523, // knowledge_base/VARIABLE_INDEX.md header
  codelists: 1005,
  terms: 37939,
  // METHODOLOGY.md §2 / archive/deep_verification/RETROSPECTIVE.md
  pdfAtoms: 12487,
  kbAtoms: 10435,
  coverage: '99.02%', // atom-level coverage, adjusted denominator
  hallucinated: 0,
  spotCheckError: '3.3% (2/60)',
  unadjudicated: 437,
  // sdtm-rag eval, rerun 2026-12-10: retrieval-only, not answer quality.
  recall: '99.2%',
  evalQuestions: 140,
  chunks: 4333,
  providers: 8,
  // sdtm-rag README 2026-12-10 (Engineering row): backend passed / skipped; frontend 161 per the later README update.
  // Re-run 2026-12-10 in a fresh clone (no data/study, shallow submodule): 3723 passed, 63 skipped =
  // 54 study data + 5 no index + 1 no kb tag + 3 Playwright browser gates (module-level skips,
  // hence collect-only shows 3783/3786 = 3723 + 60 runnable + 3 slow deselected).
  backendTests: 3723,
  backendSkipped: 63,
  frontendTests: 161,
  pdfPages: 535, // SDTMIG 461 + SDTM Model 74 (METHODOLOGY.md §1)
  termFiles: 91,
  modelChapters: 6,
  igChapters: 6,
};

export const EVAL_ROWS = [
  { key: 'single', n: 40, pct: 100 },
  { key: 'mixed', n: 25, pct: 100 },
  { key: 'cross', n: 50, pct: 99.0 },
  { key: 'concept', n: 25, pct: 97.3 },
] as const;
export const EVAL_DATE = '2026-12-10';
export const EVAL_CMD =
  'python -m eval.run_eval eval/test_set_v3.yml --retrieval-only --hybrid --structured-lookup';

// Observation classes in the order the filter chips show them.
export const CLASS_ORDER = [
  'Findings',
  'Findings About',
  'Events',
  'Interventions',
  'Trial Design',
  'Special-Purpose',
  'Relationship',
  'Study Reference',
] as const;

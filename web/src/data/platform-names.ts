// Display names of the five v1.5 deployment options, plus the names under which the four
// original deployments were tested in 2026-04/05 (Claude Projects, ChatGPT GPT, Gemini Gem,
// NotebookLM). The test scores belong to those historical deployments, not to the v1.5 ones.
export const PLATFORM_KEYS = ['claude', 'claude-skill', 'chatgpt', 'gemini', 'notebooklm'] as const;
export type DeployKey = (typeof PLATFORM_KEYS)[number];

export const PLATFORM_NAMES: Record<DeployKey, string> = {
  claude: 'Claude Projects',
  'claude-skill': 'Claude Skills',
  chatgpt: 'ChatGPT Projects',
  gemini: 'Gemini Skills',
  notebooklm: 'Gemini Notebook',
};

export const TESTED_AS: Record<string, string> = {
  claude: 'Claude Projects',
  chatgpt: 'ChatGPT GPT',
  gemini: 'Gemini Gem',
  notebooklm: 'NotebookLM',
};

export const nameOf = (key: string) => PLATFORM_NAMES[key as DeployKey] ?? key;

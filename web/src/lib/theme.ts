export type ThemeChoice = 'light' | 'dark' | 'system';
export type EffectiveTheme = 'light' | 'dark';

const KEY = 'theme';

export function getStoredTheme(): ThemeChoice {
  let v: string | null = null;
  try { v = localStorage.getItem(KEY); } catch { return 'system'; }
  return v === 'light' || v === 'dark' || v === 'system' ? v : 'system';
}

export function setStoredTheme(t: ThemeChoice): void {
  try { localStorage.setItem(KEY, t); } catch { /* private mode: not remembered */ }
}

export function applyTheme(t: ThemeChoice): void {
  if (t === 'system') {
    document.documentElement.removeAttribute('data-theme');
  } else {
    document.documentElement.dataset.theme = t;
  }
}

export function resolveEffectiveTheme(): EffectiveTheme {
  const stored = getStoredTheme();
  if (stored === 'light' || stored === 'dark') return stored;
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

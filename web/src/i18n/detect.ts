// Language choice for the site root `/` (owner decision 2026-12-10):
// 1. a language the visitor picked by hand (remembered in localStorage) wins;
// 2. otherwise follow the browser: the first entry of navigator.languages whose
//    primary subtag is zh / ja / en (in the browser's own preference order);
// 3. nothing matches → English.
// Deep links (`/zh/...`) are never redirected; only `/` is decided here.
import { supportedLangs, type Lang } from './helpers';

export const LANG_KEY = 'lang';
export const FALLBACK_LANG: Lang = 'en';

export function isLang(v: unknown): v is Lang {
  return typeof v === 'string' && (supportedLangs as string[]).includes(v);
}

export function matchBrowserLang(languages: readonly string[]): Lang | null {
  for (const tag of languages) {
    const primary = tag.toLowerCase().split(/[-_]/)[0];
    if (isLang(primary)) return primary;
  }
  return null;
}

export function pickLang(stored: string | null, languages: readonly string[]): Lang {
  if (isLang(stored)) return stored;
  return matchBrowserLang(languages) ?? FALLBACK_LANG;
}

export function readStoredLang(): Lang | null {
  try {
    const v = localStorage.getItem(LANG_KEY);
    return isLang(v) ? v : null;
  } catch {
    return null;
  }
}

/** `lang` = remember a manual pick; `null` = forget it and follow the browser again. */
export function storeLang(lang: Lang | null): void {
  try {
    if (lang) localStorage.setItem(LANG_KEY, lang);
    else localStorage.removeItem(LANG_KEY);
  } catch { /* private mode: the pick just isn't remembered */ }
}

export function browserLanguages(): string[] {
  if (typeof navigator === 'undefined') return [];
  return navigator.languages?.length ? [...navigator.languages] : navigator.language ? [navigator.language] : [];
}

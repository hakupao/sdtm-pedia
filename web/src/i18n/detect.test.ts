import { describe, it, expect, beforeEach } from 'vitest';
import { matchBrowserLang, pickLang, readStoredLang, storeLang } from './detect';

describe('language detection', () => {
  beforeEach(() => localStorage.clear());

  it('follows the browser preference order, primary subtag only', () => {
    expect(matchBrowserLang(['zh-CN', 'en'])).toBe('zh');
    expect(matchBrowserLang(['zh-TW'])).toBe('zh');
    expect(matchBrowserLang(['ja-JP', 'en-US', 'en'])).toBe('ja');
    expect(matchBrowserLang(['en-GB'])).toBe('en');
    expect(matchBrowserLang(['fr-FR', 'ja'])).toBe('ja');
    expect(matchBrowserLang(['de', 'ko'])).toBeNull();
  });

  it('falls back to English when nothing matches', () => {
    expect(pickLang(null, ['de-DE', 'ko'])).toBe('en');
    expect(pickLang(null, [])).toBe('en');
  });

  it('a remembered manual pick beats the browser; junk values are ignored', () => {
    expect(pickLang('ja', ['zh-CN'])).toBe('ja');
    expect(pickLang('xx', ['zh-CN'])).toBe('zh');
  });

  it('storeLang remembers and forgets', () => {
    storeLang('en');
    expect(readStoredLang()).toBe('en');
    storeLang(null);
    expect(readStoredLang()).toBeNull();
  });
});

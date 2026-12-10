import { describe, it, expect } from 'vitest';
import { PLATFORM_METRICS, SMOKE_TOTAL, GROUP_TOTALS, CHECK_TOTAL } from './platform-metrics';
import dims from './compare-dimensions.json';
import { METRICS } from '../i18n/metrics';

describe('platform metrics', () => {
  it('covers the four platforms once', () => {
    expect(PLATFORM_METRICS.map((m) => m.key).sort()).toEqual(['chatgpt', 'claude', 'gemini', 'notebooklm']);
  });

  it('group scores add up to the total and stay within their maxima', () => {
    expect(GROUP_TOTALS.core + GROUP_TOTALS.premise + GROUP_TOTALS.extended).toBe(SMOKE_TOTAL);
    for (const m of PLATFORM_METRICS) {
      expect(m.core + m.premise + m.extended).toBe(m.score);
      expect(m.core).toBeLessThanOrEqual(GROUP_TOTALS.core);
      expect(m.premise).toBeLessThanOrEqual(GROUP_TOTALS.premise);
      expect(m.extended).toBeLessThanOrEqual(GROUP_TOTALS.extended);
      expect(m.check).toBeLessThanOrEqual(CHECK_TOTAL);
    }
  });

  it('compare table numbers match the metrics source', () => {
    const score = dims.find((d) => d.key === 'score')!;
    const foot = dims.find((d) => d.key === 'footprint')!;
    const check = dims.find((d) => d.key === 'regression-check')!;
    for (const m of PLATFORM_METRICS) {
      const v = score.values[m.key as keyof typeof score.values];
      for (const lang of ['zh', 'en', 'ja'] as const) {
        expect(v[lang].startsWith(`${m.score}/${SMOKE_TOTAL}`)).toBe(true);
        expect(v[lang]).toContain(`${Math.round((m.score / SMOKE_TOTAL) * 100)}%`);
        const f = foot.values[m.key as keyof typeof foot.values][lang];
        expect(f).toContain(String(m.files));
        expect(f).toContain(`${m.sizeMB} MB`);
        const c = check.values[m.key as keyof typeof check.values][lang];
        if (m.checkStale) {
          expect(c).toContain(`${m.check}/${CHECK_TOTAL}`);
          expect(c).toContain(METRICS[lang].staleCheck);
        }
        else expect(c).toBe(`${m.check}/${CHECK_TOTAL}`);
      }
    }
  });

  it('copy has the same number of notes in every language', () => {
    expect(METRICS.en.notes.length).toBe(METRICS.zh.notes.length);
    expect(METRICS.ja.notes.length).toBe(METRICS.zh.notes.length);
  });
});

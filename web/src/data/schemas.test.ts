// web/src/data/schemas.test.ts
//
// Phase 9 / C-P6-7 — regression guard that the canonical JSON data files
// validate against the published schemas. If a schema change lands without
// the JSON being updated (or vice versa), this test fails loud at CI time
// rather than silently rendering broken data on the live site.
import { describe, it, expect } from 'vitest';
import downloadsRaw from './downloads.json';
import dimsRaw from './compare-dimensions.json';
import { DownloadsSchema, DimensionsSchema } from './schemas';
import { PLATFORM_KEYS } from './platform-names';
import platforms from './platforms.json';

describe('data schemas', () => {
  it('downloads.json parses', () => {
    expect(() => DownloadsSchema.parse(downloadsRaw)).not.toThrow();
  });

  it('downloads.json covers every deployment option and names files after its tag', () => {
    const d = DownloadsSchema.parse(downloadsRaw);
    expect([...new Set(d.bundles.map((b) => b.platform))].sort()).toEqual([...PLATFORM_KEYS].sort());
    for (const b of d.bundles) expect(b.filename.endsWith(`_${d.tag}.zip`)).toBe(true);
  });

  it('platforms.json lists the five deployment options in order, each with a KB version', () => {
    expect(platforms.map((p) => p.key)).toEqual([...PLATFORM_KEYS]);
    for (const p of platforms) {
      for (const lang of ['zh', 'en', 'ja'] as const) {
        expect(p.kb[lang]).toMatch(/2026-(05-20|05-22|11-28)/);
        if (!p.shareUrl) expect(p.liveNote[lang]).toBeTruthy();
      }
    }
  });

  it('compare-dimensions.json parses', () => {
    expect(() => DimensionsSchema.parse(dimsRaw)).not.toThrow();
  });

  it('compare-dimensions.json: every dimension has all 3 lang labels and values', () => {
    const dims = DimensionsSchema.parse(dimsRaw);
    expect(dims.length).toBeGreaterThan(0);
    for (const d of dims) {
      expect(d.label.zh).toBeTruthy();
      expect(d.label.en).toBeTruthy();
      expect(d.label.ja).toBeTruthy();
      for (const platform of PLATFORM_KEYS) {
        expect(d.values[platform].zh).toBeTruthy();
        expect(d.values[platform].en).toBeTruthy();
        expect(d.values[platform].ja).toBeTruthy();
      }
    }
  });
});

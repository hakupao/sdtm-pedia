import { describe, it, expect } from 'vitest';
import domains from './domains.json';
import { CLASS_ORDER, STATS } from './showcase';

describe('domains.json', () => {
  it('has the 63 counted SDTM domains, unique codes', () => {
    expect(domains.length).toBe(STATS.domains);
    expect(new Set(domains.map((d) => d.code)).size).toBe(63);
  });
  it('class counts match the KB spec headers', () => {
    const c: Record<string, number> = {};
    for (const d of domains) c[d.class] = (c[d.class] ?? 0) + 1;
    expect(c).toEqual({
      Findings: 30, 'Findings About': 2, Events: 7, Interventions: 7,
      'Trial Design': 7, 'Special-Purpose': 5, Relationship: 4, 'Study Reference': 1,
    });
    for (const k of Object.keys(c)) expect(CLASS_ORDER).toContain(k);
  });
  it('labels are clean', () => {
    for (const d of domains) expect(d.label).not.toMatch(/\[|\]/);
  });
});

// web/src/components/react/CompareFilter.tsx
import { useState } from 'react';
import platforms from '../../data/platforms.json';
import { getUIStrings, type Lang } from '../../i18n/helpers';
import { Icon } from './Icon';
import { METRICS } from '../../i18n/metrics';

interface Dim {
  key: string;
  label: Record<Lang, string>;
  values: Record<string, Record<Lang, string>>;
  winners: string[];
}

interface Props { dims: Dim[]; lang: Lang; }

const NAMES: Record<string, string> = { claude: 'Claude', chatgpt: 'ChatGPT', gemini: 'Gemini', notebooklm: 'NotebookLM' };

export function CompareFilter({ dims, lang }: Props) {
  const [q, setQ] = useState('');
  const t = getUIStrings(lang);
  const lower = q.toLowerCase().trim();
  const filtered = lower
    ? dims.filter((d) => d.label[lang].toLowerCase().includes(lower))
    : dims;

  return (
    <>
      <label className="filter-box">
        <Icon name="filter" size={16} />
        <input
          type="search"
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder={t['compare.filter.placeholder']}
          aria-label={t['compare.filter.label']}
        />
      </label>
      <div className="p-table-wrap">
        <table className="p-table">
          <thead>
            <tr>
              <th scope="col">{t['table.dimension']}</th>
              {platforms.map((p) => (
                <th key={p.key}>{NAMES[p.key] ?? p.name}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {filtered.map((d) => (
              <tr key={d.key}>
                <th scope="row">{d.label[lang]}</th>
                {platforms.map((p) => (
                  <td key={p.key} className={d.winners.includes(p.key) ? 'win' : ''}>
                    {d.values[p.key][lang]}
                    {d.winners.includes(p.key) && <span className="sr-only"> ({METRICS[lang].best})</span>}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

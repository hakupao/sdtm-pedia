import { useEffect, useState } from 'react';
import { getStoredTheme, setStoredTheme, applyTheme, type ThemeChoice } from '../../lib/theme';
import { Icon } from './Icon';

// Default is "system" (follows prefers-color-scheme); light/dark are manual overrides.
const CHOICES: ThemeChoice[] = ['system', 'light', 'dark'];
const ICON = { system: 'monitor', light: 'sun', dark: 'moon' } as const;

interface Props {
  navLabel: string;
  labels: Record<ThemeChoice, string>;
}

export function ThemeToggle({ navLabel, labels }: Props) {
  const [theme, setTheme] = useState<ThemeChoice>('system');

  useEffect(() => {
    const t = getStoredTheme();
    setTheme(t);
    applyTheme(t);
    // The header renders one toggle in the bar and one in the mobile menu; keep them in step.
    const sync = (e: Event) => setTheme((e as CustomEvent<ThemeChoice>).detail);
    window.addEventListener('sdtm:theme', sync);
    return () => window.removeEventListener('sdtm:theme', sync);
  }, []);

  const switchTo = (t: ThemeChoice) => {
    setStoredTheme(t);
    applyTheme(t);
    setTheme(t);
    window.dispatchEvent(new CustomEvent('sdtm:theme', { detail: t }));
  };

  return (
    <nav aria-label={navLabel} className="seg">
      {CHOICES.map((t) => (
        <button
          key={t}
          type="button"
          onClick={() => switchTo(t)}
          aria-pressed={t === theme}
          aria-label={labels[t]}
          title={labels[t]}
          className="seg-btn"
        >
          <Icon name={ICON[t]} size={16} />
        </button>
      ))}
    </nav>
  );
}

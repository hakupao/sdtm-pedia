// Language picker: 中文 / English / 日本語 + "follow system".
// Picking a language remembers it (localStorage `lang`, read by the root page `/`);
// "follow system" forgets it and goes to the browser's language (fallback English).
import { useEffect, useRef, useState } from 'react';
import { replaceLangInPath, supportedLangs, type Lang } from '../../i18n/helpers';
import { browserLanguages, pickLang, readStoredLang, storeLang } from '../../i18n/detect';
import { Icon } from './Icon';

export const LANG_NAMES: Record<Lang, string> = { zh: '中文', en: 'English', ja: '日本語' };
const ORDER: Lang[] = ['zh', 'en', 'ja'];

interface Props {
  currentLang: Lang;
  pathname: string;
  label: string; // "Language"
  autoLabel: string; // "Follow system"
  variant?: 'menu' | 'list';
}

export function LangMenu({ currentLang, pathname, label, autoLabel, variant = 'menu' }: Props) {
  const [open, setOpen] = useState(false);
  // null until mounted: the server can't know the stored pick, so nothing is checked
  // in the static HTML (avoids a wrong tick flashing before hydration).
  const [auto, setAuto] = useState<boolean | null>(null);
  const [browserLang, setBrowserLang] = useState<Lang | null>(null);
  const root = useRef<HTMLDivElement>(null);
  const trigger = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    setAuto(readStoredLang() === null);
    setBrowserLang(pickLang(null, browserLanguages()));
  }, []);

  useEffect(() => {
    if (!open) return;
    const onDoc = (e: MouseEvent) => { if (!root.current?.contains(e.target as Node)) setOpen(false); };
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') { setOpen(false); trigger.current?.focus(); } };
    document.addEventListener('mousedown', onDoc);
    document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('mousedown', onDoc); document.removeEventListener('keydown', onKey); };
  }, [open]);

  const followSystem = () => {
    storeLang(null);
    setAuto(true);
    setOpen(false);
    const target = pickLang(null, browserLanguages());
    if (target !== currentLang) window.location.href = replaceLangInPath(pathname, target);
  };

  // "Follow system" is only ticked when no pick is stored AND this page is in the
  // browser's language (a deep link to another language isn't "following system").
  const followingSystem = auto === true && browserLang === currentLang;

  const items = (
    <ul className="lm-list" role="list">
      <li>
        <button type="button" className="lm-item" aria-pressed={followingSystem} onClick={followSystem}>
          <Icon name="monitor" size={16} />
          <span>{autoLabel}</span>
          {followingSystem && <span className="lm-check"><Icon name="check" size={16} /></span>}
        </button>
      </li>
      {ORDER.filter((l) => supportedLangs.includes(l)).map((l) => (
        <li key={l}>
          <a
            className="lm-item"
            href={replaceLangInPath(pathname, l)}
            hrefLang={l}
            lang={l}
            aria-current={l === currentLang ? 'page' : undefined}
            onClick={() => storeLang(l)}
          >
            <span className="lm-code" aria-hidden="true">{l.toUpperCase()}</span>
            <span>{LANG_NAMES[l]}</span>
            {auto === false && l === currentLang && <span className="lm-check"><Icon name="check" size={16} /></span>}
          </a>
        </li>
      ))}
    </ul>
  );

  if (variant === 'list') {
    return <nav aria-label={label} className="lm lm-inline">{items}</nav>;
  }

  return (
    <div className="lm" ref={root}>
      <button
        ref={trigger}
        type="button"
        className="lm-btn"
        aria-expanded={open}
        aria-label={`${label}: ${LANG_NAMES[currentLang]}`}
        onClick={() => setOpen((o) => !o)}
      >
        <Icon name="globe" size={17} />
        <span>{LANG_NAMES[currentLang]}</span>
        <Icon name="chevronDown" size={14} />
      </button>
      {open && <nav aria-label={label} className="lm-pop">{items}</nav>}
    </div>
  );
}

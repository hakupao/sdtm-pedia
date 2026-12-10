import { describe, it, expect, beforeEach } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import { LangMenu } from './LangMenu';

const base = { label: 'Language', autoLabel: 'System default' } as const;

describe('<LangMenu>', () => {
  beforeEach(() => localStorage.clear());

  it('list variant renders 3 language links plus follow-system', () => {
    render(<LangMenu {...base} variant="list" currentLang="zh" pathname="/zh/guide/demo" />);
    expect(screen.getAllByRole('link')).toHaveLength(3);
    expect(screen.getByText('English').closest('a')).toHaveAttribute('href', '/en/guide/demo');
    expect(screen.getByText('日本語').closest('a')).toHaveAttribute('href', '/ja/guide/demo');
    // jsdom's navigator.language is en-US: on a zh page with no stored pick, "follow system" is not ticked.
    expect(screen.getByRole('button', { name: /System default/ })).toHaveAttribute('aria-pressed', 'false');
  });

  it('ticks follow-system when nothing is stored and the page is in the browser language', () => {
    render(<LangMenu {...base} variant="list" currentLang="en" pathname="/en/" />);
    expect(screen.getByRole('button', { name: /System default/ })).toHaveAttribute('aria-pressed', 'true');
  });

  it('marks the current language with aria-current', () => {
    render(<LangMenu {...base} variant="list" currentLang="en" pathname="/en/" />);
    expect(screen.getByText('English').closest('a')).toHaveAttribute('aria-current', 'page');
  });

  it('picking a language remembers it; follow-system forgets it', () => {
    render(<LangMenu {...base} variant="list" currentLang="zh" pathname="/zh/" />);
    fireEvent.click(screen.getByText('中文'));
    expect(localStorage.getItem('lang')).toBe('zh');
    fireEvent.click(screen.getByRole('button', { name: /System default/ }));
    expect(localStorage.getItem('lang')).toBeNull();
  });

  it('menu variant opens a popup from the trigger', () => {
    render(<LangMenu {...base} currentLang="ja" pathname="/ja/" />);
    const btn = screen.getByRole('button', { name: 'Language: 日本語' });
    expect(screen.queryAllByRole('link')).toHaveLength(0);
    fireEvent.click(btn);
    expect(btn).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getAllByRole('link')).toHaveLength(3);
  });
});

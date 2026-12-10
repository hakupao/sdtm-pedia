import { iconSvg, type IconName } from '../../lib/icons';

// Same glyphs as Icon.astro; the SVG string comes from lib/icons.ts (static, trusted).
export function Icon({ name, size = 18 }: { name: IconName; size?: number }) {
  return <span className="icon-wrap" aria-hidden="true" dangerouslySetInnerHTML={{ __html: iconSvg(name, size, 'icon') }} />;
}

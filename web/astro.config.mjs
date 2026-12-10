// web/astro.config.mjs
import { defineConfig } from 'astro/config';
import react from '@astrojs/react';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';
import remarkMdLinkRewrite from './remark-md-link-rewrite.mjs';

export default defineConfig({
  site: 'https://sdtm.bojiangz.com',  // primary public entry (owner decision 2026-12-10); sdtm-pedia.pages.dev serves the same build
  integrations: [
    react(),
    sitemap(),
  ],
  vite: {
    plugins: [tailwindcss()],
  },
  i18n: {
    defaultLocale: 'zh',
    locales: ['zh', 'en', 'ja'],
    routing: { prefixDefaultLocale: true },
  },
  build: {
    format: 'directory',
  },
  markdown: {
    remarkPlugins: [remarkMdLinkRewrite],
  },
});

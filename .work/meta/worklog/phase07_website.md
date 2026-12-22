# Phase 07 Website + Release — 工作日志

> 07 公开发布版站点 (Phase 6/7/8/9 closed) + Release v1.0/v1.1 entries. PLAN 在 `.work/07_website/phase{6,7,8,9}/PLAN.md` + handoffs 在 `.work/meta/website_phase*_handoff_*.md`.

> **新 entry** append 到本文件 (按日期倒序或顺序皆可, 保持 H2 标题 `## YYYY-MM-DD <topic> <verb>` 格式).

---

## 2026-04-28 07 Website Phase 6 (Multi-dim Comparison Page) 闭环 — 5 commits + reviewer CONDITIONAL_PASS → PASS post fix bundle

- **触发**: 用户启动 web Phase 6 — 主 session 读 Phase 5→6 handoff + PLAN.md (含 plan deviation flag `/[lang]/compare` 走路径不走 `?lang=` query) + master plan §"Phase 6" lines 2313-2480; ack 3 entry decisions (a) Task 6.0 absorb C-P5-1+C-P5-2 (b) plan 偏离 path-based i18n (c) reviewer slot `oh-my-claudecode:critic` cross-family
- **完成的工作** (5 commits chain `b25b834..45856ad`):
  - **Task 6.0** `b25b834` — `oh-my-claudecode:executor` opus subagent dispatch: create `web/remark-md-link-rewrite.mjs` (mdast 'link' visitor; SLUG_MAP 7 entries: README/USER_GUIDE/GLOSSARY/PLATFORM_COMPARISON/KNOWN_LIMITATIONS/DEMO_QUESTIONS/CHANGELOG; SHAPE regex strict UPPER_SNAKE; rewrite to `/${entryLang}/guide/${slug}` or `/${lang}/changelog` per D-P5-1 dedicated route; out-of-collection drops `<a>` wrapper preserves children; lang-neutral throw fail-loud) + register `astro.config.mjs markdown.remarkPlugins` + rename `PLATFORM_COMPARISON.{zh,en,ja}.md` frontmatter `slug: compare` → `slug: platform-comparison` (C-P5-2 absorbed) + remove `.md` skip block in `web/tests/e2e/smoke.spec.ts` link-resolution test (4 lines deleted; e2e now strict). Verification: tsc 0 / vitest 29/29 / build 30 pages / dist sitemap shows `/[lang]/guide/platform-comparison/` (not `/guide/compare/`) / e2e 6/6 strict. Subagent flagged 2 judgment calls: (1) stale `astro dev` from prior session burned 1st e2e attempt — `kill 92189 92320` cleared (Playwright `reuseExistingServer: true` infra hygiene gap); (2) `./self_deploy/` directory ref (no `.md` ext) NOT dropped by plugin (algorithm guard `/\.md(?:#|$)/` skips it) — latent dead-link risk, flagged for 6.3 reviewer LATER FIXED IN 6.4 H2.
  - **Task 6.1** `c52b4a7` — same executor agent dispatch (Tier 3 trace: pre-flight read of `web/src/data/platforms.json` + `web/src/content.config.ts` + existing React test pattern + BaseLayout/TopNav prop shapes confirmed before brief): create `web/src/components/react/CompareFilter.tsx` (client:load island, useState search filter over dims by `label[lang]`, 1 a11y addition `aria-label="Filter dimensions"` over master plan template) + `CompareFilter.test.tsx` (2 vitest matching plan §6.1 Step 1 verbatim) + **OVERWRITE** `web/src/pages/[lang]/compare.astro` (was Phase 5 stub) using `Astro.params.lang` (NOT `?lang=`) per PLAN.md §"⚠️ Plan deviation flag" 4 reasons (Phase 4 ComparePreviewSection CTA path-based + Phase 5 stub already at `[lang]/compare.astro` + project-wide `prefixDefaultLocale: true` + verbatim plan would break existing CTA → redirect-or-dead-link). Verification: tsc 0 / vitest 31/31 (29 + 2) / build / dist `{zh,en,ja}/compare/index.html` shows real page (no "PHASE 6 PENDING" stub) / e2e 6/6. Subagent caught my brief flaw: `role="searchbox"` literal grep returns 0 because `<input type="search">` has implicit ARIA role per WAI-ARIA "first rule" (no redundant `role=` serialized) — substituted `type="search"` + `aria-label` grep verification (both 1).
  - **Task 6.2** `362b401` — direct main session (trivial): append 5 dims to `web/src/data/compare-dimensions.json` per master plan lines 2452-2461 verbatim (score / subscription / internet / file-limit / worst-at; mixed zh/en values matching existing 4-dim style) + modify `web/src/components/astro/ComparePreviewSection.astro` `dims.map` → `dims.slice(0, 4).map` so landing keeps 4-dim preview while `/compare` shows all 9. Verification: tsc 0 / vitest 31/31 / build 30 pages / landing `/zh/` shows 4 dim labels (5 new absent slice working) / `/zh/compare` shows all 9 / e2e 6/6.
  - **Task 6.3 (reviewer gate)** — `oh-my-claudecode:critic` opus READ-ONLY adversarial dispatch with explicit D1-D7 7-dimension stress brief (per Phase 5 G-P5-4 lesson "future reviewer briefs should explicitly enumerate the new dimensions introduced"): D1 remark plugin AST surgery + edge cases / D2 slug rename atomicity + sitemap + naming-collision / D3 plan-deviation `[lang]/compare.astro` confirmation / D4 CompareFilter island a11y/i18n/CJK IME / D5 e2e link-resolution strict mode + route coverage / D6 dim data accuracy vs source PLATFORM_COMPARISON.zh.md spot-check / D7 slice(0, 4) brittleness. Verdict **CONDITIONAL_PASS H=2 M=5 L=4** — 457 行 report at `evidence/checkpoints/phase_6_reviewer_report.md`. Both H findings = exact G-P5-2 "build-green-but-data-broken" pattern Phase 5 warned about. **H1**: dual-route changelog SEO dupe — `[lang]/guide/[...slug].astro` catchall enumerates ALL guide entries by slug INCLUDING `slug: changelog`, emits `/[lang]/guide/changelog/` identical to dedicated `/[lang]/changelog/` route per D-P5-1; both URLs in `dist/sitemap-0.xml` (3 langs × 2 = 6 dupe URLs); neither emits `<link rel="canonical">`. **H2**: `./self_deploy/` directory ref dead link in 3-lang README HTML (Task 6.0 judgment call #2 confirmed) — Phase 6.0 plugin algorithm guard `if (!url || !/\.md(?:#|$)/.test(url)) return;` skips non-`.md` URLs; `[self_deploy/](./self_deploy/)` line 18 in README.{zh,en,ja}.md becomes literal `<a href="./self_deploy/">` resolving to `/[lang]/guide/self_deploy/` → 404; e2e silent-pass because route list excludes `/[lang]/guide/readme/`. M-level: M1 hardcoded English chrome on `/compare` (h1+subhead+filter input+aria-label all English for 3 langs widens C-P5-L1 carryover scope) / M2 `/guide/platform-comparison` vs `/compare` UX redundancy / M3 `slice(0, 4)` magic number brittle to JSON reorder / M4 aria-label English in zh/ja viewers (covered by M1 fix transitively) / M5 winner color-only signaling fails WCAG SC 1.4.1 strict reading. L-level: L1 empty filter result no message / L2 `playwright.config.ts reuseExistingServer: true` stale-dev burn / L3 DocsSidebar omits changelog entry (resolved transitively by H1 fix) / L4 4 inherited "no `<html>` element" warnings on redirect routes pre-Phase-6.
  - **Task 6.4 fix bundle** `0b0e822` — direct main session post-reviewer (trigger: brief contract "main session applies HIGH+blocking fixes before Phase 7 entry"). H1: `[lang]/guide/[...slug].astro` `getStaticPaths` adds `if (doc.data.slug === 'changelog') continue;` (3-line) — sitemap drops 6 dupe URLs, page count 30 → 27. H2a: plugin widening — replace `.md`-only early return with protocol/anchor/absolute skip (`/^(?:[a-z][a-z0-9+.-]*:|#|\/)/i`) so EVERY remaining (relative) ref enters SHAPE/SLUG_MAP test; misses drop `<a>` wrapper — covers `./self_deploy/` + `./self_deploy/X.md` + `../../X.md` + future relative-but-out-of-collection refs. H2b: `smoke.spec.ts` link-resolution routes 5 → 8 (add `/zh/guide/readme` + `/en/guide/readme` + `/ja/guide/readme`) — regression guard so future dead link trips strict mode. M3: `dims.slice(0, 4)` → `LANDING_PREVIEW_KEYS = ['best-at','capacity','sharing','anti-halluc']` named const + key-membership filter + landing e2e `tbody tr count = 4` assertion in WHICH ONE? section (3-lang) — JSON reorders / front-inserts trip loud. **Cache invalidation incident**: first 6.4 build silently produced unchanged HTML despite plugin source correct on disk (mtime check confirmed); root cause Astro content-cache `web/.astro/` + `node_modules/.astro/data-store.json` holds previously-processed markdown ASTs and plugin source changes don't auto-invalidate. Required `rm -rf web/.astro web/node_modules/.astro web/dist && npm run build`. Documented as NEW carryover C-P6-8 (`npm run build:fresh` script + `web/README.md` doc — does not yet exist). Verification post cache-clear: tsc 0 / vitest 31/31 / build 27 pages / dist no `/guide/changelog/` in any lang / dist `{zh,en,ja}/guide/readme/index.html` no `./self_deploy/` `<a href>` (plain text "self_deploy" still 3 occurrences children preserved) / landing `/zh/` 4 dim labels / `/zh/compare` 9 dim labels / e2e 6/6 strict over 8 routes + landing tbody count assertion across 3 langs.
  - **Phase 6 close** `45856ad` — `.work/meta/website_phase6_to_phase7_handoff_2026-04-28.md` (Rule C retro: R-P6-1..7 retain + G-P6-1..5 gap + D-P6-1..7 decision + C-P6-1..8 Phase 7 carryover consolidated + working state + Phase 7 start protocol with reviewer slot recommendations) + `.work/07_website/phase6/_progress.json` final state (5 tasks closed with verdicts/judgment calls/commits/metrics; exit criteria 7/7 status — CF preview deploy DEFERRED to Phase 7 entry per pre-existing C-P5-M3).
- **关键决策** (D-P6-*):
  - **D-P6-1 plan deviation `[lang]/compare.astro`** confirmed correct (D3 reviewer pass) — PLAN.md is the right place for override notice (not separate file)
  - **D-P6-2 catchall skips `slug:'changelog'`** — chose Option 1 from reviewer (skip emission) over Option 2 (`<link rel="canonical">` on catchall variant) — cleaner: dist tree has no dead `/guide/changelog/` directory, sitemap drops 6 URLs, no ongoing canonical-link maintenance
  - **D-P6-3 plugin widening: skip-protocol-anchor-absolute then drop-everything-else** — chose wider design over reviewer's narrow `^(?:\.\/)?self_deploy\/` carve-out — future-proof for any relative-but-out-of-collection ref; "fail by removing surface, not by leaving dead surface" principle
  - **D-P6-4 critic-class reviewer for infrastructure phase** — pattern locked: critic-class for infrastructure phases; code-reviewer for UX-only phases
  - **D-P6-5 6.4 included defensive M3** — cost 8 LOC + 1 e2e assertion; benefit locks landing-preview shape against silent regression; defensive Medium fix in HIGH-fix bundle is cheap when test infra is already being touched
  - **D-P6-6 subagent_prompts/ trace dir committed at Phase close** (D-P6-6) over per-task — cleaner chronological commit; pattern accepted for Phase 7+
  - **D-P6-7 cache invalidation NOT a Rule B failures/ archive** — first 6.4 attempt was algorithm-correct but cache-stale, not "wrong approach abandoned"; documented as C-P6-8 carryover instead
- **Carry-over for Phase 7** (C-P6-1..8 consolidated):
  - C-P6-1 hardcoded English UI chrome on `/compare` (M1+M4) — widen C-P5-L1 scope; 4 keys to ui.{zh,en,ja}.json
  - C-P6-2 color-only winner signaling WCAG SC 1.4.1 (M5) — sr-only or visible marker
  - C-P6-3 missing `<link rel="canonical">` site-wide — defensive SEO baseline before public release add to BaseLayout
  - C-P6-4 `playwright.config.ts reuseExistingServer: true` (L2) — pick one of 3 workarounds
  - C-P6-5 `/guide/platform-comparison` vs `/compare` route redundancy (M2) — design decision cross-link or merge
  - C-P6-6 no vitest for plugin lang-neutral throw guard — fixture test before contract breaks at runtime
  - C-P6-7 no schema validation on `compare-dimensions.json` — zod or content-collection-style schema
  - C-P6-8 (NEW from 6.4) Astro content-cache invalidation — `npm run build:fresh` script + `web/README.md` (doesn't exist; create CONTRIBUTING.md too per G-P6-3)
- **Pre-existing carryover not touched**: C-P5-M2 (VT — defer correct), C-P5-M3 (CF Pages preview-deploy verification — Phase 7 first task per recommendation), C-P5-L2 (empty TOC — defer cosmetic)
- **Metrics post Phase 6**: tsc 0 / vitest 31/31 (+2 CompareFilter Phase 6.1) / e2e 6/6 strict over 8 routes (+3 readme/{zh,en,ja} Phase 6.4) / build 27 pages green (was 30 in 6.2; -3 changelog catchall variants in 6.4 H1 fix) / 5 commits / production live `https://sdtm-pedia.pages.dev/`
- **Family pool state at Phase 6 close**: `pr-review-toolkit ×4` (Phases 1, 2, 3.6, 4) + `feature-dev ×1` (Phase 5) + `oh-my-claudecode:critic ×1` (Phase 6 6.3 reviewer = 1st-burn omc-family on website lane). Phase 7 candidates: `superpowers:code-reviewer` (inaugural 3rd family) recommended; backup `pr-review-toolkit:silent-failure-hunter` / `type-design-analyzer` (4th burn pr-family) / `oh-my-claudecode:code-reviewer` / `verifier` (2nd burn omc-family)
- **下一步**: 收尾 commit (this index update) + push to remote (5 commits cumulative not pushed: `b25b834 c52b4a7 362b401 0b0e822 45856ad` + 收尾) → user 单独开 Phase 7 新 session


## 2026-11-25 — 页脚加 sdtm-rag / GitHub 入口
- Footer.astro 加 `footer.related` (zh/en/ja) → sdtm-rag 链接 + GITHUB 链接; build 46 页不变, vitest 57/57
- 复跑: `cd web && npm ci && npm run build && npx vitest run`

## 2026-11-30 — 加「在线试用」入口 (sdtm.bojiang.org, sdtm-rag 公开演示站)
- README / README_CN: 开头加一段说明; 生态表 Q&A service 行把 "筹备中" 换成链接
- 网站: 首页 hero 加第三个按钮 + 手机菜单 (<768px) 加一项 + 页脚 sdtm-rag 旁加链接; 文案 `nav.tryOnline` (zh/en/ja), 均新窗口
- 桌面导航**不加**: 实测加进去会挤压左侧 logo (header 内宽被 max-w-screen-xl 封顶, 换断点无效; ja 默认字号、en 大/特大字号都会新增截断), 768–923px (en 中档) 导航本已横向溢出 (既有问题, 未处理)
- 实测 (临时脚本, 未入库; Playwright 页内 iframe): 三语 × 4 字号档 × 320/390/767/768/1024/1280/1366/1440 共 96 组, 有/无新链接对比 scrollWidth、logo 是否截断、header 高度, 0 处变差
- build 46 页不变; vitest 57/57; e2e 两次全量: 9/10 与 8/10 — smoke.spec.ts:49 (期望 "既知の制約", 实为 "既知の制限事項") 在干净 HEAD 上同样失败, 既有; search.spec.ts:8 时过时不过 (单跑通过), 不稳定
- e2e 跑法: 本机 `npx playwright install` 两次卡在解压, 改用临时配置 `use.channel: 'chrome'` (系统 Chrome) 跑 `npx playwright test -c <临时配置>`
- 未 push (等主人确认)

## 2026-12-10 — 落地页改版 (作品展示, 方案 A) 完成, 未推送
- 依据: sdtm-rag `.work/11_showcase_redesign/` (proposal / inventory / mockups); 主人定: 方案 A、主推 sdtm.bojiangz.com、四平台降子页保留下载、作者 Bojiang Zhang (bojiang.org / GitHub hakupao)
- 分支 `hakupao/sdtm-pedia-web-task`, 本地提交 `94ad366` `c34a856` `ef17cae` `85b4c41` `2aa3630` + 本条文档提交; **未 push / 未合并 / 未部署, 等主人看效果**
- 内容: 新落地页 (`web/src/components/astro/Landing.astro`, 三语文案 `web/src/i18n/landing.ts`, 数字 `web/src/data/showcase.ts`, 63 域 `domains.json`, 作者 `author.ts`); 四平台 → `/[lang]/platforms/`; 全站换 A 配色 (含深色); 删 6 个 fontsource 包 (dist 70M → 2.7M); OG 图 / favicon 重做; `site:` = https://sdtm.bojiangz.com (canonical / sitemap / robots / og 随之)
- 审阅 (规则 D): code-reviewer COMMENT (2H/6M/11L, 已修 2H 5M + LOW) → verifier APPROVE (2 处小问题已修)
- 实测: build 49 页 (原 46 + platforms×3); vitest 60/60; e2e 14/14 (系统 Chrome 临时配置 `use.channel: 'chrome'`); 导航 1000–1920 × 三语 × 4 字号档 108 组无横向溢出; `tools/check_links.py` live docs 42 (= 基线)
- 复跑: `cd web && npm ci && npm run build && npx vitest run`; 截图 `PW_CHANNEL=chrome node qa/redesign-2026-12/shots.mjs qa/redesign-2026-12 /zh/,/en/,/ja/` (需先 `npx astro preview --port 4321`)
- 汇报与待拍板: `web/qa/redesign-2026-12/REPORT.md`; 交接 `.work/meta/website_redesign_handoff_2026-12-10.md`

## 2026-12-10 README 作品展示改版 完成 (本地分支 readme-redesign, 未 push)

- 与 sdtm-rag 统一视觉: 横幅 SVG (亮/暗 × 中/英) + flat-square 徽章 + 统一章节顺序; 亮暗站点截图; 社交预览图.
- 内部细节原文迁到 `docs/REFERENCE{,_CN}.md`; 外部图片服务全删, 只留 shields.io.
- 记录、数字核对命令、topics 清单、前后对照截图: `.work/11_readme_redesign/`.

## 2026-12-10 — 落地页改版第二轮 + README 改版合入 main, Cloudflare Pages 上线 (补记)

- 补记原因: 上两条写「未推送」, 实际第二轮与 README 改版随后都已合入 `origin/main` 并部署; 本条补齐, 上两条原样保留.
- 第二轮提交 (main 上, 按时间): `b35075a` 改版记录 → `38d60a4` 页眉页脚 / 图标 / 文档页 A 风格 / 跟随系统 → `b19d0f4` README 新口径 →
  `c8d3b35` 页眉不溢出 + e2e 宽度扫描 → `3bc6c82` 正式文风 (三语 + README) → `a8ff25d` 核验小修 → `9d67cf0` 问答站界面三语 →
  `70ab3ee` 问答站地址改 sdtm.bojiang.org → `66d26e3` 恢复四平台量化对比 → `8cbdc3d` `422dac8` 审阅修正.
  README 改版 (11 旁枝): `d55a383` `c6e7fc4` `ba14095` `aad9a73`.
- 核对 (可复跑):
  - `git branch -r --contains 2aa3630` / `b19d0f4` / `422dac8` / `aad9a73` → 均为 `origin/main`
  - `curl -s https://sdtm.bojiangz.com/zh/ | grep -o 'sdtm.bojiang.org' | head -1` → 命中 (第二轮的问答站地址已在线上)
  - `curl -s https://sdtm.bojiangz.com/en/ | grep -c 'every answer traceable'` → 2 (线上仍为改版时的口径; 下条修改尚未部署)

## 2026-12-10 — 对外内容审查 (12) 本仓条目落地, 本地分支未推送

- 依据: 对外内容审查清单 (2026-12-10, verifier 抽检 12/12 属实); 分支 `hakupao/content-polish-pedia`, 本地提交, **未 push**.
- 已改: X-1/P-9 首屏与 meta 口径 (回答列出所检索的知识库来源, 可打开对应文件); X-2 METHODOLOGY Tier B「已停」→「延后, 2026-11 完成」+ 后续段,
  99.02% 标注「2026-05 审计」; X-3 变量数口径; X-4「凭空生成（HALLUCINATED）的原子」; P-1 示例注释; P-2 问答站测试数 (3,723 通过 / 63 跳过 / 前端 161);
  P-3 guide / changelog 页存档横幅、导航改「部署包文档（存档）」、首屏文档按钮改链 GitHub README; P-4 REFERENCE 方式 A 标存档 + 路线图补 Tier B;
  P-6 README 知识库站说法; P-7 q38 / q126 链接; P-10 页脚英文免责句; R-2 来源按钮「知识库文件」; CLAUDE.md「KB 更新」加建 GitHub Release 一步.
- 页眉: 日文导航名变长, 桌面导航间距收紧 (`TopNav.astro` ≥1120px), e2e 宽度扫描通过.
- 实测: `cd web && npm ci && npm run build` → 49 页; `npx vitest run` → 64/64; e2e 28/28 (系统 Chrome 临时配置 `use.channel: 'chrome'`, 配置文件未入库);
  `python3 tools/check_links.py` → live docs 42 (= 基线).
- 未改: deploy 页横幅、Known Limitations 移出导航、平台页 / 对比页 / releases/ (多平台线另有任务); P-11 仓库简介 (GitHub 设置, 主人手动).

## 2026-12-10 — 12 追加: 回答来源口径统一、kb-site 截图重拍、P-2 测试数复核

- 口径: landing qaP / how.p / 回答卡片、README{,_CN}、REFERENCE{,_CN} 统一为「列出所检索的知识库来源，可打开对应知识库文件核对」(不再说对照原文).
- 截图: `docs/assets/screenshots/kb-site-{en,zh}-{light,dark}.png` 用本分支构建重拍 (1280×800, 系统 Chrome).
- P-2 复核 (sdtm-rag `e63f09b`, 只读):
  - 主仓 `.venv/bin/python -m pytest -m "not slow" -q -o addopts="" -rs -p no:cacheprovider` → 3783 passed, 3 skipped (Playwright), 3 deselected
  - 新克隆 (无 data/study, 浅子模块) 同命令 → **3723 passed, 63 skipped** = 本机研究数据 54 + 无索引 5 + 无 kb tag 1 + 无 Playwright 3
  - 差异原因: 3 个 Playwright 闸是模块级 skip, 不计入 `--collect-only` 的 3783/3786; 3723 + 60 = 3783. README 数字成立, 但「缺本地数据或 KB tag」漏了索引与 Playwright, 本站措辞已补全.

## 2026-12-22 — 12 对外内容审查已合入 main 并上线 (补记), PROGRESS 看板对账

- 补记原因: 上两条 (2026-12-10) 写「本地分支未推送」, 实际四个提交随后都进了 `origin/main` 并已部署; 本条补齐, 上两条原样保留.
- 核对 (可复跑):
  - `for c in 038d3519 a986b443 e4f84337 d309d1a4; do git merge-base --is-ancestor $c origin/main && echo $c; done` → 四个都输出 (同样都是 `436ba509` 的祖先, 即早于 13 的 v1.5 上线提交)
  - `curl -sL https://sdtm.bojiangz.com/ | grep -c 'each linked to the corresponding file'` → 1 (X-1 / P-9 meta 口径)
  - `curl -sL https://sdtm.bojiangz.com/en/ | grep -c 'Each answer lists the knowledge-base sources it retrieved'` → 1 (回答来源口径)
  - `curl -sL https://sdtm.bojiangz.com/en/ | grep -c '63 skipped without local data, index, KB tags or Playwright'` → 1 (P-2 跳过原因)
  - `curl -sL https://sdtm.bojiangz.com/en/ | grep -c 'sponsored by or endorsed by CDISC'` → 1 (P-10 页脚免责句)
  - P-3 的 guide 页存档横幅与导航名「部署包文档（存档）」已被后续提交取代 (`83e4d221`, 14 的 v1.6 文案), 线上为现行文案:
    `curl -sL https://sdtm.bojiangz.com/en/guide/user-guide/ | grep -c 'shipped with the v1.6 platform deployment bundles'` → 1
- 审查清单「需要主人决定」的 6 条均已于 2026-12-10 处理, 记录在协调方的待办项. 清单不入库 (本仓公开), 存于协调方的待办项附件. 12 没有 `_progress.json`, 不新建.
- `docs/PROGRESS.md` 同时改准的其他几格 (只改已做完的待办, 其余不动):
  - 07 行: 「12 的修改待合入后走『网站更新』」→ 已合入并上线
  - 10 行: 「下游 sdtm-rag 说 KB 更新」→ 已钉; 核对 `gh api repos/hakupao/sdtm-rag/contents/vendor/sdtm-pedia --jq .sha` → `b2bd8376…` = `git rev-parse 'kb-2026.11.28^{commit}'`
  - 11 行: 「GitHub 设置主人手动」→ 已设; 核对
    `gh api graphql -f query='{repository(owner:"hakupao",name:"sdtm-pedia"){usesCustomOpenGraphImage repositoryTopics(first:20){nodes{topic{name}}}}}'`
    → `usesCustomOpenGraphImage: true`, 15 个 topics 与 `.work/11_readme_redesign/README.md` 的建议清单一致
  - 13 行: 「后续: 按当前 KB 重生四平台包」→ 已由 14 旁枝完成 (v1.6, 2026-12-18)
- 未改 (未核实或仍属待办): 10 行 M-11 追认; 13 行 OWNER_CHECKLIST C5 / D5 / E2-E4 / F3、Claude Skills ≤200 文件、GPT→plugin; 14 行两条可选项.
- `python3 tools/check_links.py 2>&1 | grep 'live docs'` → live docs 42 (= 基线).

## 2026-12-22 — 看板对账续: 主人答复落实, 索引类文件改准

- 主人 2026-12-22 在协调方待办项上的答复 (经协调方任务消息转达) 分别记在: M-11 追认 → `phase10_tier_b_repair.md`; 两项后续搁置 → `phase13_platforms_refresh.md`;
  `CLAUDE.md`「Auto Mode 上下文」一节 (问题 → 回答, 逐字:「知识库仓库 CLAUDE.md 里那 7 行未提交的改动怎么处理？」→「是我写的，把过时的几行改准后提交」) → 提交 `c3c25055`。
- `CLAUDE.md` 那一节改了三条, 第一条 (公开仓、收尾时 push main) 未动: 第二条只留 `web/` 为仓内子目录并注明 RAG 问答服务在独立仓; 第三条去掉两个 `sdtm-rag/…` 路径, 留「各 `.env*`」;
  第四条改为「生产接入上下文在 sdtm-rag 仓, 本仓不含」并保留「相关操作需谨慎」(没有删: 这是给权限判定器的提醒, 删掉等于少一条约束)。
  依据: `ls -d sdtm-rag` → 不存在; `git ls-files | grep -i prod_wirein` → 无;
  `gh api 'repos/hakupao/sdtm-rag/git/trees/HEAD?recursive=1' --jq '[.tree[].path | select(test("prod_wirein"))] | length'` → 61。
- `docs/PROGRESS.md`: Phase 6.5 行状态改为已完成 (协调方裁定, bot 受托代裁); 10 行 M-11 已追认; 13 行两项后续标搁置, 检查单余项照实写。
- 索引类文件改准 (协调方裁定, bot 受托代裁; 每处先核实):
  - `.work/AGENT_GUIDE.md`: 项目一句话与 6.5 行改为 v1.5 / v1.6 均已上线; 站点行改为 prod sdtm.bojiangz.com、内容读 `releases/v1.6/` (`grep RELEASE_DIR web/src/content.config.ts` → `../releases/v1.6`); 发布包行改为 v1.0-v1.5 冻结 / v1.6 现行。
  - `.work/meta/worklog/INDEX.md`: sdtm-rag 由「私有仓」改「公开仓」(`gh repo view hakupao/sdtm-rag --json visibility` → PUBLIC); Phase 7 行「实施待启」改为已拆仓; phase13 写入策略、三个文件的最新日期与行数。
  - `.work/11_readme_redesign/README.md` 状态行与 `_progress.json`: GitHub 设置已设 (核对命令见上一条)。
  - `.work/13_platforms_refresh/OWNER_CHECKLIST.md`: 见 `phase13_platforms_refresh.md` 同日条目。
- 看到但没改: `.work/AGENT_GUIDE.md`「不要做的」里的 `releases/v1.{0-4}/` (v1.5 是否也算只读, 未定); `CLAUDE.md`「冻结线」一节的「新增 Claude Skills」;
  `web/.env.example` 已入库, 与「各 `.env*` 不得提交」字面不合 (原有, 是示例文件)。
- `python3 tools/check_links.py 2>&1 | grep 'live docs'` → live docs 42 (= 基线)。

# 知识库站改版 · 第 2 轮汇报 (2026-12-10)

> 状态: 本地提交，未 push / 合并 / 部署。`knowledge_base/` 未改动。

## 1. 按主人意见改了什么

| # | 意见 | 做法 | 位置 |
|---|---|---|---|
| 1 | 页头、页脚粗糙 | 页头：logo · 5 个栏目链接（演示 / 知识库 / 方法 / 评测 / 文档）· 搜索 · 语言菜单 · 三档主题切换 · 「前往问答站」按钮；文档页当前栏目有下划线。窄于 1120px 改为「搜索 + 菜单」，菜单内为大号链接、语言 2×2 选择、主题切换、整宽按钮。页脚：品牌 + 一句定位 + 问答站按钮；「站点 / 开源 / 作者」三组链接；底部免责、许可、KB 版本 | `components/astro/TopNav.astro`, `Footer.astro` |
| 2 | 去掉字体大小调节 | 组件、lib、单测、e2e 全删；`global.css` 里的分档变量、全站 +3px、强制 600 字重一并删除 | — |
| 3 | 主题跟随系统 | 默认跟随 `prefers-color-scheme`；手动浅色 / 深色可选并记住，选「跟随系统」即恢复 | `lib/theme.ts`, `ThemeToggle.tsx` |
| 4 | 中日英 + 跟随系统；根路径按此跳转 | `/`：记住的手动选择 > 浏览器语言（按 `navigator.languages` 顺序取第一个 zh/ja/en）> 英文；不支持 JS 时 1.2 秒后显示三语链接。语言菜单含「跟随系统」。深链接（如 `/en/...`）不跳转。`_redirects` 去掉了 `/ → /zh/` | `i18n/detect.ts`, `pages/index.astro`, `LangMenu.tsx` |
| 5 | 其余页面和图标仍是旧风格 | 一套 SVG 图标（24 栅格、1.75 线宽）同时供 Astro 和 React 用，所有 → ↗ ☰ × ↓ 字符图标都换掉。文档页：面包屑、圆角侧栏（选中高亮）、目录左侧指示线、上一篇 / 下一篇卡片、表格 / 代码 / 引用改为 A 风格；手机端侧栏为抽屉。平台页、比较页、搜索弹窗同样改为 A 风格；删除 `SectionLabel`（NO. 01 / 等宽大写标签） | `lib/icons.ts`, `Icon.astro`, `Icon.tsx`, `DocsLayout.astro`, `DocsSidebar.astro`, `DocsTOC.astro`, `PrevNextNav.astro`, `styles/prose.css`, `platforms.astro`, `compare.astro`, `SearchOverlay.tsx` |
| 6 | 按宣传口径重写文案 | 首屏标题、导语、定位、「背景」新段落（痛点 + sdtm-pedia / sdtm-rag 两张卡）、方法、评测、页脚三语全部重写；按主人追加的文风要求用正式书面语，日语为です・ます体，日语统一用「ナレッジベース」 | `i18n/landing.ts`, `i18n/ui.*.json` |
| 7 | README | 中英两版的标题、关于、生态表、快速开始、作者段落按同一口径重写；站点改为 sdtm.bojiangz.com 主入口；没有日文 README | `README.md`, `README_CN.md` |

## 2. 验证（命令可复跑）

- `cd web && npm run build`：49 个页面（与上一轮相同）。
- `npx vitest run`：13 个文件，60 条全部通过。
- `npx tsc --noEmit -p .`：无错误。
- e2e：22 条全部通过。本机用系统 Chrome，命令是 `npx playwright test -c <继承 playwright.config.ts 并加 use.channel='chrome' 的临时配置>`。新增的 e2e 覆盖：
  - 浏览器语言 zh-CN / ja-JP / en-US / de-DE / fr-FR 打开 `/` 后分别跳到 zh / ja / en / en / en；
  - 手动选的语言会被记住，选「跟随系统」后恢复按浏览器语言；
  - 深链接不跳转；
  - 系统为深色时页面默认深色，手动选浅色后刷新仍为浅色；
  - 页面上没有字号控件；
  - 页头在 1120–1440 宽、三种语言、首页和文档页下都不超出容器。
- `python3 tools/check_links.py`：live docs 42，与基线相同。

## 3. 截图

目录 `web/qa/redesign-2026-12/round2/`，复拍脚本为同目录的 `shots.mjs`（用法写在脚本开头）。

- 文件名格式 `{zh,en,ja}_{home,guide,platforms,compare}_{desktop,mobile}_{light,dark}.jpg`。
- 另有：首页整页 `*_home_*_full.jpg`（桌面整页缩到 960 宽以控制体积）、手机菜单展开 `*_menu_mobile_*.jpg`、桌面语言菜单展开 `*_langmenu_desktop_*.jpg`。
- 72 张，全部无横向溢出。

## 4. 独立审阅（规则 D）

`oh-my-claudecode:code-reviewer`（opus），结论 **COMMENT**：0 HIGH / 3 MEDIUM / 9 LOW。

已修：

- M1：「其他语言」标签误用 `.more` 类，样式错位。已改类名。
- M2：「逐条 / 全部核验」说过头；README 说「对照 PDF」也不准确，因为 xlsx 来源不是 PDF。已统一改为「经原文核验（PDF 原子级逐字对账覆盖率 99.02%，详见方法论）」。
- M3：文档侧栏抽屉的问题。拉宽窗口后不会自动解锁；焦点不进入抽屉也不归还；没有 dialog 语义。已加断点监听、焦点进出、Tab 循环和 `role=dialog`。
- L1：根页面跳转要串行加载 3 个 JS 文件，而且丢掉了查询参数。已改为内联脚本，保留 `?query` 和 `#hash`。
- L2：从外部深链接进入非浏览器语言的页面时，「跟随系统」仍显示勾选。现在只有页面语言与浏览器语言一致时才勾。另外 SSR 时不预设勾选，避免闪烁。
- L3：语言菜单按 Esc 后焦点不回到按钮，且 `aria-haspopup` 语义不对。已修。
- L4：`x-default` 原来出现在所有页面。现在只在各语言首页输出，并注明 zh 页为简体。
- L5：非 Apple 平台的快捷键提示显示为 Ctrl K。
- L6：面包屑的 `aria-label` 改为三语。
- L7：中文半角标点已统一为全角（随文案重写一并处理）。
- L8：删除未使用的 key `lang.current`。
- L9：根页面补上 og 标签和完整标题。
- 待确认项（「其他语言同理」暗示效果相同）：已改为「亦可使用其他语言提问」，只说可以，不承诺效果。

**第二轮 `oh-my-claudecode:verifier`**（opus）：复核上述修复和正式文风，结论 **PASS WITH NITS**（建议 APPROVE）。§4 的修复全部核实；单测、tsc、构建通过；没有功能回归。

按它的意见又修了：
- 问答卡片里「可逐条对照原文 / every statement」改为「可据此对照原文核实 / the answer can be checked」。
- `platforms.title` 的半角括号改为全角。
- 页头按钮：中文改为名词「问答站」，与英文 "Q&A site"、日文「Q&A サイト」一致。
- 日文比较页统一用「観点」。
- 日文 trust 改为「CDISC とは提携関係にありません」。
- 三语占位符统一用「…」。
- README 末尾的感叹句改为陈述句。

保留未改：
- 中文 / 日文导语里的「官方文档 / 公式ドキュメント」和中文的「帮助使用者高效理解与应用标准」是主人参考稿原句，说的是 CDISC 自己的文档，不是自称官方，因此保留。
- 中文导语按参考稿保留为一个长句。

## 5. 代定的细节（主人可改）

| 点 | 选择 |
|---|---|
| 浏览器语言匹配 | 按 `navigator.languages` 顺序取第一个 zh / ja / en（例如 `['fr','ja']` 取 ja）。问答站只看首选语言，两者有意不同 |
| zh-TW / zh-HK | 进入简体中文页（只有一种中文） |
| 语言记忆 | 在语言菜单或根页面点选即记住（localStorage `lang`）；直接打开某语言链接不算选择 |
| 主题控件 | 「系统 / 浅色 / 深色」三档图标分段按钮，默认「系统」 |
| 页头断点 | ≥1120px 横排；1160 宽的首页页头只显示搜索图标；文档页（1280 宽）≥1360px 时显示「搜索 ⌘K」 |
| 栏目 | 去掉页头的「作者」，作者放在页脚和首页底部；「部署包」放在页脚 |
| 中文标题 / 英文标题 | 采用主人给的参考口径原句 |
| 截图格式 | JPG（上一轮是 PNG，约 3.8 MB）；本轮 72 张共约 9 MB |
| 示例卡片 | 回答按新文风改写（内容不变），仍标注「依据实际回答整理；来源卡片为示意」 |

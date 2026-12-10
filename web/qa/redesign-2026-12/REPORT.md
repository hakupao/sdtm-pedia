# 知识库站落地页改版 · 汇报 (2026-12-10)

## 1. 结果

- 分支 `hakupao/sdtm-pedia-web-task`。本地提交 4 个: `94ad366` 改版、`c34a856` 按审阅修、`ef17cae` 导航断点 + OG 图 + favicon、最后一个是对比度修正和本汇报。**没有 push、合并或部署。**
- 视觉方向按 2026-12-10 中途改定的**方案 A** (白底、无衬线、靛蓝点缀) 做, 没有用 C。
- 只改了 `web/`, `knowledge_base/` 没动。
- 构建: `cd web && npm run build` 通过, 页面从 46 个变成 49 个, 原有页面一个不少, 新增 `/{zh,en,ja}/platforms/`。`dist` 从 70M 降到 2.7M (去掉了 1,899 个自托管字体文件)。
- 测试: `npx vitest run` 60/60 通过; e2e 14/14 通过。

## 2. 改了什么

| 项 | 位置 |
|---|---|
| 新落地页 (首屏价值主张 + 问答示例卡片、数字条、三步说明、63 域可筛选卡片、架构图、评测、作者卡) | `web/src/components/astro/Landing.astro`, 三语文案在 `web/src/i18n/landing.ts` |
| 数字及查法 (集中在一处) | `web/src/data/showcase.ts` |
| 63 域数据 (从 `knowledge_base/domains/*/spec.md` 抽出) + 测试 | `web/src/data/domains.json`, `domains.test.ts` |
| 四平台部署内容降为子页, 冻结说明 + 4 个下载包保留 | `web/src/pages/[lang]/platforms.astro` |
| 导航 (锚点 + 文档 + 「试一试」), 页脚 (免责、许可、KB 版本、部署包入口) | `TopNav.astro`, `Footer.astro` |
| 全站配色改为 A (含深色模式); 删掉 6 个 fontsource 包, 改用系统字体; 日语用单独的日文字体栈 | `web/src/styles/global.css`, `package.json` |
| 去掉「V1.0 RELEASE」「内部发布版」「across four AI platforms」等旧文字; OG 图和 favicon 重做 | 组件、`ui.*.json`、`BaseLayout.astro`、`public/` |

## 3. 作者信息 (已按主人回复填写, 没有占位)

全部放在一处: `web/src/data/author.ts`, 落地页作者卡和页脚都从这里读。

- 名字: Bojiang Zhang
- 身份: Clinical Data Engineer, Oncology
- 个人主页: https://bojiang.org
- GitHub: https://github.com/hakupao

## 4. 截图 (1440 宽桌面 / 390 宽手机)

目录: `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/flatworm/web/qa/redesign-2026-12/`

| 页面 | 截图文件 |
|---|---|
| 中文 | `zh_desktop.png`, `zh_desktop_full.png`, `zh_mobile.png`, `zh_mobile_full.png` |
| 深色 | `zh_desktop_dark_full.png`, `zh_mobile_dark_full.png` |
| 英文 / 日文 | `en_desktop.png`, `en_mobile.png`, `ja_desktop.png`, `ja_mobile.png` |
| 子页 | `zh_platforms_desktop.png`, `zh_platforms_mobile.png`, `zh_guide_user-guide_desktop.png` |

- 复拍命令: 先在 `web/` 下跑 `npm run build && npx astro preview --port 4321`, 再跑 `PW_CHANNEL=chrome node qa/redesign-2026-12/shots.mjs qa/redesign-2026-12 /zh/,/en/,/ja/`。
- 所有截图里页面宽度都不超过视口宽度, 没有横向滚动。
- 另外检查了 1000–1920 宽 × 中英日 × 4 档字号, 共 108 种组合, 都没有横向溢出。

## 5. 独立审阅 (规则 D)

**第一轮 `oh-my-claudecode:code-reviewer`**: 结论 COMMENT, 有 2 HIGH / 6 MEDIUM / 11 LOW。

已修:

- **H1 示例卡片说成了「真实回答节选」**: 改为「据问答站真实回答整理; 来源卡片为本站示意」。我对照了真实截图 `sdtm-rag/.work/11_showcase_redesign/evidence/current/04_answer_desktop.png`, 卡片里三句话在原回答中都有依据。第 2 条来源改为 AE spec 的 AESER 条目。
- **H2 字重被压成 400**: 已修, e2e 加了对按钮字重的断言。
- **M1–M3 说法过头**: 99.02% 补「调整分母」; 改为「判定为凭空生成 0 条, 437 条未裁定」; 首屏不再说「标明哪一节」。
- **M4 浅色小字对比度不足**: `--ink-faint` 加深, 浅色模式在两种底色上分别为 5.43 和 5.07, 深色模式在两种底色上都 ≥ 5.8。
- **M5 手机菜单**: 点链接后收起、按 Esc 收起, aria 属性随状态切换, 导航标签做了三语。
- **LOW 项**: 日文 / 英文措辞, 中文分号, 删掉无用的 key `nav.tryOnline`, 标题层级, 「每次重跑」改为「改动后复跑」, 许可写明只覆盖整理部分, 日文页注明问答站只有中英界面。

有意保留, 没有改:

- **M6**: 落地页按样稿 A 的字号来, 只跟随字号档位缩放, 不加全站的 +3px。代码里写了注释。
- **截图提交进仓库** (约 3.8 MB): 放在 `web/qa/` 下, 和以往的 QA 产物放在一起。
- **日文首屏按钮折成两行**: 可以接受。

**第二轮 `oh-my-claudecode:verifier`**: 复核上面这些修复和后来加的断点 / OG 改动, 结论 APPROVE。它提出的两处小问题已修:

- 浅色 + 灰底的对比度 4.45, 改到 5.07。
- 1360 宽以下搜索入口只在汉堡菜单里, 已补 e2e 覆盖。

## 6. 按 proposal 推荐替主人定的点

| 点 | 选择 |
|---|---|
| 一句话价值 | 用样稿 A 的「把 CDISC SDTM 标准变成有出处的回答」, 英文 "Turn the CDISC SDTM standard into answers with sources.", 日文同义 |
| 日语 | 保留 (原站就是三语, 删掉会破坏现有路由) |
| 「未通过抽检」警告 | 那条警告在问答站, 这个站上没有, 本回合不涉及 |
| 数字 | 写死在构建里, 没有用 `CountUp` 动画 (没有 JS 也能显示, 不会出现从 0 跳起); `CountUp` 组件仍然没有页面在用 |
| 63 域点击 | 第一期跳到 GitHub 上该域在 `kb-2026.11.28` 标签下的目录, 不是站内页 |
| 字体 | 6 个 fontsource 包全删, 包括等宽的 JetBrains Mono (等宽也改用系统字体) |
| 配色范围 | 全站换色, 文档页和部署包子页也跟着变 (只改配色变量, 排版没动) |
| 导航断点 | 宽度 ≥ 1360 才显示横排导航, 更窄时用汉堡菜单 (英文在最大字号下横排需要约 1255px) |
| 两条旧 e2e 期望 | 改了两条和冻结内容对不上的旧期望 (更新日志和已知限制的标题)。它们和本次改动无关, 我没有在 main 上单独跑来证明它们原本就失败 |

## 7. 数字来源

**当场重新查过的**:

- 63 域、1,917 变量、1,005 codelist、37,939 术语: 用 sdtm-rag `.venv` 读 `data/meta/meta.yaml` 算出。
- 各观察类的域数: 读 KB 中各 `spec.md` 的头部。
- 1,523 个不重名变量: `VARIABLE_INDEX.md` 头部。
- 91 个术语文件、6 个模型章节、6 个实施指南章节: 用 `find` / `ls` 数出。
- 12,487 / 10,435 / 99.02% / 3.3% / 437 / 11 批 / 461+74 页: 见 `METHODOLOGY.md`。

**沿用 `inventory.md` 当天的数, 我没有重跑**:

- 99.2% 及各分类成绩: 这个评测要调 OpenAI embedding, 会产生费用。
- 4,333 个切块、3,781 个后端测试、130 个前端测试、8 家服务商。

## 8. 需要主人拍板 / 本回合没做

1. ~~`site:` 用哪个域名~~ → 已定 (2026-12-10 补充回合, 提交 `2aa3630`): `site:` = `https://sdtm.bojiangz.com`, canonical / og:url / og:image / sitemap / robots.txt 都随之改为该域名。
2. **示例卡片的最终说法**: 已按推荐定为「据真实回答整理 + 来源为示意」。等问答站的来源列表改版上线后, 可以换成逐字摘取的原文。
3. ~~worklog / PROGRESS / CLAUDE.md~~ → 已补记 (补充回合); 交接见 `.work/meta/website_redesign_handoff_2026-12-10.md`。合并时走「网站更新」流程。
4. **问答站配色**: `global.css` 里只写了「问答站将采用同一套数值」, 问答站本身还没改。
5. **e2e 用的是系统 Chrome**: Playwright 自带的 Chromium 在本机下载卡住, 我中途停掉了; 缓存目录里留了一个不完整的 `chromium-1217`, 下次 `npx playwright install chromium` 会重新下载。e2e 是用一个临时配置跑的 (继承 `playwright.config.ts`, 加 `use.channel='chrome'`, 用完已删)。CI 上用默认配置即可。

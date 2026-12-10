# 网站落地页改版 — 交接 (2026-12-10)

> 状态: **本地完成, 未推送**。等主人看效果后再合入 main (Cloudflare Pages 从 main 自动部署)。

## 在哪
- 分支 `hakupao/sdtm-pedia-web-task`; 提交 `94ad366` → `c34a856` → `ef17cae` → `85b4c41` → `2aa3630` → 文档提交 (见 `git log`)
- 汇报 (改动、截图、审阅、代裁项、数字出处): `web/qa/redesign-2026-12/REPORT.md`
- 截图: `web/qa/redesign-2026-12/*.png` (1440 桌面 / 390 手机, 三语 + 深色 + 子页)

## 主人看效果的办法
- 本地: `cd web && npm ci && npm run build && npx astro preview` → http://localhost:4321/zh/
- 或推到分支后用 Cloudflare Pages 的分支预览地址 (proposal §5.2 建议), 验收后再合 main

## 合入时要做
1. 走 CLAUDE.md「网站更新」: build 页数 49 (= 原 46 + `/{zh,en,ja}/platforms/`), commit + push, 确认 Pages 部署成功、https://sdtm.bojiangz.com/ 正常
2. 合入后在 sdtm-rag 回合 2 (问答站换皮) 采用同一套配色: `web/src/styles/global.css` 的 `:root` 变量

## 已定 / 代裁 (详见 REPORT §6)
- 方案 A; 主域 sdtm.bojiangz.com (`web/astro.config.mjs` `site:`); 四平台降为子页保留下载; 日语保留; 作者 Bojiang Zhang / bojiang.org / GitHub hakupao (`web/src/data/author.ts`)
- 演示卡片标注「据问答站真实回答整理; 来源卡片为本站示意」— 问答站来源列表改版上线后可换成逐字原文

## 第 2 轮 (主人看后的修改意见)
- 汇报: `web/qa/redesign-2026-12/round2/REPORT.md`; 截图同目录
- 页头页脚重做, 去字号调节, 主题 / 语言跟随系统 (`/` 按浏览器语言跳转, 兜底英文), 其余页面与图标统一为 A, 三语文案 + README 按正式文风与新口径重写
- 合入时注意: `web/public/_redirects` 已去掉 `/ → /zh/`, 根路径改由页面脚本选语言

## 注意
- e2e 本机用系统 Chrome (`use.channel: 'chrome'` 临时配置); 自带 Chromium 下载曾卡住, 缓存里有不完整的 `chromium-1217`
- 99.2% 等问答侧数字沿用 sdtm-rag `inventory.md` (2026-12-10), 未在本仓重跑

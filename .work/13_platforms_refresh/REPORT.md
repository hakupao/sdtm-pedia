# 13 多平台部署刷新 (v1.5) — 交付汇报

> 2026-12-10 · 分支 `hakupao/docs-multi-platform-web` (本地提交, 未 push / 未合并 / 未打 tag / 未部署)
> 提交: `110c66cb` → `16a057a8` → `2690c34b` → `81b1124d` → 本汇报所在提交

## 改了什么

- **解冻**: PROGRESS (Phase 6.5 行 + 新 13 旁枝行)、AGENT_GUIDE、MANIFEST、CLAUDE.md 冻结线、`archive/ai_platforms/README.md` 顶部说明原因与范围。
- **教程**: 五种部署 × 中英日 = 15 份重写 (入口 / 步骤 / 上限表 / 套餐 / 分享 / 维护 / 官方链接与查阅日):
  Claude Projects (经典版) · **Claude Skills (新)** · ChatGPT Projects · Gemini Skills · Gemini Notebook (原 NotebookLM)。
- **发布包** `releases/v1.5/` (v1.4 未动): ChatGPT / Gemini / Notebook 指令只改平台称呼 (Gemini 去掉「全量注入」假设);
  Gemini 改为 skill 文件夹 `sdtm-pedia/` (SKILL.md + 4 参考文件); 顶层 README / USER_GUIDE / PLATFORM_COMPARISON / KNOWN_LIMITATIONS / CHANGELOG 加 v1.5 段;
  `BUILD_MANIFEST.json` 含 `kb_versions`。工具: `tools/build_claude_skill.py` (新), `build-bundles.sh` / `build_release.sh` (加 skill 与 kb_versions)。
- **站点**: 内容源切 v1.5; `/deploy/claude-skill/` 三语新页; 平台页五卡 (KB 版本、历史测试得分 + 测试对象名、未提供试用的原因); 对比表 9→11 行 (新增「知识库版本」「平台上限」), 5 列;
  量化区标题与说明注明 2026-04/05 测试时间与平台变更、旧分数为历史记录; 删 ChatGPT GPT / Gemini Gem 试用链接 (Notebook 链接保留, 官方称重定向);
  横幅改写; 下载区在 v1.5 Release 上传前显示待发布提示 (`downloads.json` `published: false`)。docs/REFERENCE{,_CN}.md、README{,_CN}.md 同步撤链接与旧说法。

## 新发布包内容与大小 (`bash tools/build_release.sh v1.5 --skip-jp`, 本地 `web/dist-bundles/`, 未上传)

| ZIP | 文件数 | 大小 | KB 版本 |
|---|---:|---:|---|
| claude_bundle_v1.5.zip | 23 | 0.8 MiB | 2026-05-22 (v1.4 文件逐字节一致) |
| claude_skill_bundle_v1.5.zip | 300 | 1.8 MiB | kb-2026.11.28 |
| sdtm-pedia-skill_v1.5.zip (可直接导入) | 297 | 1.8 MiB (解压 9.5 MiB) | kb-2026.11.28 |
| chatgpt_bundle_v1.5.zip | 13 | 1.5 MiB | 2026-05-22 |
| gemini_bundle_v1.5.zip | 8 | 0.5 MiB | **2026-05-20** (v1.3 生成, 不含 v1.4 PP 补充) |
| notebooklm_bundle_v1.5.zip | 47 | 1.6 MiB | 2026-05-22 |

四个沿用包都未含 kb-2026.11.28 的 194 个文件修订, 处处标明; 新上限下无需重拆 (ChatGPT 需 Go/Plus 以上, 免费版 5 文件不够)。

## Claude Skill 自测

Claude Code 2.1.341, 仓库外隔离目录, 3/3: 自动触发 skill, 只读 skill 内文件, 答案与 KB 一致 (AESER Y/N + Exp; AESEVGR 先否定前提; LBNRIND / C78736)。
局限: 未测 claude.ai 上传; 本机全局 CLAUDE.md 导致英/日题用中文回答。记录 `evidence/step_07_skill_selftest.md`。

## 审阅与测试

- 规则 A (document-specialist): 15 条官方事实 14 CONFIRMED + 1 PARTLY (GPT 退役时态, 已修); 三语步骤 5/5 一致; 沿用文件逐字节一致。
- R1 (critic): PASS-WITH-FIXES, 4 MAJOR / 8 MINOR 全修。R2 (verifier): PASS, 2 nit 已修。
- 收尾时自查发现 Gemini 包 KB 日期写错 (2026-05-22 → 实为 2026-05-20), 已全量修正 (failures/step_16_attempt_1.md)。
- `81b1124d`: vitest 65/65; build 52 页 (+3 = 三语 claude-skill); e2e 31/31; check_links live docs 42 (= 基线); 守卫测试变异 3/3 被抓 (`evidence/step_11_mutation.log`)。
- e2e 注意: 共享 Playwright 缓存缺 headless shell, 用不入库的 `web/playwright.chrome.config.ts` (系统 Chrome) 跑; 为解除卡住的下载, 按命令行 `pkill` 了 playwright 安装进程, 可能波及其他工作区同名进程, 事后未见残留锁。

## 截图

`.work/13_platforms_refresh/evidence/screenshots/` — platforms-{zh,en,ja}-desktop.png, platforms-zh-mobile.png, compare-zh-desktop.png, deploy-claude-skill-zh.png, deploy-chatgpt-en.png。

## 需主人实测 / 决定

见 `OWNER_CHECKLIST.md` (A Claude Skills 上传与大小写 / 免费档; B Claude 经典版与 .md 上传; C ChatGPT Projects 指令长度与链接共享, 是否把共享项目链接当试用入口;
D Gemini skill 上传文件夹与参考文件读取; E Notebook 旧链接重定向; F 合入后建 Release v1.5、提交重建的 BUILD_MANIFEST、`downloads.json` 改 `published: true`、是否打 tag)。

## 后续 (不在本任务)

按当前 KB 重新生成四平台包; ChatGPT GPT → plugin 迁移; `claude/system_prompt.md` 内「~190K tokens」旧说法随重生一并修。

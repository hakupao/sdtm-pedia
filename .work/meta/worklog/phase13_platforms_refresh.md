# Worklog — 13 多平台部署刷新 (Release v1.5)

> 写入策略: 阶段 close 时 append。入口 `.work/13_platforms_refresh/PLAN.md`。

## 2026-12-10 — 解冻 + v1.5 刷新 (分支 `hakupao/docs-multi-platform-web`, 本地提交, 未推送)

- 主人决定: 多平台部署线解冻, 教程按各平台现行方式重写, 新增 Claude Skills; GPT→plugin 迁移不在本任务; Gemini 自动转换 skill 不作试用入口。
- 协调者代裁 (选项 A): 四平台上传文件沿用 v1.4 (KB 2026-05-22), Claude Skill 用 `kb-2026.11.28`; 各处写明版本。
- 官方复核 (2026-12-10) → `evidence/official_docs/`; 与基线报告的差异记在 PLAN §2。
- `releases/v1.5/`: 5 个部署目录 (claude / claude_skill 新 / chatgpt / gemini 改 skill 文件夹 / notebooklm); 15 份教程三语重写;
  顶层 README / USER_GUIDE / PLATFORM_COMPARISON / KNOWN_LIMITATIONS / CHANGELOG 更新; BUILD_MANIFEST 带 kb_versions。
- `tools/build_claude_skill.py` (从 git tag 取 KB, 校验 frontmatter 与 kb 内链接); `web/scripts/build-bundles.sh` 加 claude_skill 与可导入 ZIP。
- Claude Skill 在 Claude Code 隔离目录自测 3/3 (`evidence/step_07_skill_selftest.md`)。
- 站点: 内容源切 v1.5; 第 5 个部署目标 `/deploy/claude-skill/`; 平台卡片显示 KB 版本与「历史测试得分」; 对比表 9→11 行 5 列;
  量化区加测试时间与平台变更说明; 删 GPT / Gem 试用链接; 冻结横幅改为解冻说明; 下载区在 v1.5 Release 上传前显示待发布提示。
- 解冻记录: PROGRESS / AGENT_GUIDE / MANIFEST / CLAUDE.md 冻结线 / archive/ai_platforms/README.md。
- 审阅: 规则 A 15 条 14 CONFIRMED + 1 PARTLY; R1 (critic) PASS-WITH-FIXES 4 MAJOR / 8 MINOR 全修; R2 (verifier) PASS。
- 测试: vitest 65/65; build 52 页; e2e 31/31 (系统 Chrome 临时配置); check_links live docs 42。复盘 `.work/13_platforms_refresh/RETROSPECTIVE.md`。

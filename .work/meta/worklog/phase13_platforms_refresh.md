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

## 2026-12-10 (续) — 按主人账号实测回改教程 + rebase 到 main

- 协调方用 Chrome 在主人账号代测 (`.work/13_platforms_refresh/TEST_RESULTS_2026-12-10.md`): B (Claude Projects) / C1-C4 (ChatGPT) / D1-D4 (Gemini Skills) / E1 (Notebook 旧链接) 通过; A (claude.ai 封禁自动化) / C5 / D5 / E2-E4 未测。
- 教程三语回改: Gemini 调用 `/`→`@`、可选文件夹或多选 5 个文件 (删 zip 写法)、创建后等几秒出现在「已安装」、说明段补 4 题冒烟结果;
  ChatGPT 指令编辑后点 Save、来源标签上传; Claude Projects 无 coordinator 开关、知识区现名 Context (Add → Upload from device)、.md 可直传;
  Claude Projects / Skills 加「回答语言受账号个人偏好影响」; Notebook 旧链接跳 notebook.google.com 的实测说明。
- OWNER_CHECKLIST 对应条目标「已实测 2026-12-10」, 未测项保留并注明原因; C6 记主人决定 (不用共享链接)。
- rebase 到 origin/main (d309d1a4): 冲突按 main 口径 + 本分支平台内容合并 (nav.guide 存档标签与 docs.archive.note 保留, 去掉「已冻结」句并指向「多平台部署」; PROGRESS 07/11/12 用 main 行 + 13 行; CLAUDE.md 用 main 的 KB 更新流程 + releases/v1.5; REFERENCE 用 main 的问答行)。
- 测试: build 52 页; vitest 65/65; e2e 31/31 (系统 Chrome 临时配置); check_links live docs 42。
- rebase 提交号对照 (旧→新): 110c66cb→b9208c92, 16a057a8→4ae7c08b, 2690c34b→058c7eec, 81b1124d→f4f1bb41, 8aafef7c→aac3cf03; 旧链备份分支 `backup/pre-rebase-13-1946`。REPORT / evidence 中的旧提交号未改写 (历史记录)。
- guide 页提示条: main 的「v1.4 存档」口径与本分支内容源 (`releases/v1.5/`) 不符, 改为「v1.5 部署包随包文档」+ README / METHODOLOGY 指引; nav.guide 去掉「存档」。

## 2026-12-10 (续 2) — Claude Skills 撤出 v1.5 (主人决定)

- 主人在 claude.ai 上传 `sdtm-pedia-skill_v1.5.zip` 报「Zip contains too many files (maximum 200)」(297 个文件), 决定「这个先不做了」。
- 站点: 平台页 / 对比页 / 下载区 / 部署路由 / 文案撤下 Claude Skills (四种部署); `/deploy/claude-skill/` 不再生成 (52→49 页); 无指向 skill 的链接 (e2e 断言)。
- 发布: `claude_skill/` 与 `tools/build_claude_skill.py` 保留; `web/scripts/build-bundles.sh` 默认不打包 (INCLUDE_CLAUDE_SKILL=1 才打); KB_VERSIONS / BUILD_MANIFEST 只列 4 个资产, skill 记在 `unpublished`;
  CHANGELOG / KNOWN_LIMITATIONS / README / USER_GUIDE / PLATFORM_COMPARISON 三语、REFERENCE{,_CN}、README{,_CN}、PROGRESS 同步; 四份教程的「最新内容用 Claude Skills」改指 GitHub `knowledge_base/`。
- 测试: build 49 页; vitest 65/65; e2e 31/31 (系统 Chrome 临时配置, 未提交); check_links live docs 42。

## 2026-12-10 (续 3) — 合入 main + Release v1.5 + 站点上线 (阶段收口)

- 主人决定 (12-10): 多平台部署全面更新 (四种部署教程三语重写 + `releases/v1.5/`); Claude Skills 因 claude.ai skill ZIP 上限 200 文件 (本包 297) 撤下, 目录与脚本保留不发布;
  GPT → ChatGPT plugin 迁移另开任务, 不在 v1.5; Gemini 自动转换出的 skill 不保留, 不作试用入口。
- 协调方代测结果见 `.work/13_platforms_refresh/TEST_RESULTS_2026-12-10.md`: B / C1-C4 / D1-D4 / E1 通过; A 主人本人实测失败 (上传超 200 文件); C5 / D5 / E2-E4 未测 (无第二账号 / 系统文件选择框)。
- 合入 main 后按 OWNER_CHECKLIST F1-F2 执行:
  - `7a148406` 在 main `3362bc2a` 上重建四个 ZIP, 更新 `releases/v1.5/BUILD_MANIFEST.json` 的哈希与 git_commit; 标签 `v1.5` 指向此提交。
  - GitHub Release「v1.5 — Platform refresh: four deployment bundles」2026-12-10T11:03:15Z 发布, 4 个资产: claude 0.80 / chatgpt 1.55 / gemini 0.53 / notebooklm 1.63 MB (字节数见 `gh release view v1.5 --json assets`); 未设为 Latest (Latest 仍为 `kb-2026.11.28`)。
  - `436ba509` `web/src/data/downloads.json` `published: true` (平台页出现 4 个下载链接); `d1c80711` e2e 断言改为期望 4 个 v1.5 下载链接。
- 线上核对 (2026-12-10 20:06 JST): `curl -s https://sdtm.bojiangz.com/{en,zh,ja}/platforms/ | grep -o 'releases/download/v1.5/[^"]*' | sort -u` 各 4 条, 页面无 `claude-skill`;
  `curl -sIL -o /dev/null -w '%{http_code}' https://github.com/hakupao/sdtm-pedia/releases/download/v1.5/gemini_bundle_v1.5.zip` → 200。
- F3 (是否另打 `v1.5-company-release`) 未执行, 保留给主人; 主人账号内的测试残留 (ChatGPT / Claude 项目、Gemini 技能) 待主人按需删除。
- 阶段收口: `_progress.json` status=done; PROGRESS 13 行改为已上线; 复盘 `.work/13_platforms_refresh/RETROSPECTIVE.md` 改为终版。

## 2026-12-22 收口后的补记: 两项后续搁置; 检查单改准; 旧链备份改为本机存档引用

- 主人决定 (2026-12-22, 协调方待办项「收尾清理里留给你定的四件小事」上的选项回复, 经协调方任务消息转达; 问题 → 回答, 逐字):
  「「GPT 迁移为 plugin」和「Claude Skills 压到 200 个文件」是先不做吗？」→「先不做，看板里标成搁置」
- 落实: `docs/PROGRESS.md` 13 行、`.work/13_platforms_refresh/_progress.json` 的 `pending`、`OWNER_CHECKLIST.md` A 节「后续方向」都标为搁置。
  当时写成「另开任务 / 另做」的留档不改 (`REPORT.md`「后续」、`PLAN.md` 范围句、`RETROSPECTIVE.md` 决策表、14 的 `PLAN.md`「不做」、本文件旧条目)。
- `OWNER_CHECKLIST.md` 改准 (协调方裁定, bot 受托代裁):
  - C5 / D5 仍待主人 (需第二个账号), 没动。
  - E2-E4: 操作路径已由 2026-12-18 的 v1.6 实测走通 (`.work/14_platforms_kb_refresh/evidence/step_09_live.md`); 那次用的是 v1.6 文件与 4 道题, 记录没写账号档位, 免费档条件未测。各行原文不改, 加补记。
  - F1 / F2 / F4 已于 2026-12-10 完成 (见上一条)。F3: `git tag -l 'v1.5*'` → 只有 `v1.5` (`git rev-parse 'v1.5^{commit}'` → `7a148406…`), `v1.5-company-release` 没有打。
- 看板 Phase 6.5 行状态改为已完成 (协调方裁定, bot 受托代裁): 13 (v1.5) 与 14 (v1.6) 都已上线。`.work/AGENT_GUIDE.md` 同口径。
- **旧链备份改为本机存档引用** (协调方裁定, bot 受托代裁, 主人可推翻): 上面 2026-12-10 条目里的备份分支 `backup/pre-rebase-13-1946` 已于 2026-12-22 改成
  `refs/archive/backup/pre-rebase-13-1946` → `8aafef7c`, 分支本身已删。
  - 它只存在于做这次清理的那台机器的那个克隆里, 不推送到任何远端; 新克隆里没有它, 旧提交号 (`110c66cb` `16a057a8` `2690c34b` `81b1124d` `8aafef7c`) 在别处也就取不到。
  - 按分支名写的旧命令, 在名字前加 `archive/` 即可, 例如 `git log main..archive/backup/pre-rebase-13-1946` (`git rev-parse archive/backup/pre-rebase-13-1946` → `8aafef7c…`)。
  - 比对结论 (2026-12-22): 这 5 个提交的改动都已在 main 上 (对应 `b9208c92` `4ae7c08b` `058c7eec` `f4f1bb41` `aac3cf03`); 存档只为让按旧提交号写的核对命令还能复跑。

## 2026-12-22 补记二: 三处内部文档按裁定改准 (协调方裁定, bot 受托代裁)

- `.work/AGENT_GUIDE.md`「不要做的」: 历史只读的发布包由 `releases/v1.{0-4}/` 改为 `releases/v1.{0-5}/` (现行是 v1.6)。
  依据: `grep RELEASE_DIR web/src/content.config.ts` → `../releases/v1.6`; 搁置的 Claude Skills 目录在 v1.6 下也有一份 (`ls releases/v1.6/self_deploy/` 含 `claude_skill`), 不需要再动 v1.5。
- `CLAUDE.md`「冻结线」一节: 解冻原因里的「新增 Claude Skills」去掉, 另起一句写 Claude Skills 已从发布中撤下、2026-12-22 主人决定搁置 (先不做)。「Auto Mode 上下文」一节没有动; 总行数 119。
- `.work/meta/worklog/INDEX.md` 反查表的 Phase 6.5 行: 补上 2026-12-10 解冻后的记录在本文件 (v1.5) 与 `phase14_platforms_kb_refresh.md` (v1.6), 均已上线。
- 没改 (照裁定): `releases/v1.6/CHANGELOG.{zh,en,ja}.md` 第 70 行把 Claude Skills 写成后续要做 — 那是发布当时的记录; `web/.env.example` 与「各 `.env*` 不得提交」的字面出入 — 等主人说。

# 13 多平台部署内容全面更新 (Release v1.5) — PLAN

> 状态: **已完成** (2026-12-10), 待主人实测 (OWNER_CHECKLIST.md) 与合入
> Tier: 3 (>15 step, 对外发布内容, 多平台)
> 分支: `hakupao/docs-multi-platform-web` (本地提交, 不 push / 不合并 / 不打 tag / 不部署)
> 依据: 主人 2026-12-10 决定 (经协调者派单); 平台现状调查 `coelacanth/.work/12_content_polish/PLATFORMS_2026-12.md` (只读);
> 本任务官方复核 `evidence/official_docs/` (2026-12-10)

## 0. 范围与决定

主人 2026-12-10 的决定:
- 多平台部署线**解冻**, 内容按各平台现行方式全面更新, 并**新增 Claude Skills 部署**。
- ChatGPT GPT → plugin 迁移**不在本任务** (另有待办)。
- Gemini 自动转换出的 skill **不保留为试用入口**; 教程改为读者自建 skill。
- (协调者代裁, 2026-12-10, 选项 A) 四平台上传文件沿用 v1.4 内容 (KB 2026-05 版), Claude Skill 用当前 KB `kb-2026.11.28`;
  四平台包尚未包含 Tier B 的 194 处补修, 以 Claude Skill 为最新; 在 BUILD_MANIFEST / CHANGELOG / 教程 / 站点平台页写明。
  按当前 KB 重新生成四平台包 = 后续任务, 本任务不做。

不做: KB 本体 (`knowledge_base/`) 改动; v1.4 改动 (冻结, 只读); push / 合并 / tag / 部署 / GitHub Release; jp_delivery。

## 1. 部署方式映射 (v1.4 → v1.5)

| 平台 | v1.4 | v1.5 | 上传内容 |
|---|---|---|---|
| Claude | Projects | 经典版 Projects (不变, 注明关 Project coordinator) | 19 文件, 与 v1.4 字节一致 |
| Claude Skills (新) | — | Skill ZIP (`sdtm-pedia/SKILL.md` + `kb/` 原样 KB) | 当前 KB 296 文件 + SKILL.md |
| ChatGPT | 自定义 GPT (12-11 退役) | ChatGPT Projects | 9 文件, 字节一致; 指令改称呼 |
| Gemini | Gem (12-17 移除) | Gemini skill (`sdtm-pedia/SKILL.md` + 4 参考文件) | 4 文件字节一致; SKILL.md = 指令 + frontmatter |
| NotebookLM | NotebookLM | Gemini Notebook (原 NotebookLM) | 42 来源, 字节一致; 指令改称呼 |

## 2. 新上限下的拆分检查 (官方 2026-12-10)

| 平台 | 上限 | 本包 | 结论 |
|---|---|---|---|
| Claude Projects | 30 MB/文件; 数量不限但须装进上下文; RAG 仅付费档 | 最大 1.0 MB; 1.28M tokens | 合规; 需付费档 (RAG) |
| Claude Skills | ZIP 大小 / 文件数未公开; name ≤64 小写连字符不含 claude/anthropic; description ≤200 (帮助页) / ≤1024 (平台文档) | ZIP ≈1.9 MB, 297 文件; description ≤200 | 按严者; ZIP 上限需主人实测 |
| ChatGPT Projects | Free 5 / Go·Plus 25 / Pro·Business·Ent·Edu 40 文件; 一次最多 10; 2M tokens/文本文件 | 9 文件, 最大 1.03M tokens | Go/Plus 以上合规; Free 不够 (不为 Free 另拆, 教程写明) |
| Gemini skill | 合计 100 MB; ≤100 文件; SKILL.md ≤10 MB; name ≤64; description ≤1024 | 5 文件, 2.2 MB | 合规 |
| Gemini Notebook | 免费 50 来源; 500K 词或 200 MB/来源 | 42 来源; 最大 302,140 词 | 免费档即合规 |

事实核对差异 (对照基线报告):
- Gemini skill「≤100 文件、SKILL.md ≤10 MB」: 基线标「未能核实」, 本次在 18977944 找到原文 → 采用。
- ChatGPT Projects 分享: 除邀请外还有「Anyone with a link」(任何登录 ChatGPT 的用户凭链接可加入), 计入协作者上限。
- Claude 新版 Projects「没有知识库」: 官方页未直说, 只说「不能分享」→ 教程只写「不能分享」并建议用经典版。
- Claude Skills 免费档: 帮助页列 Free, 平台文档不列 → 写「帮助中心列为全档可用」, 列入主人实测。
- Claude 上下文窗口 1M: 本次未复核 → 教程与站点不写具体窗口大小。
- Claude 项目文件类型列表未列 .md (2026-04 实测可传) → 列入主人实测; 不预先改 .txt。

## 3. 步骤

| # | 步骤 | 产物 | 审 |
|---|---|---|---|
| S0 | 定向 + 官方复核 + 规划 | 本文件, evidence/official_docs/ | advisor |
| S1 | 建 releases/v1.5 (复制 v1.4, 不动 v1.4) | releases/v1.5/ | — |
| S2 | ChatGPT: 指令称呼改 Project; 教程三语重写 | self_deploy/chatgpt/ | R1 |
| S3 | Gemini: skill 目录 (SKILL.md + 4 参考文件); 教程三语重写 | self_deploy/gemini/ | R1 |
| S4 | Claude Projects 教程三语重写 (经典版) | self_deploy/claude/ | R1 |
| S5 | Gemini Notebook: 指令称呼; 教程三语重写 | self_deploy/notebooklm/ | R1 |
| S6 | Claude Skill: 生成脚本 + skill 目录 + 教程三语 | tools/build_claude_skill.py, self_deploy/claude_skill/ | R1 |
| S7 | Claude Skill 本机自测 (Claude Code, 隔离目录) | evidence/step_07_skill_selftest.md | 记录原始输出 |
| S8 | 发布包顶层文档 (README / USER_GUIDE / PLATFORM_COMPARISON / KNOWN_LIMITATIONS / CHANGELOG) v1.5 段 | releases/v1.5/*.md | R1 |
| S9 | 打包: build-bundles 5 包 + skill ZIP; BUILD_MANIFEST | web/dist-bundles/ (gitignored), BUILD_MANIFEST.json | 命令可复跑 |
| S10 | 站点: content 指 v1.5; 第 5 个部署目标; 平台页 / 对比页 / 量化区 / 横幅 / 试用链接 / 下载区 | web/src/** | R1 |
| S11 | 测试: vitest / build / e2e / check_links; 截图 | evidence/step_11_*.md, screenshots | — |
| S12 | 解冻记录: PROGRESS / AGENT_GUIDE / CLAUDE.md 冻结线 / archive README | — | R1 |
| S13 | 规则 A 抽检 (见 §4) | evidence/step_13_audit.md | 独立 |
| S14 | 审阅 R1: 独立代理 (`oh-my-claudecode:critic`) 审教程与站点数据的事实与文风 | evidence/review_r1.md | — |
| S15 | 修 R1 问题; 复核 R2: `oh-my-claudecode:verifier` | evidence/review_r2.md | — |
| S16 | worklog / RETROSPECTIVE / 提交 | RETROSPECTIVE.md, commit | — |

## 4. 规则 A 抽检 (教程改写率 >50%)

- N = 15 条事实主张, 从 5 平台 × 3 语教程与站点数据中随机抽 (每平台 3 条), 由审阅代理对照 `evidence/official_docs/` 与官方 URL 独立判定。
- 三语一致: 5 平台各抽 1 个段落 (共 5), 比对 zh/en/ja 的数字、步骤顺序、菜单名是否一致。
- 内容字节一致: 四平台沿用的上传文件用 `cmp` 对 v1.4 全量比对 (非抽样)。
- 结果留 `evidence/step_13_audit.md`。

## 5. 需主人实测清单

见 `OWNER_CHECKLIST.md` (每条写账号 / 点什么 / 预期)。

## 6. 恢复

见 `_progress.json` 的 `recovery_hint`。失败尝试归档 `failures/`。

# Claude Skills 部署指南

本指南面向需要以 Claude Skill 形式部署 SDTM Pedia 的管理员。skill 由 `SKILL.md`（名称、描述和使用规则）和完整知识库（`kb/` 目录，296 个 Markdown 文件）组成；Claude 在回答 SDTM 问题时会根据描述自动加载该 skill，并按需读取相关文件。

> **知识库版本**：本 skill 收录 2026-11-28 版知识库（`kb-2026.11.28`），是 v1.5 各部署包中最新的内容；其他四个平台的部署包仍为 2026-05-22 版。与其他平台的部署包不同，本 skill 未经压缩合并，包含完整的变量定义、假设、示例和受控术语取值。

## 部署前确认

| 项目 | 说明 |
| --- | --- |
| 账号 | Claude 帮助中心列明 Free、Pro、Max、Ultra、Team、Enterprise 均可使用 skills；但 Claude 开发者文档将自定义 skill 列为付费版功能，两处说法不一致，以账号中实际显示为准。 |
| 代码执行 | 须开启代码执行。个人版在 **Settings > Capabilities** 中开启 **Code execution and file creation**（新版界面称 **Create and edit files**）；Team / Enterprise 由组织 Owner 控制（Team 版默认开启）。 |
| 部署资料 | 发布页的 `sdtm-pedia-skill_v1.5.zip`（约 1.8 MB，ZIP 根目录为 `sdtm-pedia/` 文件夹）；或本包 `sdtm-pedia/` 文件夹，自行压缩（须保持文件夹为 ZIP 根目录）。 |
| 数据合规 | 确认组织允许在 Claude 中使用上述资料，并遵守数据安全要求。 |

## 平台上限与本包

| 平台要求（2026-12-10 查阅） | 本包 |
| --- | --- |
| ZIP 须以 skill 文件夹为根目录，内含 `SKILL.md` | `sdtm-pedia/SKILL.md` |
| 名称不超过 64 个字符，仅小写字母、数字和连字符，不得含 “claude” 或 “anthropic” | `sdtm-pedia` |
| 描述不超过 200 个字符（帮助中心；开发者文档为 1,024 个字符） | 177 个字符 |
| `SKILL.md` 正文建议少于 500 行 | 56 行 |
| ZIP 大小与文件数上限：官方未公开具体数字 | ZIP 约 1.8 MB，297 个文件（解压后约 9.5 MB） |

## 部署步骤（claude.ai）

1. 按上表开启代码执行。
2. 在左侧边栏点击 **Plugins**（或访问 claude.ai/plugins），点击 **Add**，选择 **Upload plugin**，选择 `sdtm-pedia-skill_v1.5.zip`。若边栏仍显示 **Customize**，则进入 **Customize > Skills**，点击 **+**，选择 **+ Create skill**，再选择 **Upload a skill**。
3. 上传完成后，确认列表中出现 `sdtm-pedia`，且右侧开关为开启状态。关闭开关后 Claude 不会使用该 skill。
4. 新建对话，直接提出 SDTM 问题。按官方说明，Claude 会根据描述自动调用该 skill，无需另行指定。按下方「基础验证」提问，确认回答正常。

> 说明：本项目仅在 Claude Code 上实测过该 skill；claude.ai 上的上传与自动调用尚未由本项目实测。若上传时提示缺少 `skill.md`，请将 `SKILL.md` 改名为小写 `skill.md` 后重新压缩上传，并告知维护者。

## 在 Claude Code 中使用（可选）

将 `sdtm-pedia/` 文件夹复制到 `~/.claude/skills/`（所有项目可用）或项目的 `.claude/skills/` 下即可。2026-12-10 在 Claude Code 2.1.341 上自测：3 道题（变量取值、不存在的变量、日文提问）均自动调用 skill 并给出与知识库一致的回答。

## 基础验证

- 询问 AE 域 `AESER` 的取值和 Core 属性，回答应给出 Y / N、Core 为 Exp，并说明依据。
- 询问 `LBNRIND` 的受控术语，回答应给出码表 C78736 及其取值。
- 询问一个不存在的变量（例如 `AESEVGR`），回答应先指出该变量不是标准变量，而不是编造属性。

如 Claude 未调用 skill，请确认代码执行已开启、skill 开关为开启状态，并在提问中写明 SDTM。

回答语言可能受 Claude 账号个人偏好设置影响：如个人偏好要求用某种语言作答，用其他语言提问时也可能按该语言回答。

## 团队共享

- **Team / Enterprise**：可将自己创建的 skill 共享给指定同事（按群组共享仅限 Enterprise），或发布到组织（Publish to org）。
- **其他套餐**：每位使用者需将 skill 上传到自己的账号。
- 请明确禁止输入项目机密、患者信息或未脱敏数据。

## 维护

- 更新前先以另一名称（例如修改文件夹名与 `SKILL.md` 中的 `name` 为 `sdtm-pedia-test`）上传测试 skill，验证通过后再替换正式 skill。
- 记录更新日期、维护者、变更摘要和验证结果。

## 使用边界

本 skill 是 SDTM 查询和解释的辅助工具。正式提交、医学编码、项目级映射和质量控制仍须由负责人员按组织流程确认。

## 官方说明（2026-12-10 查阅）

- Use skills in Claude：https://support.claude.com/en/articles/12512180-use-skills-in-claude
- How to create custom skills：https://support.claude.com/en/articles/12512198
- Agent Skills 概览：https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Skill 编写最佳实践：https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

平台界面与套餐条件可能变化，请以官方说明为准。

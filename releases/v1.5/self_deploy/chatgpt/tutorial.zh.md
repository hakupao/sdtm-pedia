# ChatGPT Projects 部署指南

本指南面向需要在 ChatGPT 中自行部署 SDTM Pedia 的管理员。部署方式为 ChatGPT Projects：将项目指令和 9 个知识文件加入一个项目。

> **平台变更**：ChatGPT 自定义 GPT 定于 2026-12-11 退役（FedRAMP 工作区及获批延期的部分企业工作区为 2027-02-28），退役后 GPT 及其页面将无法访问；个人账号已不能新建 GPT。v1.4 的 GPT 部署方式不再适用，本版改为 Projects。旧 GPT 迁移为 plugin 的方法不在本指南范围内。
>
> **知识库版本**：本包的知识文件随 v1.4 生成，对应 2026-05-22 版知识库，尚未包含 2026-11-28 知识库补修（`kb-2026.11.28`，共修订 194 个文件）。需要最新内容时，请直接查阅 GitHub 上本仓库的 `knowledge_base/`。

## 部署前确认

| 项目 | 说明 |
| --- | --- |
| 账号 | ChatGPT Go、Plus、Pro、Business、Enterprise 或 Edu。免费版每个项目最多 5 个文件，放不下本包的 9 个文件。 |
| 部署资料 | 本包 `system_prompt.md`（项目指令，约 6,000 字符）和 `uploads/` 下的 9 个 Markdown 文件，合计约 9.3 MB。 |
| 数据合规 | 确认组织允许在 ChatGPT 中使用上述资料，并遵守数据安全要求。 |

## 平台上限与本包

| 平台上限（2026-12-10 查阅） | 本包 |
| --- | --- |
| 每个项目的文件数：Free 5，Go / Plus 25，Pro / Business / Enterprise / Edu 40 | 9 个文件 |
| 一次最多上传 10 个文件 | 9 个文件可一次上传 |
| 文本文件每个不超过 200 万 tokens，文档每个不超过 512 MB | 最大单文件约 103 万 tokens（估算）、约 4.0 MB |
| 项目指令的字符上限：官方未说明 | 约 6,000 字符 |
| 支持 Markdown（`.md`） | 全部为 `.md` |

## 部署步骤

1. 在 ChatGPT 网页版左侧边栏，将鼠标移到 **Projects** 上，点击 **+**（New project）。
2. 输入项目名称，例如 `SDTM Pedia - Internal Reference`，点击 **Create project**。
3. 在项目右上角点击 **•••**，选择 **Project settings**（中文界面为「项目设置」），将 `system_prompt.md` 的全部内容粘贴到 **Instructions**（「指令」）字段。编辑后才会出现 **Save**（「保存」）按钮，请点击保存。
4. 在项目页面打开 **Sources**（「来源」）标签，点击 **Add sources**（「添加来源」）并选择上传，一次选中 `uploads/` 下的全部 9 个文件。文件名请保持不变，指令中按文件名引用各文件。
5. 在项目内新建对话，按下方「基础验证」提问，确认回答正常。

## 基础验证

- 询问 AE 域 `AESER` 的含义、Core 属性和受控术语，回答应给出依据。
- 询问 `LB`、`MB`、`IS` 三个域的适用场景，回答应能区分。
- 询问一个不存在的变量（例如 `AESEVGR`），回答应指出该变量不是标准变量，而不是编造属性。

回答明显偏离时，先检查：指令是否完整粘贴、9 个文件是否全部上传并显示在项目来源列表中。

## 团队共享

- 在项目中点击 **Share**：可按邮箱邀请成员（Business / Enterprise / Edu 还可按姓名或工作区群组邀请），权限为 **Chat**（可使用项目、查看文件和指令）或 **Edit**（还可修改指令、增删文件、邀请他人）。
- 也可将链接设置为 **Anyone with a link**：任何已登录 ChatGPT 的用户凭链接即可加入项目。
- 协作者上限由项目所有者的套餐决定：Free 5 人，Go / Plus 10 人，Pro / Business / Enterprise / Edu 100 人。共享项目自动使用仅限项目的记忆。
- 共享项目是「邀请加入协作」，不是公开的试用页面；加入者能看到项目内的对话、文件和指令。请只给少数维护者 Edit 权限，并明确禁止输入项目机密、患者信息或未脱敏数据。

## 维护

- 更新前先在另建的测试项目中验证，通过后再替换正式项目中的指令或文件。
- 记录更新日期、维护者、变更摘要和验证结果。

## 使用边界

本项目是 SDTM 查询和解释的辅助工具。正式提交、医学编码、项目级映射和质量控制仍须由负责人员按组织流程确认。

## 官方说明（2026-12-10 查阅）

- Projects in ChatGPT：https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- 自定义 GPT 退役与迁移 FAQ：https://help.openai.com/en/articles/20001519
- Uploading files to ChatGPT：https://help.openai.com/en/articles/8555545

平台界面与套餐条件可能变化，请以官方说明为准。

# Claude Projects 部署指南

本指南面向需要在 Claude 中自行部署 SDTM Pedia 的管理员。部署方式为 Claude 经典版 Projects：将项目指令和 19 个知识文件加入一个项目。

> **知识库版本**：本包的知识文件随 v1.4 生成，对应 2026-05-22 版知识库，尚未包含 2026-11-28 知识库补修（`kb-2026.11.28`，共修订 194 个文件）。需要最新内容时，请直接查阅 GitHub 上本仓库的 `knowledge_base/`。

## 部署前确认

| 项目 | 说明 |
| --- | --- |
| 账号 | Claude 个人付费版（Pro / Max / Ultra）或 Team / Enterprise。 |
| 付费要求的原因 | 免费账号也能创建项目（最多 5 个），但本包约 128 万 tokens（估算），超出上下文窗口，需依赖项目检索（RAG）；RAG 仅在付费版提供。 |
| 项目类型 | 使用**经典版**项目。新版项目（beta）不能与他人共享。 |
| 部署资料 | 本包 `system_prompt.md`（项目指令）和 `uploads/` 下的 19 个 Markdown 文件，合计约 4.6 MB。 |
| 数据合规 | 确认组织允许在 Claude 中使用上述资料，并遵守数据安全要求。 |

## 平台上限与本包

| 平台上限（2026-12-10 查阅） | 本包 |
| --- | --- |
| 项目文件每个不超过 30 MB | 最大单文件约 1.0 MB |
| 文件数量不限，但内容须能装入上下文；接近上限时自动启用 RAG，容量最多扩大约 10 倍 | 19 个文件，约 128 万 tokens（估算），依赖 RAG |
| 官方文件类型列表未列出 `.md` | 2026-12-10 实测可直接上传 `.md`（19 个一次上传成功）；如上传被拒，请将扩展名改为 `.txt` 后再上传 |

## 部署步骤

1. 打开 Claude，进入 Projects 页面，新建项目（claude.ai/projects/create）。2026-12-10 实测，创建界面只有名称和目标两栏，没有 **Project coordinator** 开关，建成的即经典版项目；如你的界面出现该开关，请将其关闭。
2. 填写项目名称，例如 `SDTM Pedia - Internal Reference`，然后创建。
3. 在项目右栏的 **Instructions** 处点击 **Add**，粘贴 `system_prompt.md` 的全部内容，点击 **Save instructions**。
4. 在项目右栏的 **Context**（项目知识区现在的名称）处点击 **Add**，选择 **Upload from device**，一次选中 `uploads/` 下的全部 19 个文件，完成后应显示「Context · 19 files」。文件名请保持不变，指令中按文件名引用各文件。
5. 在项目内新建对话，按下方「基础验证」提问，确认回答正常。

## 基础验证

- 询问 AE 域 `AESER` 的含义、Core 属性和受控术语，回答应给出依据。
- 询问 `LB`、`MB`、`IS` 三个域的适用场景，回答应能区分。
- 询问一个不存在的变量（例如 `AESEVGR`），回答应指出该变量不是标准变量，而不是编造属性。

回答明显偏离时，先检查：指令是否完整粘贴、19 个文件是否全部上传、是否误建为新版项目。

回答语言可能受 Claude 账号个人偏好设置（Settings 中的个人偏好）影响：如个人偏好要求用某种语言作答，用其他语言提问时也可能按该语言回答。

## 团队共享

- 经典版项目仅在 **Team / Enterprise** 版中可在组织内共享：在项目中点击 **Share project**，按邮箱添加成员或共享给整个组织，权限为 **Can view** 或 **Can edit**。组织 Owner 可在组织设置中关闭项目共享。
- 个人版（Free / Pro / Max / Ultra）没有项目共享功能，每位使用者需自行部署。
- 建议只给少数维护者编辑权限；共享前明确禁止输入项目机密、患者信息或未脱敏数据。

## 维护

- 更新前先在另建的测试项目中验证，通过后再替换正式项目中的指令或文件。
- 记录更新日期、维护者、变更摘要和验证结果。

## 使用边界

本项目是 SDTM 查询和解释的辅助工具。正式提交、医学编码、项目级映射和质量控制仍须由负责人员按组织流程确认。

## 官方说明（2026-12-10 查阅）

- What are projects?：https://support.claude.com/en/articles/9517075-what-are-projects
- How can I create and manage projects?：https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects
- RAG for projects：https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects
- Upload files to Claude：https://support.claude.com/en/articles/8241126-upload-files-to-claude
- Control project sharing：https://support.claude.com/en/articles/9927533-control-project-sharing-for-your-organization

平台界面与套餐条件可能变化，请以官方说明为准。

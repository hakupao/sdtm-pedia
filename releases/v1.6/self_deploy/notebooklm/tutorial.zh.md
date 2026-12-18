# Gemini Notebook（原 NotebookLM）部署指南

本指南面向需要在 Gemini Notebook 中自行部署 SDTM Pedia 的管理员。部署方式为：新建一个 notebook，加入 42 个来源文件，并用自定义聊天设置写入指令。

> **平台变更**：NotebookLM 已于 2026-07-16 更名为 **Gemini Notebook**，仍是独立产品；Google 在 Workspace 更新公告中说明，原有的共享 notebook 和链接会自动重定向（2026-12-10 实测：`notebooklm.google.com/notebook/…` 旧链接会跳转到 `notebook.google.com/notebook/…` 的同一 notebook）。部署步骤与 v1.4 基本相同，主要变化是名称，以及免费版即可容纳本包。
>
> **知识库版本**：本包的来源文件随 v1.4 生成，对应 2026-05-22 版知识库，尚未包含 2026-11-28 知识库补修（`kb-2026.11.28`，共修订 194 个文件）。需要最新内容时，请直接查阅 GitHub 上本仓库的 `knowledge_base/`。

## 部署前确认

| 项目 | 说明 |
| --- | --- |
| 账号 | Google 账号即可免费使用；免费版每个 notebook 最多 50 个来源，足以容纳本包。付费档（Plus / Pro / Ultra）放宽来源数和使用额度。 |
| 部署资料 | 本包 `instructions.md`（聊天指令，约 8,100 字符）和 `uploads/` 下的 42 个来源文件，合计约 9.4 MB。`uploads/MANIFEST.md` 是清单，不要上传。 |
| 数据合规 | 确认组织允许在 Gemini Notebook 中使用上述资料，并遵守数据安全要求。 |

## 平台上限与本包

| 平台上限（2026-12-10 查阅） | 本包 |
| --- | --- |
| 每个 notebook 的来源数（不含笔记）：免费 50，Plus 100，Pro 300，Ultra 500 或 600 | 42 个来源 |
| 每个来源不超过 50 万词，本地上传文件不超过 200 MB | 最大来源约 30 万词 |
| 支持 Markdown（`.md`） | 全部为 `.md` |
| 自定义聊天指令的字符上限：官方未说明 | 约 8,100 字符 |

## 部署步骤

1. 打开 Gemini Notebook（https://notebook.google.com/ ），新建 notebook，名称例如 `SDTM Pedia - Internal Reference`。
2. 在左侧点击 **Add sources**（或在新建弹窗中选择 **Upload a source**），上传 `uploads/` 下的 42 个来源文件，不要上传 `MANIFEST.md`。
3. 等待全部来源处理完成，确认来源列表共 42 项。从 v1.4 的 notebook 升级时来源文件无需替换（与 v1.4 逐字节一致）；仅 v1.2 及更早的 notebook 需删除旧来源 `25_td_meta_ti_ts_oi.md`（新文件为 `25_td_meta_ti_ts_oi_di.md`）。
4. 在 **Chat** 面板选择 **Configure Chat**，选择 **Custom**，粘贴 `instructions.md` 的全部内容，按需选择回答长度后保存。
5. 按下方「基础验证」提问，确认回答正常。

## 基础验证

- 询问 AE 域 `AESER` 的含义和 Core 属性，回答应给出来源引用。
- 询问 `LBNRIND` 的受控术语，回答应能给出码表。
- 询问一个不存在的变量（例如 `AESEVGR`），回答应指出该变量不是标准变量，而不是编造属性。

说明：Gemini Notebook 的回答仅依据已加入的来源；对来源范围以外的问题会说明无法回答。官方帮助页另列有可联网搜索等实验性代理操作，其默认开关未说明。

## 团队共享

- 按邮箱共享：为对方设置 **Viewer** 或 **Editor** 权限。个人 Gmail 账号最多可共享给 50 人，不能共享给 Google 群组。
- 公开链接：可将 notebook 设为公开，任何拥有 Google 账号的人登录后凭链接访问。也可使用 **Copy link to chat view** 复制聊天视图链接，但查看者仍可能看到来源。
- 请只给少数维护者 Editor 权限，并明确禁止输入项目机密、患者信息或未脱敏数据。

## 维护

- 更新前先在另建的测试 notebook 中验证，通过后再替换正式 notebook 中的来源或指令。
- 记录更新日期、维护者、变更摘要和验证结果。

## 使用边界

本 notebook 是 SDTM 查询和解释的辅助工具。正式提交、医学编码、项目级映射和质量控制仍须由负责人员按组织流程确认。

## 官方说明（2026-12-10 查阅）

- 更名公告：https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
- Workspace 更新公告（重定向说明）：https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
- 套餐与上限：https://support.google.com/notebooklm/answer/16213268
- 来源：https://support.google.com/gemininotebook/answer/16215270
- 创建与共享 notebook：https://support.google.com/gemininotebook/answer/16206563
- 聊天设置：https://support.google.com/gemininotebook/answer/16179559

平台界面与套餐条件可能变化，请以官方说明为准。

# Gemini Skills 部署指南

本指南面向需要在 Gemini 中自行部署 SDTM Pedia 的管理员。部署方式为 Gemini skill：上传本包中的 `sdtm-pedia` 文件夹（`SKILL.md` 指令 + 4 个参考文件），自建一个 skill。

> **平台变更**：Gemini Gems 已由 skills 取代。个人 Google 账号的 Gems 于 2026-11-17 转为只读，并于 2026-12-17 从 Gemini 应用中移除；Workspace 商业版、企业版和非营利组织账号的 Gems 保留至 2027-03，教育版至 2027-06。v1.4 的 Gem 部署方式不再适用于个人账号，本版改为 skill。Gems 自动转换出的 skill 不作为本项目的试用入口，请按本指南自建。
>
> **知识库版本**：本包的参考文件 `01`–`03` 按 2026-11-28 版知识库（`kb-2026.11.28`）重新生成，已包含 v1.4 之后的全部知识库修订（至 `kb-2026.11.28`，共 194 个文件）。业务场景文件 `04_business_scenarios_and_cross_domain.md` 为人工编写，v1.6 已对照知识库全文修订。

## 部署前确认

| 项目 | 说明 |
| --- | --- |
| 账号 | 已登录 Gemini 网页版（gemini.google.com）的个人 Google 账号，年满 18 岁。官方帮助页未区分免费版与付费版。Workspace 工作 / 学校账号的 skills 官方称「即将开放」。 |
| 部署资料 | 本包 `sdtm-pedia/` 文件夹：`SKILL.md`（含名称、描述和指令）及 4 个 Markdown 参考文件，合计约 2.4 MB。 |
| 数据合规 | 确认组织允许在 Gemini 中使用上述资料，并遵守数据安全要求。 |

## 平台上限与本包

| 平台上限（2026-12-10 查阅） | 本包 |
| --- | --- |
| skill 所有文件合计不超过 100 MB | 约 2.4 MB |
| 文件数不超过 100 个；`SKILL.md` 不超过 10 MB | 5 个文件；`SKILL.md` 约 20 KB |
| `SKILL.md` 须位于文件夹根目录；名称为小写字母、数字和连字符，不超过 64 个字符；描述不超过 1,024 个字符 | 名称 `sdtm-pedia`，与文件夹名一致；描述约 340 个字符 |
| 支持 `.md` | 全部为 `.md` |

## 部署步骤

1. 打开 Gemini 网页版（gemini.google.com），在左侧边栏点击 **Customize**（中文界面为「自定义」），再点击页面顶部的 **Skills**（「技能」）标签。
2. 点击 **Create ▾**（「创建」），选择 **Upload**（「上传」）。
3. 在上传对话框中选择本包 `sdtm-pedia` 文件夹，或进入该文件夹后一次多选全部 5 个文件（`SKILL.md` + 4 个参考文件）。`SKILL.md` 须位于所选内容的根目录，请勿改动文件夹名称和文件名。
4. 名称、描述和指令会从 `SKILL.md` 自动读入，确认名称显示为 `sdtm-pedia`、附件列出 5 个文件后，点击 **Create**（「创建」）。创建后需等待几秒，skill 才会出现在 **Installed**（「已安装」）列表中。
5. 新建对话，输入 `@`（Gemini 已将调用 skill 的 `/` 改为 `@`），例如输入 `@sdtm` 后选择 `sdtm-pedia`，再提问；已安装的 skill 也可能被 Gemini 自动调用。按下方「基础验证」提问，确认回答正常。

## 基础验证

- 询问 AE 域 `AESER` 的含义和 Core 属性，回答应给出依据。
- 询问 `LB`、`MB`、`IS` 三个域的适用场景，回答应能区分。
- 询问一个不存在的变量（例如 `AESEVGR`），回答应指出该变量不是标准变量，而不是编造属性。

说明：本包未内置受控术语的完整取值，涉及具体术语值时，回答会引导到 NCI EVS Browser 查询。自 v1.4 起未在本平台做 17 题回归测试；2026-12-10 用个人账号按本指南部署并做了 4 题冒烟验证（含上述三题和一道 AE 示例题），回答正确，并能引用 `03_domains_examples.md` 中的示例细节。skill 读取参考文件的方式官方未说明，请部署后自行验证。

## 团队共享

- 目前只能在 Gemini 网页版中共享和管理 skill。在 Skills 页面选择该 skill 的共享，按邮箱添加成员，权限为 **Viewer** 或 **Editor**，可设置到期日。
- 共享时会在 Google Drive 中生成该 skill 的副本。官方未说明「任何持链接者可用」的共享方式。
- 挂接了 notebook 的 skill 不能共享；本包不挂接 notebook。
- 请只给少数维护者 Editor 权限，并明确禁止输入项目机密、患者信息或未脱敏数据。

## 维护

- 更新前先用另一个名称（例如 `sdtm-pedia-test`，同时修改文件夹名和 `SKILL.md` 中的 `name`）上传测试 skill，验证通过后再更新正式 skill。
- 记录更新日期、维护者、变更摘要和验证结果。

## 使用边界

本 skill 是 SDTM 查询和解释的辅助工具。正式提交、医学编码、项目级映射和质量控制仍须由负责人员按组织流程确认。

## 官方说明（2026-12-10 查阅）

- Create & manage skills：https://support.google.com/gemini/answer/17094296
- Gems 向 skills 过渡：https://support.google.com/gemini/answer/18560919
- Transfer skills（文件格式与上限）：https://support.google.com/gemini/answer/18977944

平台界面与套餐条件可能变化，请以官方说明为准。

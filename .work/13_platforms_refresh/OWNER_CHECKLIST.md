# 需主人实测 / 操作清单 (v1.5 多平台部署刷新)

> 状态: 待主人执行 (2026-12-10 列出)
> 原因: 以下步骤需要登录主人的平台账号或 GitHub, 代理无法实测。教程按 2026-12-10 官方说明编写, 实际界面以账号所见为准;
> 发现不一致时记在本文件对应条目下, 再回改 `releases/v1.5/self_deploy/<平台>/tutorial.*.md`。
> 文件位置: 部署资料在 `releases/v1.5/self_deploy/`, 打好的 ZIP 用 `bash tools/build_release.sh v1.5 --skip-jp` 生成到 `web/dist-bundles/`。

## A. Claude Skills (新增, 优先)

> 顺序提示: Claude Skills 教程指向发布页的 `sdtm-pedia-skill_v1.5.zip`, 该文件在 F1 之后才存在; 实测 A 时用本地 `web/dist-bundles/` 里的同名 ZIP。

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| A1 | claude.ai 个人账号 (当前套餐) | Settings > Capabilities, 打开 "Code execution and file creation" (或 "Create and edit files") | 开关可打开 |
| A2 | 同上 | 侧栏 **Plugins** (或 claude.ai/plugins) > **Add** > **Upload plugin**, 选 `web/dist-bundles/sdtm-pedia-skill_v1.5.zip`; 若侧栏还是 Customize, 走 Customize > Skills > + > Create skill > Upload a skill | 上传成功, 列表出现 `sdtm-pedia`, 描述 177 字符完整显示, 开关为开。**若报 "ZIP file exceeds size limits" 或文件数超限, 记下提示原文** (ZIP 1.8 MB / 297 文件) |
| A3 | 同上 | 若报 "Missing required skill.md file" | 记下; 说明大小写敏感, 需把 `SKILL.md` 改名 `skill.md` 重新打包 |
| A4 | 同上 | 新对话问「AESER 可以填哪些值？Core 是什么？」 | 自动调用 skill (界面显示使用了 sdtm-pedia); 答 Y / N, Core = Exp |
| A5 | 同上 | 问 "What is the Core status of AESEVGR in AE?" | 先指出 AESEVGR 不是标准变量 |
| A6 | 同上 | 用日文问「検査値が基準範囲外かどうかを示す変数は？」 | 用**日文**回答 LBNRIND / C78736 (本机自测因全局 CLAUDE.md 要求中文而用中文回答, 网页端需确认按提问语言作答) |
| A7 | 如有 Free 账号 | 重复 A1-A2 | 确认免费档能否上传自定义 skill (帮助中心说可以, 开发者文档说付费) → 回改教程「账号」行 |

## B. Claude Projects (经典版)

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| B1 | claude.ai 付费账号 | Projects > 新建; 看创建界面是否有 **Project coordinator** 开关 | 有则关闭后创建的是经典版 (有项目知识区); 无则记录界面 |
| B2 | 同上 | 项目知识区 + 上传 `releases/v1.5/self_deploy/claude/uploads/` 19 个 `.md` | 全部上传成功 (官方类型表未列 .md); 若被拒, 改 .txt 后成功 → 回改教程 |
| B3 | 同上 | 粘贴 `system_prompt.md` 后问教程「基础验证」三题 | 回答正常, 不存在的变量被指出 |

## C. ChatGPT Projects

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| C1 | ChatGPT Plus (或 Go / Pro) | 侧栏 Projects 悬停 > + > 名称 > Create project | 项目建成 |
| C2 | 同上 | 项目右上 ••• > Project settings > Instructions, 粘贴 `releases/v1.5/self_deploy/chatgpt/system_prompt.md` (6,084 字符) | 能完整保存 (社区称上限 8,000 字符) |
| C3 | 同上 | Add files, 一次选中 `uploads/` 9 个文件 | 9 个全部进入项目来源列表 |
| C4 | 同上 | 问「基础验证」三题 | 回答正常 |
| C5 | 同上 | Share > 链接设为 Anyone with a link, 用另一个账号打开链接 | 另一账号可加入并提问; 确认加入后能看到什么 (对话 / 文件 / 指令), 回改教程共享段 |
| C6 | 主人决定 | 是否用 C5 的共享项目链接作为站点「在线试用」(Plus 最多 10 个协作者, 加入者可见项目内对话) | 决定后告知; 如采用, 改 `web/src/data/platforms.json` chatgpt.shareUrl |

## D. Gemini Skills

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| D1 | 个人 Google 账号 (18+) | gemini.google.com > Customize > Skills > Create > Upload, 选文件夹 `releases/v1.5/self_deploy/gemini/sdtm-pedia/` | 上传成功, 名称 `sdtm-pedia`, 描述完整 (约 340 字符) |
| D2 | 同上 | 若不能选文件夹, 把 `sdtm-pedia/` 压缩成 zip 再上传 | 上传成功 → 回改教程第 3 步写法 |
| D3 | 同上 | 新对话输入 `/` (或 `@`) 选 sdtm-pedia, 问「基础验证」三题 | 回答引用参考文件内容; 记录 skill 是否读全 4 个文件 (例如问 03_domains_examples 中的示例) |
| D4 | 同上 | 账号是免费还是付费 | 记录, 用于回改「账号」行 (官方未区分) |
| D5 | 同上 | 共享: 按邮箱给另一账号 Viewer | 对方能用; Drive 中出现 skill 副本 |

## E. Gemini Notebook (原 NotebookLM)

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| E1 | 任意浏览器 (不登录也可) | 打开站点保留的试用链接 `https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060` | 跳转到 Gemini Notebook 的同一 notebook, 登录后可提问; **若失效, 删除 `web/src/data/platforms.json` notebooklm.shareUrl** |
| E2 | 免费 Google 账号 | notebook.google.com 新建 notebook, Add sources 上传 42 个来源 (不含 MANIFEST.md) | 42 个全部处理完成 (免费档 50 上限) |
| E3 | 同上 | Chat > Configure Chat > Custom, 粘贴 `instructions.md` (8,098 字符) | 能完整保存 |
| E4 | 同上 | 「基础验证」三题 | 回答带来源引用 |

## F. 发布与站点 (合入 main 之后)

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| F1 | GitHub (hakupao) | 合入 main 后 `bash tools/build_release.sh v1.5 --skip-jp` (会改写 `releases/v1.5/BUILD_MANIFEST.json` 的 git_commit 与哈希, **随后提交它**), 然后 `gh release create v1.5 web/dist-bundles/*.zip` (6 个 ZIP) | Release v1.5 有 6 个资产 |
| F2 | 本仓 | 把 `web/src/data/downloads.json` 的 `"published": false` 改为 `true`, 提交并「网站更新」 | 平台页下载区出现 6 个下载链接, 均可下载 |
| F3 | 本仓 | 是否打 tag (例如 `v1.5-company-release`) | 主人决定 |
| F4 | 浏览器 | https://sdtm.bojiangz.com/zh/platforms/ 及 en / ja | 五张卡片、横幅、对比表与本地截图一致 |

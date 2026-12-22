# 需主人实测 / 操作清单 (v1.5 多平台部署刷新)

> 状态: 部分已实测 (2026-12-10 协调方用 Chrome 在主人账号代测, 结果见 `TEST_RESULTS_2026-12-10.md`; 教程已按结果回改); A 已失败并撤出 v1.5, 重做搁置 (主人 2026-12-22 决定先不做); C5 / D5 仍待主人 (需第二个账号); E2-E4 的操作路径已由 2026-12-18 的 v1.6 实测走通, 免费档条件未测 (见 E 节补记); F1 / F2 / F4 已于 2026-12-10 完成, F3 见 F 节补记
> 原因: 以下步骤需要登录主人的平台账号或 GitHub, 代理无法实测。教程按 2026-12-10 官方说明编写, 实际界面以账号所见为准;
> 发现不一致时记在本文件对应条目下, 再回改 `releases/v1.5/self_deploy/<平台>/tutorial.*.md`。
> 文件位置: 部署资料在 `releases/v1.5/self_deploy/`, 打好的 ZIP 用 `bash tools/build_release.sh v1.5 --skip-jp` 生成到 `web/dist-bundles/`。

## A. Claude Skills — 已撤出 v1.5 (2026-12-10 主人决定)

> **已实测 2026-12-10 (主人本人)**: claude.ai 上传 `sdtm-pedia-skill_v1.5.zip` 报错「Zip contains too many files (maximum 200)」(本包 297 个文件)。主人决定「这个先不做了」:
> 站点 / 对比页 / 下载区 / 发布文档撤下 Claude Skills; `releases/v1.5/self_deploy/claude_skill/`、`tools/build_claude_skill.py` 保留在仓库但不进发布资产
> (`web/scripts/build-bundles.sh` 默认不打包, `INCLUDE_CLAUDE_SKILL=1` 才打); 原因写入 CHANGELOG 三语。
> **后续方向 (搁置)**: 把知识库合并到 200 个文件以内 (含 SKILL.md) 后重做 A1-A7。**2026-12-22 主人决定先不做** (协调方待办项上的选项回复, 原话记在 `.work/meta/worklog/phase13_platforms_refresh.md`)。以下 A1-A7 保留为重启时的检查项; 浏览器自动化无法操作 claude.ai 设置 / 插件页, 需主人本人做。

> 重做时用 `INCLUDE_CLAUDE_SKILL=1 bash web/scripts/build-bundles.sh v1.5` 在本地 `web/dist-bundles/` 生成 ZIP。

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
| B1 | claude.ai 付费账号 | Projects > 新建; 看创建界面是否有 **Project coordinator** 开关 | **已实测 2026-12-10**: 创建页 (claude.ai/projects/create) 只有名称 + 目标两栏, **无** Project coordinator 开关; 建成后右栏为 Instructions / Context / Memory / Scheduled, 知识区现名 **Context** (Add → Upload from device) → 教程第 1、4 步已改 |
| B2 | 同上 | 项目知识区 + 上传 `releases/v1.5/self_deploy/claude/uploads/` 19 个 `.md` | **已实测 2026-12-10**: 一次选 19 个 .md 全部接受, 显示「Context · 19 files」; .md 可直接上传, 不用改 .txt → 教程上限表已改 |
| B3 | 同上 | 粘贴 `system_prompt.md` 后问教程「基础验证」三题 | **已实测 2026-12-10**: Instructions → Add 粘贴 (10,130 字符) → Save instructions; 日文问三题内容全对 (AESER Exp / C66742 / Y-N; LB/MB/IS 含 CP/MS/BE 边界; AESEVGR 指出不存在)。回答用了中文而非日文, 判为账号个人偏好影响 (同 A6) → 教程加「回答语言受账号个人偏好影响」(Claude Projects + Claude Skills) |

## C. ChatGPT Projects

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| C1 | ChatGPT Plus (或 Go / Pro) | 侧栏 Projects 悬停 > + > 名称 > Create project | **已实测 2026-12-10** (Business/Team 类工作空间账号): 中文界面侧栏「项目」+ → 名称 → 创建项目, 成功 |
| C2 | 同上 | 项目右上 ••• > Project settings > Instructions, 粘贴 `releases/v1.5/self_deploy/chatgpt/system_prompt.md` (6,084 字符) | **已实测 2026-12-10**: 中文界面「项目设置」→「指令」, 6,084 字符完整保存 (重开核对首尾一致); **编辑后才出现「保存」按钮, 需点保存** → 教程第 3 步已改 |
| C3 | 同上 | Add files, 一次选中 `uploads/` 9 个文件 | **已实测 2026-12-10**: 「来源」标签 → 添加来源 → 上传, 一次选 9 个全部进入来源列表 → 教程第 4 步已改 |
| C4 | 同上 | 问「基础验证」三题 | **已实测 2026-12-10**: 三题全对 (AESER Exp / C66742 / Y-N; LB/MB/IS 引 IS Assumption 5/6; AESEVGR 给 AESEV/AETOXGR); 来源以 ChatGPT 引用标签显示文件名 |
| C5 | 同上 | Share > 链接设为 Anyone with a link, 用另一个账号打开链接 | 另一账号可加入并提问; 确认加入后能看到什么 (对话 / 文件 / 指令), 回改教程共享段 (2026-12-10 未测: 无第二个账号) |
| C6 | 主人决定 | 是否用 C5 的共享项目链接作为站点「在线试用」(Plus 最多 10 个协作者, 加入者可见项目内对话) | **已决定 2026-12-10**: 主人决定不用共享链接作在线试用, `shareUrl` 保持 null |

## D. Gemini Skills

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| D1 | 个人 Google 账号 (18+) | gemini.google.com > Customize > Skills > Create > Upload, 选文件夹 `releases/v1.5/self_deploy/gemini/sdtm-pedia/` | **已实测 2026-12-10** (个人账号, Gemini 显示 Pro): 中文界面路径「自定义 → 技能 → 创建 ▾ → 上传」; 对话框可拖放或选择**文件或文件夹** (PDF/CSV/PY/TXT/MD), 要求主文件夹含 SKILL.md、名称 kebab-case。一次多选 5 个文件上传成功 (文件夹方式未测), 名称 / 说明 / 指令自动从 SKILL.md 读入; 点「创建」后需等几秒才出现在「已安装」 → 教程第 1-4 步已改 |
| D2 | 同上 | 若不能选文件夹, 把 `sdtm-pedia/` 压缩成 zip 再上传 | **已实测 2026-12-10**: 不需要 zip, 可直接多选文件 → 教程第 3 步改为「选文件夹或多选 5 个文件」, 删去 zip 写法 |
| D3 | 同上 | 新对话输入 `/` (或 `@`) 选 sdtm-pedia, 问「基础验证」三题 | **已实测 2026-12-10**: 调用方式已从「/」改为「**@**」(输入框提示「/ 现已改为 @」), 输入 @sdtm 选中; 四题全对, AE Example 1 讲出 3 条记录 / AEMODIFY / AEENRF, 说明读到 03_domains_examples.md → 教程第 5 步改为 @, 说明段补冒烟验证结果 |
| D4 | 同上 | 账号是免费还是付费 | **已实测 2026-12-10**: 测试账号为付费 (Pro); 免费账号未测, 「账号」行保持「官方未区分」 |
| D5 | 同上 | 共享: 按邮箱给另一账号 Viewer | 对方能用; Drive 中出现 skill 副本 (2026-12-10 未测: 无第二个账号) |

## E. Gemini Notebook (原 NotebookLM)

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| E1 | 任意浏览器 (不登录也可) | 打开站点保留的试用链接 `https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060` | **已实测 2026-12-10** (主人账号已登录): 旧链接自动跳转到 `https://notebook.google.com/notebook/2cebc5cb-…`, 同一 notebook (SDTM Knowledge Base, 43 个来源) 正常打开 → shareUrl 保留, 教程平台变更段补实测说明; **未登录访客的可见性未测** |
| E2 | 免费 Google 账号 | notebook.google.com 新建 notebook, Add sources 上传 42 个来源 (不含 MANIFEST.md) | 42 个全部处理完成 (免费档 50 上限) (2026-12-10 未测: 上传需系统文件选择框, 自动化无法操作) |
| E3 | 同上 | Chat > Configure Chat > Custom, 粘贴 `instructions.md` (8,098 字符) | 能完整保存 |
| E4 | 同上 | 「基础验证」三题 | 回答带来源引用 |

> **2026-12-22 补记**: E2-E4 的操作路径已由 2026-12-18 的 v1.6 实测走通 (`.work/14_platforms_kb_refresh/evidence/step_09_live.md` "Gemini Notebook" 一节): 新建笔记本, 上传 42 个来源 (拦截原生文件选择框后分两批, 页面显示 42 个来源), 对话设为自定义并填入 v1.6 的 `instructions.md`, 4 题全对且写出来源文件。
> 与本表的差别: 用的是 v1.6 的文件与指令 (8,355 字符; v1.5 为 8,098) 和 v1.6 的 4 道题, 不是「基础验证」三题; 实测记录没有写账号档位, 「免费档 50 上限」这一条件未测。E2-E4 各行原文不改。

## F. 发布与站点 (合入 main 之后)

| # | 账号 | 操作 | 预期 |
|---|---|---|---|
| F1 | GitHub (hakupao) | 合入 main 后 `bash tools/build_release.sh v1.5 --skip-jp` (会改写 `releases/v1.5/BUILD_MANIFEST.json` 的 git_commit 与哈希, **随后提交它**), 然后 `gh release create v1.5 web/dist-bundles/*.zip` (4 个 ZIP; 不含 Claude Skills) | Release v1.5 有 4 个资产 |
| F2 | 本仓 | 把 `web/src/data/downloads.json` 的 `"published": false` 改为 `true`, 提交并「网站更新」 | 平台页下载区出现 4 个下载链接, 均可下载 |
| F3 | 本仓 | 是否打 tag (例如 `v1.5-company-release`) | 主人决定 |
| F4 | 浏览器 | https://sdtm.bojiangz.com/zh/platforms/ 及 en / ja | 四张卡片 (无 Claude Skills)、横幅、对比表正常 |

> **2026-12-22 补记**: F1 / F2 / F4 已于 2026-12-10 完成 (Release v1.5 有 4 个资产; `436ba509` 下载链接上线; 线上核对记在 `.work/meta/worklog/phase13_platforms_refresh.md`)。
> F3: tag `v1.5` 已存在 (指 `7a148406`); `v1.5-company-release` 没有打。平台页现在显示的是 v1.6 的下载链接 (14 旁枝)。

## 2026-12-10 实测留在主人账号里的测试项 (可按需删除)

- ChatGPT: 项目「SDTM Pedia v1.5 test」(9 个文件、1 段对话)
- Gemini: 技能「sdtm-pedia」(已安装)、对话「SDTMIG 基础问答」
- Claude: 项目「SDTM Pedia v1.5 test」(19 个文件、指令、1 段对话)

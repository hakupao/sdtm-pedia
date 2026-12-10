# v1.5 平台实测结果（2026-12-10，bot 用 Chrome 在主人已登录账号代测）

## A. Claude Skills — 未测（受限）
claude.ai 的 Settings / Customize / Plugins 页面对浏览器自动化封禁（Claude in Chrome 明确拒绝），A1–A7 需主人本人操作。

## C. ChatGPT Projects — 通过（C5 未测）
- 账号：主人 ChatGPT 账号（页面提示「工作空间数据不会用于训练模型」，看起来是 Business/Team 类工作空间，不是个人 Plus）
- C1 侧栏「项目」+ → 输入名称 → 创建项目：成功（测试项目「SDTM Pedia v1.5 test」）
- C2 项目 ••• → 项目设置 → 「指令」粘贴 system_prompt.md：6,084 字符完整保存（重开设置核对首尾一致）。注意：界面在编辑后才出现「保存」按钮，需点保存；中文界面名称为「项目设置」「指令」。
- C3 「来源」标签 → 添加来源 → 上传，一次选中 9 个文件：9 个全部进入来源列表
- C4 三题（一条消息问完）：AESER = Serious Event、Exp、C66742（有效值 Y/N）✓；LB/MB/IS 区分清楚并引用 IS Assumption 5/6 ✓；AESEVGR 指出非标准变量、给出 AESEV/AETOXGR 候选 ✓。回答以文件引用标签显示来源文件名（ChatGPT 自带的引用标签，非正文泄露）。
- C5 共享给另一账号：未测（没有第二个账号）；主人已决定不用共享链接作在线试用。

## D. Gemini Skills — 通过（D5 未测）
- 账号：主人个人 Google 账号，Gemini 显示「Pro」
- D1 左栏「自定义」→「技能」标签 →「创建 ▾」→「上传」：对话框写明可「拖放或选择 文件 或 文件夹（PDF、CSV、PY、TXT 和 MD）」，要求主文件夹含 SKILL.md、名称用 kebab-case。我用「文件」一次多选 5 个文件（SKILL.md + 4 个参考文件）上传成功（自动化工具不能选文件夹，文件夹方式未测）；名称自动识别为 sdtm-pedia，说明、指令全部从 SKILL.md 读入，附件面板列出 5 个文件。点「创建」后要等几秒才出现在「已安装 (1)」。
- D3 新对话：「/」已改为「@」（输入框提示「/ 现已改为 @」）→ 输入 @sdtm 选中 sdtm-pedia。四题：AESER Exp、C66742、有效值 Y/N ✓；LB/MB/IS 区分并给出 CP、MS 边界 ✓；AESEVGR 指出非标准变量并给出 AESEV/AETOXGR 与 SUPPAE 路径 ✓；AE Example 1 讲出 3 条记录、AEMODIFY、AEENRF 等细节 ✓（说明读到了 03_domains_examples.md）。
- 教程需改：调用方式写「@」而不是「/」；上传可直接多选文件（不必是文件夹）。
- D5 按邮箱共享：未测（没有第二个账号）。

## B. Claude Projects（经典版）— 通过
- 账号：主人 claude.ai 账号（侧栏显示 Ultra）
- B1 claude.ai/projects/create「Create a personal project」：界面只有名称和目标两栏，没有 Project coordinator 开关；创建后的项目右栏为 Instructions / Context / Memory / Scheduled（项目知识区现在叫「Context」，Add → Upload from device）。
- B2 Context → Add → Upload from device，一次选 19 个 .md：全部接受，显示「Context · 19 files」（.md 可直接上传，不用改 .txt）。
- B3 Instructions → Add，粘贴 system_prompt.md（10,130 字符）→ Save instructions。用日文问三题：AESER Exp、C66742、只填 Y/N ✓；LB/MB/IS 区分并给出 CP、MS、BE 边界 ✓；AESEVGR 指出不存在并给出 AESEV/AETOXGR、SUPPAE ✓。回答用了中文而非日文——原因应是主人账号的个人偏好设置（同 A6 本机自测现象），不是教程问题；教程可加一句「回答语言受账号个人偏好影响」。

## E. Gemini Notebook — E1 通过，E2–E4 未测
- E1 旧链接 https://notebooklm.google.com/notebook/2cebc5cb-… 自动跳转到 https://notebook.google.com/notebook/2cebc5cb-…，同一 notebook（SDTM Knowledge Base，43 个来源）正常打开（主人账号已登录；未登录访客的可见性未测）。
- E2–E4 新建 notebook 上传 42 个来源：上传入口只有「上传文件」按钮，会弹系统文件选择框，浏览器自动化无法操作，未测。为测试建的空 notebook 已删除。

## 测试残留（主人账号里）
- ChatGPT：项目「SDTM Pedia v1.5 test」（含 9 个文件、1 段对话）
- Gemini：技能「sdtm-pedia」（已安装）、对话「SDTMIG 基础问答」
- Claude：项目「SDTM Pedia v1.5 test」（含 19 个文件、指令、1 段对话）

# Google 官方文档复核 (web-fetch 代理报告摘录, 非逐字全文, 2026-12-10)

## Gemini skills
来源: [S1] support.google.com/gemini/answer/17094296 (Create & manage skills); [S2] 18560919 (Gems → skills); [S3] 17102773 (Write effective skills); [S4] 18977944 (Transfer skills)。S1/S3/S4 无日期标签。

- 入口 (S1): 侧栏 "Customize" → 顶部 "Skills" → "Create" → "Create with Gemini" / "Create manually" / "Upload"。
- 上传 (S1): "Select a `SKILL.md` file, or select a folder or `.zip` file that contains a `SKILL.md` file in its main folder."; "Your project must include a `SKILL.md` file located in the root (main) folder."
- 名称: "all lowercase with words separated by a hyphen (such as `my-new-skill`)" (S1); "The name can be 64 characters max." (S4); 描述 "The description can be 1,024 characters max." (S4); 指令正文不得为空 (S4); 重新上传时 "The name of the folder must match the name of the skill." (S2)
- 上限: 合计 "must not exceed 100 MB" (S1); "a `SKILL.md` file over 10 MB, or a skill with over 100 files will fail." (S4); 联网脚本被阻止 (S4); 同时启用上限 "only 100 can be active at a time" (S2); 指令长度上限未说明。
- 类型 (S1): 支持 ".md", ".txt", ".pdf", ".docx", ".csv", ".json" 等; 不支持旧版 Office、压缩包、音视频等。
- 调用 (S1): "In the chat or task thread, enter `/` (or `@`, if you have the updated shortcut), then select the skill."; 启用的 skill 也可被自动使用。
- 分享 (S1): "For now, you can only share and manage access to skills in the Gemini web app at gemini.google.com."; 按邮箱 "Viewer" / "Editor" (可设到期日); "This creates a copy of the skill in Google Drive."; 链接分享未说明; "skills with a notebook attached can't be shared."
- 资格: "Be 18 or over." / "Sign in to the Gemini app." (S1); "available in Gemini chat to individuals over 18 signed in to a personal Google Account. We'll soon expand availability to work and school accounts." (S2); 免费 / 付费区分未说明。
- Gems (S2): "November 17, 2026: Gems transition to skills and become read only." / "December 17, 2026: Gems are removed from Gemini Apps." Workspace 商业 "March 2027", 教育 "June 2027"; "Skills have a 100 MB total size limit for files."
- 参考文件: "A Gemini skill consists of a primary `SKILL.md` instruction file and any optional reference files." / "You can add reference files to skills only by uploading them with your skill."

## Gemini Notebook (原 NotebookLM)
- 改名 (blog.google, Jul 16, 2026): "We're renaming NotebookLM to Gemini Notebook. It's the same standalone product..." 帮助页链接 notebook.google.com。
- 套餐 (notebooklm/answer/16213268): "Sign up at no charge by using your gmail account."; 来源 (不含笔记) 50 / 100 / 300 / 500 / 600 (无订阅 / Plus / Pro / Ultra 20TB / Ultra 30TB; 表格列对应由扁平文本推断); notebook 数 100 / 200 / 500 / 500 / 500。
- 来源 (gemininotebook/answer/16215270): "Each source can contain up to 500,000 words or up to 200MB for uploaded files. You can include up to 50 sources (for Free users)."; 支持 "Markdown (md)"; 入口 "Add sources" / "Upload a source"。
- 分享 (16206563): "You can grant "Viewer" or "Editor" access to another user by adding their email address."; "Personal Gmail accounts can share a notebook with up to 50 users but can't share with Google Groups."; "You can make your notebook public and share a link with anyone with a Google account. To access a shared notebook, you must be signed in to your Google account."; "Copy link to chat view" 但 "viewers may still be able to access sources and artifacts."
- 聊天 (16179559): "In the "Chat" panel, select Configure Chat."; "Default" / "Learning Guide" / "Custom"; "Select a response length."; Custom 字数上限未说明; "Chat responses in Gemini Notebook only use data from your sources."; 实验性代理操作含 "searching the web", 默认开关未说明。
- FAQ (16269187): "The current limit is 500,000 words per source or up to 200MB for local uploads."
- "Gemini Notebook is available in browser to all users above the age of consent".

## 补充复核 (2026-12-10, R1 审阅后)
- 重定向: blog.google 未提; Workspace Updates (https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html): "Automatic redirects will ensure existing shared notebooks and user links continue to work."
- 16213268 表头: "Gemini Notebook without an AI plan" / "in Plus" / "in Pro" / "in Ultra (20 TB Plan)" / "in Ultra (30 TB Plan)"; "All sources except notes": 50 / 100 / 300 / 500 / 600 (按列序对应)。

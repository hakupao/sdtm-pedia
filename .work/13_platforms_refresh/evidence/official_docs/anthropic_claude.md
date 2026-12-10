# Claude 官方文档复核 (web-fetch 代理报告摘录, 非逐字全文, 2026-12-10)

页面 Updated 标签: 12512180 "Updated today"; 12512198 "October 30, 2026"; 9517075 "Updated today"; 9519177 "Updated this week"; 11473015 "October 30, 2026"; 8241126 "Updated yesterday"。
docs.claude.com/.../agent-skills/overview 302 → platform.claude.com/docs/en/agents-and-tools/agent-skills/overview (+ best-practices)。

## A. Skills (claude.ai)
- 套餐 (12512180): "Skills are available for users on Free, Pro, Max, Ultra, Team, and Enterprise plans." platform overview 写 custom skills on "Pro, Max, Ultra, Team, and Enterprise plans" (不含 Free) — 两页冲突。
- 代码执行: "This feature requires code execution to be enabled." 个人档: Settings > Capabilities > "Code execution and file creation" (新布局叫 "Create and edit files")。
- 上传路径 (12512180): "Click "Plugins" in the sidebar, or go to claude.ai/plugins." → "Click "Add," then select "Upload plugin."" 回退: "If you still see Customize in your sidebar, go to Customize > Skills, click the "+" button, click "+ Create skill," then select "Upload a skill.""
- 格式 (12512198): "Package your skill folder as a ZIP file." / "The ZIP should contain the skill folder as its root (not a subfolder)." 示例: my-skill.zip 内含 my-skill/ 文件夹。帮助页写 "skill.md", 错误列表 "Missing required skill.md file."; platform docs 写 SKILL.md; 大小写是否敏感未说明。
- 上限: 帮助页无数字, 只有错误 "ZIP file exceeds size limits."; ZIP 大小 / 文件数 / SKILL.md 大小均未说明。
- frontmatter: 帮助页 name "64 characters maximum", description "200 characters maximum"; platform: name ≤64, "lowercase letters, numbers, and hyphens", 不得含 "anthropic"/"claude", description "Maximum 1,024 characters" — description 上限冲突 (取 200 才两边都满足)。
- 分享: "On Team and Enterprise plans, you can share skills you've created with specific colleagues, groups." (按组仅 Enterprise); Team/Enterprise 可 "Publish to org"; "On all other plans, each person uploads skills to their own account."
- 开关: "Toggle any skill on or off using the switch next to it. Disabled skills won't be available to Claude."
- 移动 / 桌面端: 未说明。Claude Code 同步 skill 需 "Claude Code v2.1.273 or later"。

## B. 渐进加载
- "Level 1: Metadata (always loaded)" ~100 tokens; "Level 2: Instructions (loaded when triggered)" "Under 5k tokens"; "Level 3+: Resources" "As needed"。
- "When a Skill is triggered, Claude uses bash to read SKILL.md from the filesystem." / "Claude accesses these files only when referenced."
- best practices: "Keep the SKILL.md body under 500 lines for optimal performance." / "Keep references one level deep from SKILL.md." / "For reference files longer than 100 lines, include a table of contents at the top." / description "Written in third person"。

## C. Projects
- "Projects are available to all users, including those with free Claude accounts. Free users can create a maximum of five projects."
- 项目文件 (8241126): "File size: 30MB per file."; 数量 "Unlimited, but total content must fit within Claude's context window."; 类型列表 PDF, DOCX, CSV, TXT, HTML, ODT, RTF, EPUB, JSON, XLSX — 未列 .md。
- RAG (11473015): "RAG for projects is available on paid plans (Pro, Max, Ultra, Team, and Enterprise)."; "expand[s] capacity by up to 10x"; "RAG automatically activates when your project approaches or exceeds the context window limits."
- 分享 (经典版, 仅 Team/Enterprise): "Can view" / "Can edit"; "Share project" 按钮, 按邮箱 / 批量 / 全组织。
- 新版 (beta): "rolling out in beta on Pro, Max, and Ultra plans in chat, Cowork, and Claude Code"; "Projects on the new version (beta) can't be shared with other members."; 新版是否没有项目知识: 页面未直说 (线程以 "the project's instructions" 起步, 云端线程带 "its files, repositories, and memory")。
- 选经典版 (9519177): "If you see Project coordinator, turn it off to create a classic project."

## D. 上下文窗口
- 本轮抓取页面均未写 (基线报告引用 8606394: Opus/Sonnet/Haiku 5.5 为 1M tokens, 本轮未复核)。

## 补充复核 (2026-12-10, R1 审阅后)
- 9927533: "This feature is available to Primary Owners and Owners on Team and Enterprise plans." — Organization settings > Data and privacy 可关闭 "Share projects"。
- 12512180: Enterprise "Owners must check that both Code execution and file creation and Skills are enabled."; Team "This feature is enabled by default at the organization level."

# 13 多平台部署刷新 (v1.5) — 复盘

> 状态: 本地分支完成, 待主人实测与合入 (2026-12-10)

## 结果

- `releases/v1.5/`: 五种部署方式 (Claude Projects / Claude Skills 新增 / ChatGPT Projects / Gemini Skills / Gemini Notebook), 15 份三语教程重写;
  四平台知识文件与 v1.4 逐字节一致 (KB 2026-05-22), Claude Skill = `kb-2026.11.28` 原样 296 文件 + SKILL.md。
- 6 个 ZIP (未发布): claude 0.8 / claude_skill 1.8 / sdtm-pedia-skill 1.8 / chatgpt 1.5 / gemini 0.5 / notebooklm 1.6 MiB。
- Claude Skill 在 Claude Code 自测 3/3; 规则 A 15 条 14 CONFIRMED + 1 PARTLY (已修); R1 PASS-WITH-FIXES → R2 PASS。
- 站点: 五张卡片 (KB 版本 + 历史得分 + 试用说明), 对比表 11 行 × 5 列, 量化区加测试时间与平台变更说明, 撤 GPT / Gem 链接, 横幅改写, 下载区待发布提示。

## 保留下来的做法

- 动手前先把会用到的官方事实重新抓一遍, 原文摘录落盘; R1 指出的「无出处」项再定向抓一次, 而不是凭记忆补。
- KB 版本不一致这种跨文件的决定, 先停下来问协调者, 给出默认选项; 得到答复后把版本写进 manifest、教程、站点三层, 并用测试 (schemas.test) 锁住。
- skill 自测放在仓库外的空目录, 并检查工具调用读的是哪些文件, 避免「从仓库 KB 作答」的假通过。
- 改写脚本 (`work/s08_release_docs.py`, `work/s15_r1_fixes.py`) 用「断言原文存在再替换」, 漏改会直接报错。

## 必须补上的缺口

- **时态与日期**: 初稿把明天 (12-11) 的 GPT 退役写成已发生, 并在 10 余处复制; 写到「查阅日之后的日期」一律用「定于 / scheduled」。
- **从旧平台继承的结论**: Gemini「长上下文」是 Gem 全量注入的产物, 换成 skill 后不再有依据, 初稿照搬; 迁移部署方式时要逐条问「这条优势的前提还在吗」。
- **钩子副作用**: OMC 钩子在 shell 当前目录建 `.omc/`, 一度被打进发布 ZIP (failures/step_09_attempt_1.md); 打包脚本已排除, 以后命令一律在仓库根执行。
- **e2e 环境**: 共享 Playwright 缓存缺 headless shell 且被其他工作区加锁, 只能用系统 Chrome 临时配置跑; 建议主人在本机补装 `npx playwright install chromium`。
- **未改的旧文案**: `claude/system_prompt.md` 内「19 compressed files (~190K tokens)」为 v1.4 原文, 与教程的 128 万 tokens 估算不一致; 本次为保持指令不变未动, 重生四平台包时一并修。
- **每包 KB 日期**: 「2026-05-22」取自 v1.4 发布日, R1/R2 只核对了跨文件一致, 未核对真假; Gemini 实为 v1.3 生成 (2026-05-20), 收尾前才发现 (failures/step_16_attempt_1.md)。版本说法要用内容 grep 证明, 不能用发布日期推断。
- **Tier 3 记录**: 子代理 prompt 是事后补写进 subagent_prompts/ 的; 以后派单前先落盘再调用。
- **共享机器副作用**: 按命令行 `pkill` 终止 playwright 安装, 可能波及其他工作区的同名进程; 事后检查未见残留锁。
- **未测项**: claude.ai 上传 skill、Gemini skill 读取参考文件方式、ChatGPT Projects 指令长度、Notebook 旧链接重定向 — 全部在 OWNER_CHECKLIST。

## 关键决策复盘

| 决策 | 理由 | 回看 |
|---|---|---|
| 选项 A: 四包沿用 v1.4, skill 用最新 KB | 重生四包要复活旧脚本 + 规则 A 抽检 + 平台重测, 超出本任务 | 正确; 代价是 v1.5 内两个 KB 版本, 已处处标明; 重生列为后续任务 |
| skill 直接放原样 KB (296 文件) 而非压缩包 | Claude skill 有文件系统与 grep, 按需读取, 无需压缩; 也避免压缩带来的语义损失 | 自测 3/3 证明可行; ZIP 1.8 MiB, 上限未公开需实测 |
| 新增 `claude-skill` 为第 5 个部署目标 (而非 Claude 下的子页) | 部署方式、套餐、共享、KB 版本都不同, 对比表需要独立一列 | 导致测试与组件多处从 4 改 5, 已用 `platform-names.ts` 收拢名称 |
| 下载区改为待发布提示 (`downloads.json` `published: false`) | 不能推送 / 建 Release, v1.5 链接会 404 | 主人建 Release 后改一个布尔值即可 |
| 保留 Gemini Notebook 旧试用链接 | 官方 Workspace 公告称旧链接自动重定向 | 需主人点一次确认 (E1) |

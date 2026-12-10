# 13 多平台部署刷新 (v1.5) — 复盘

> 状态: **已完成** (2026-12-10) — 合入 main, GitHub Release v1.5 已发布, 站点下载区已上线

## 结果

- 部署方式定为四种: Claude Projects / ChatGPT Projects / Gemini Skills / Gemini Notebook; 12 份三语教程 (每平台 en / zh / ja) 重写并按主人账号实测回改。
  Claude Skills 做完后在 claude.ai 上传失败 (skill ZIP 上限 200 文件, 本包 297), 主人决定撤出 v1.5, `claude_skill/` 与 `tools/build_claude_skill.py` 保留不发布。
- `releases/v1.5/`: 四平台知识文件与 v1.4 逐字节一致 (Claude / ChatGPT / Notebook 为 KB 2026-05-22, Gemini 为 v1.3 生成的 2026-05-20); 各处写明版本。
- Release v1.5 (标签 `v1.5` → `7a148406`, 2026-12-10T11:03Z): 4 个 ZIP — claude 0.80 / chatgpt 1.55 / gemini 0.53 / notebooklm 1.63 MB。未设为 Latest。
- 站点: 平台页四张卡片 + 对比表 + 4 个 v1.5 下载链接 (`436ba509`), en / zh / ja 线上已核对; 撤 GPT / Gem 试用链接; Notebook 旧链接经实测自动跳转, 保留。
- 审阅链: 规则 A 15 条 14 CONFIRMED + 1 PARTLY (已修); R1 critic PASS-WITH-FIXES → R2 verifier PASS; 协调方代测 B / C1-C4 / D1-D4 / E1 通过。
- 测试 (rebase 后终态): build 49 页; vitest 65/65; e2e 31/31 (系统 Chrome 临时配置); check_links live docs 42。

## 保留下来的做法

- 动手前把会用到的官方事实重新抓一遍, 原文摘录落盘 (`evidence/official_docs/`); R1 指出的「无出处」项再定向抓一次, 不凭记忆补。
- 跨文件的版本决定 (四包沿用 v1.4 还是重生) 先停下来问协调者并给出默认选项; 答复后把版本写进 manifest、教程、站点三层, 并用测试 (schemas.test) 锁住。
- skill 自测放在仓库外的空目录, 并检查工具调用读的是哪些文件, 避免「从仓库 KB 作答」的假通过。
- 改写脚本 (`work/s08_release_docs.py`, `work/s15_r1_fixes.py`) 用「断言原文存在再替换」, 漏改直接报错。
- 主人账号实测结果单独成文 (`TEST_RESULTS_2026-12-10.md`), 教程只按「实际观察到的」回改 (`/`→`@`、多选文件、Save 按钮、Context 面板), 未测项在 OWNER_CHECKLIST 写明原因。
- 撤下 Claude Skills 时只停发布、不删产物: 打包脚本加开关 (`INCLUDE_CLAUDE_SKILL=1`), manifest 记 `unpublished`, 以后 KB 合并到 ≤200 文件可直接接上。
- 下载区用 `downloads.json` `published` 一个布尔值控制, Release 建好前显示待发布提示, 避免上线 404 链接。

## 必须补上的缺口

- **平台上限要先实测再打包**: Claude Skills 走完构建、自测、三语教程、站点第 5 列、两轮审阅后, 才在 claude.ai 上传时撞上「最多 200 个文件」, 整条线撤回 (站点 52→49 页, 多处 5 改 4)。
  官方文档没写这个上限, 本机 Claude Code 自测也测不到。以后新增部署目标: **第一步用最小真实包在目标平台上传一次**, 记录文件数 / 大小 / 格式上限, 再决定打包形态; 「上限未公开」不能当作「没有上限」。
- **共享 Playwright 缓存不完整, e2e 只能用系统 Chrome**: 项目锁的 Playwright 需要 chromium-headless-shell 1217, 共享缓存 `~/Library/Caches/ms-playwright/` 只有 1223 系列, 且安装时被其他工作区加锁;
  本阶段每轮 e2e 都靠系统 Chrome 临时配置跑 (配置未提交), 不可复现。需要主人在本机按项目版本补装 (`cd web && npx playwright install chromium`), 或在 e2e 配置里正式支持 `channel: 'chrome'`, 并把跑法写进 `web/` 的说明。
- **时态与日期**: 初稿把 12-11 的 GPT 退役写成已发生, 并复制到 10 余处; 查阅日之后的日期一律用「定于 / scheduled」。
- **从旧平台继承的结论**: Gemini「长上下文」是 Gem 全量注入的产物, 换成 skill 后不再成立, 初稿照搬; 迁移部署方式时逐条问「这条优势的前提还在吗」。
- **每包 KB 日期**: 「2026-05-22」取自 v1.4 发布日, R1/R2 只查了跨文件一致, 没查真假; Gemini 实为 2026-05-20 (failures/step_16_attempt_1.md)。版本说法要用内容 grep 证明, 不能从发布日期推断。
- **钩子副作用**: OMC 钩子在 shell 当前目录建 `.omc/`, 一度被打进发布 ZIP (failures/step_09_attempt_1.md); 打包脚本已排除, 命令一律在仓库根执行。
- **未改的旧文案**: `claude/system_prompt.md` 的「19 compressed files (~190K tokens)」为 v1.4 原文, 与教程估算不一致; 重生四平台包时一并修。
- **Tier 3 记录**: 子代理 prompt 是事后补写进 `subagent_prompts/` 的; 以后派单前先落盘再调用。
- **共享机器副作用**: 按命令行 `pkill` 终止 playwright 安装可能波及其他工作区的同名进程; 以后按 PID 终止。
- **仍未测**: C5 / D5 (需第二个账号)、E2-E4 (需系统文件选择框)、Notebook 链接对未登录访客的可见性; claude.ai Settings 页对浏览器自动化封禁, Claude 相关上传只能主人本人测。

## 关键决策复盘

| 决策 | 理由 | 回看 |
|---|---|---|
| 主人: 全面更新多平台部署 (解冻) | GPT 退役、Gem 由 skills 取代、NotebookLM 更名, 原教程失效 | 正确; 四种部署均按现行界面实测回改 |
| 选项 A: 四包沿用 v1.4 文件, 不重生 | 重生要复活旧脚本 + 规则 A 抽检 + 平台重测, 超出本任务 | 正确; 代价是包内 KB 落后于 `kb-2026.11.28`, 已标明, 重生列为后续任务 |
| Claude Skills 放原样 KB (296 文件) 而非压缩包 | skill 有文件系统可按需读取, 避免压缩损失; 本机自测 3/3 | **错在顺序**: 没先在 claude.ai 验证文件数上限, 297 > 200 导致撤回。若先实测, 会直接选择合并文件或不做 |
| 主人: Claude Skills 撤出 v1.5, 产物保留 | 上传失败, 合并 KB 到 ≤200 文件是另一份工作 | 正确; 撤回只改站点与文档, 未删产物, 以后可接上 |
| 主人: GPT → ChatGPT plugin 另做 | 不同产品形态, 不该塞进教程刷新 | 正确; v1.5 只做 ChatGPT Projects |
| 主人: Gemini 自动转换出的 skill 不保留 | 自动转换产物不受控, 改用本仓 skill 文件夹 | 正确; D3 实测四题全对 |
| 主人: 不用 ChatGPT 共享项目链接作在线试用 (C6) | 加入者可见项目内对话, 有隐私面 | 正确; `shareUrl` 保持 null |
| Release v1.5 只发 4 个 ZIP, 未设 Latest | Latest 留给 KB 标签 `kb-2026.11.28` | 合理; 站点链接按标签直链, 不依赖 Latest |

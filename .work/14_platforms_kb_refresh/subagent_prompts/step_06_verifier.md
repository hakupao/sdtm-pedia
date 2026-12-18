# S6 规则 A 抽检 — 独立 verifier 派单 (oh-my-claudecode:verifier)

你是独立审阅者 (规则 D: 写作方另有其人, 你不改任何文件, 只输出结论)。仓库根: /Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard (git worktree, 只读操作)。

## 背景
`releases/v1.6/self_deploy/` 下四个平台的上传文件由历史合并脚本在知识库 `knowledge_base/` (= git 标签 `kb-2026.11.28`) 上重新生成; 上一版 `releases/v1.5/self_deploy/` 用的是 v1.4 标签时的知识库。
平台文件目录: Claude `claude/uploads/`、ChatGPT `chatgpt/uploads/`、Gemini `gemini/sdtm-pedia/`、Gemini Notebook `notebooklm/uploads/`。
ChatGPT / Gemini 01-03 / Notebook 的文件是 KB 原文按 `<!-- source: ... -->` 或 `## Source: \`...\`` 分段拼接; Claude 的 04 (变量索引) / 05 (spec 表, Notes 列只保留结构化信号) / 06 (assumptions 压缩) / 07 (例子目录) 是有损压缩, 09/10 是例子数据表抽取, 02/03 是原文。

## 任务
逐条核对 `.work/14_platforms_kb_refresh/evidence/step_06_samples.md` 中的 24 条样本 (CH1-6, GE1-6, NO1-6, CL1-6)。每条:
1. 用 `git diff v1.4 kb-2026.11.28 -- <KB 文件>` 看完整改动 (样本里的文本可能截断)。
2. 在列出的平台文件里定位对应段落 (`releases/v1.6/...`), 判定:
   - 原文类: 新文本逐字出现; 旧文本 (被删/被改部分) 不再出现在该 KB 文件对应的段落里。
   - 有损类 (Claude 04/05/06/07): 新文本的信息被正确压缩或按该文件规则合理省略 (说明省略依据, 如 Notes 列只保留 §引用/Ex:/Vals: 等); 不得残留与新 KB 矛盾的旧信息。
   - 必要时对照 `releases/v1.5/...` 同名文件确认旧版确实是旧文本 (证明这条确实被更新了)。
3. GE6: 手写文件 `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` 的 §1.24b, 与当前 `knowledge_base/domains/PC/examples.md` §6.3.5.9.3 (Method A-D, IDVAR 对) 核对事实是否一致。
另外独立抽查 2 处你自选的位置 (不在清单里), 说明怎么选的。

## 输出
写入 `.work/14_platforms_kb_refresh/evidence/step_06_audit.md` (中文), 包含: 每条一行表格 (样本 ID | 平台文件 | 判定 CONFIRMED / PARTLY / FAIL | 证据: 平台文件行号 + 简述); 自选 2 处; 总结 (CONFIRMED 数 / 24)。
不要修改除该文件以外的任何文件。判定要基于你实际读到的文件内容, 附可复跑的命令 (grep -n / sed -n)。

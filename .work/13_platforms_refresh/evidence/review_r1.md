# R1 审阅 (oh-my-claudecode:critic, 2026-12-10) 与修复记录

结论: **PASS-WITH-FIXES** (0 BLOCKER / 4 MAJOR / 8 MINOR)。已核实无误项: 四包上传文件逐字节一致; skill kb/ 与 kb-2026.11.28 一致 (296);
v1.4 未改; 无 GPT/Gem 试用链接; 旧分数均标日期与旧部署名; skill 数字 (177 字符 / 56 行 / 297 文件) 与 zip 计数吻合; 194 = `git diff --name-only v1.4-company-release kb-2026.11.28 -- knowledge_base | wc -l`。

| # | 问题 | 处理 (work/s15_r1_fixes.py) |
|---|---|---|
| M1 | 12-11 GPT 退役 / 12-17 Gems 移除写成已发生, 三语不一 | 全部改为「定于 / scheduled / 予定」, Gems 写「11-17 起只读、12-17 移除」; 补 FedRAMP (规则 A #7) |
| M2 | Gemini「长上下文」是 Gem 全量注入时期的优势 | 对比表 / 卡片 / USER_GUIDE / PLATFORM_COMPARISON 标「Gem 时期, skill 未验证」 |
| M3 | 无出处事实 | 重定向改引 Workspace Updates (补充复核); Owner 关闭共享补 9927533 链接; skill 代码执行改「组织 Owner (Team 默认开启)」; ChatGPT「按姓名邀请」限企业档, 删「加入者计入人数」; 删第三方 10,000 字符; Notebook 档位表头已复核 |
| M4 | docs/REFERENCE{,_CN}.md 仍有 GPT/Gem 链接; README 冻结说法 | 删两条链接, 改写为 v1.5 五种方式; README{,_CN} 同步 |
| m1 | SKILL.md「terminology files exceed 1 MB」不实 (最大 417 KB) | 改「several hundred KB」, 重建 skill 与 ZIP (只改此句, 未重跑自测) |
| m2 | Claude 128 万 tokens 未标估算 | 标「估算 / estimated / 推計」; system_prompt 内「~190K」为 v1.4 原文, 未改 (记入 retro) |
| m3 | MB 口径混用 | 统一按 MiB: ChatGPT 最大文件 4.0, skill 解压 9.5, claude_skill 包 1.8 |
| m4 | Gemini「仅邮箱」说死 | 改「按邮箱; 链接共享未说明」 |
| m5 | claude.ai 自动调用写成定论 | 改「按官方说明」, 加「仅 Claude Code 实测」与 skill.md 大小写排查 |
| m6 | Notebook 升级提示误导 | 改为仅 v1.2 及更早需删旧来源 |
| m7 | best-at 无测试日期 | 标签加「据 2026-04 测试」 |
| m8 | 文风 | 横幅改「2026-12-10 起更新多平台部署方式」; 「自 v1.4 起」; ja「質問に SDTM と明記」「基本確認を済ませた」「必要なプラン」 |

规则 A 抽检 #11 (Workspace 账号类型) 一并补「企业版、非营利组织」。
修复后: vitest 65/65; build 52 页; e2e 31/31 (系统 Chrome, 见 step_11); check_links live docs 42 (= 基线)。

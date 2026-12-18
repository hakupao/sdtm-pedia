# Worklog — 14 四平台包按当前 KB 重生 (v1.6 候选)

> 入口: `.work/14_platforms_kb_refresh/{PLAN,RETROSPECTIVE,TEST_PLAN}.md`; 状态见 `_progress.json`。

## 2026-12-18 — v1.6 候选包完成 (待协调方实测)

- 来源: 协调方派单 (13 阶段后续项「按当前 KB 重生四平台包」)。分支 `hakupao/regen-platform-bundles-kb`, 只做了本地提交。
- 方法:
  - 在仓库外沙箱跑 `archive/ai_platforms/*` 的原脚本。补丁只打在沙箱副本上, 共 5 类, 见 `work/patch_scripts.py`。
  - 先用 v1.4 KB 复现 v1.4 产物: ChatGPT 9/9 逐字节一致, 其余平台差异都能解释。
- 结果 (`releases/v1.6/`):
  - Claude: 19 个文件, 约 134 万 tokens。
  - ChatGPT: 9 个文件, 9.5 MB。
  - Gemini: 5 个文件 (含 SKILL.md)。
  - Notebook: 42 个来源。
  - 四个平台都没超上限; Claude 的 Context 能否装下待网页实测。
- 核对:
  - 原样合并的 809 段与 KB 全部一致。
  - 抓到 5 处静默丢失并修复: 中英骨架、Notes 列、H3 Example、CT 计数等。
  - 规则 A 抽检 24 条: 23 条 CONFIRMED; GE6 (手写 Gemini 04) PARTLY。04 修了 3 处, 其余早期错误交主人。
- 网站: 平台页的版本和数字改为 v1.6, 下载链接仍为 v1.5。build 49 页, vitest 65/65, e2e 31/31; check_links 的 live docs 为 42 (等于基线)。
- 提交:
  - `90823b70` 四包重生
  - `65a0a770` 文档
  - `77e4db99` 网站
  - `c7d80ced` Gemini 04 三处修正 + CHANGELOG / 已知局限
  - `3d4d949d` 抽检、实测清单、RETRO、索引
  - 随后一次小提交: 修正 TEST_PLAN Q4、体积单位、Rule B 追记, 并新增 REPORT.md
- 需主人决定: 见 `RETROSPECTIVE.md` §4。

# 14 交付报告 — 四平台包按 kb-2026.11.28 重生 (v1.6 候选)

> task_61a699b06cc2 / ctx_9ca86f1b1b5d · 2026-12-18
> 仓库 `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard`, 分支 `hakupao/regen-platform-bundles-kb`

本次只做了本地提交。没有 push, 没有打 tag, 没有建 Release, 没有部署; `knowledge_base/` 和 kb-* 标签都没动。

## 1. 提交 (基于 745264be)

| commit | 内容 |
|---|---|
| `90823b70` | 四平台上传文件按 kb-2026.11.28 重生, 产出 `releases/v1.6/` |
| `65a0a770` | v1.6 文档: KB 版本、体积、CHANGELOG 三语、教程、指令里的来源指针 |
| `77e4db99` | 网站: 平台页的版本和数字改为 v1.6, 下载链接仍为 v1.5; e2e 断言同步 (**合入时机待主人定**) |
| `c7d80ced` | Gemini 手写 04 三处修正; CHANGELOG、已知局限、平台对比三语同步 |
| `3d4d949d` + 末次小提交 | 抽检证据、TEST_PLAN、RETROSPECTIVE、worklog / PROGRESS / MANIFEST / AGENT_GUIDE / CLAUDE.md 索引 |

## 2. 四个包

上传目录的根是 `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard/releases/v1.6/self_deploy/`。

| 平台 | 上传目录 | 文件数 | 大小 | 相对 v1.5 改动 | ZIP (`web/dist-bundles/`, gitignored) |
|---|---|---|---|---|---|
| Claude Projects | `claude/uploads/` + `claude/system_prompt.md` | 19 | 4,954,334 B (4.72 MiB), 约 134 万 tokens (+3.4%) | 8/19 | `claude_bundle_v1.6.zip` 830,870 B, 23 个文件 |
| ChatGPT Projects | `chatgpt/uploads/` + `chatgpt/system_prompt.md` | 9 | 9,968,227 B (9.51 MiB); 单文件最大约 105 万 tokens | 6/9 | `chatgpt_bundle_v1.6.zip` 1,590,843 B, 13 个文件 |
| Gemini Skills | `gemini/sdtm-pedia/` (SKILL.md + 01–04) | 5 | 2,554,851 B (2.44 MiB), 约 73 万 tokens | 5/5 (SKILL.md 加 01–04) | `gemini_bundle_v1.6.zip` 576,056 B, 8 个文件 |
| Gemini Notebook | `notebooklm/uploads/` (01–42, 加 MANIFEST.md) + `notebooklm/instructions.md` | 42 来源 | 10,025,107 B (9.56 MiB); 单来源最大 30.2 万词 | 33/42 | `notebooklm_bundle_v1.6.zip` 1,679,732 B, 47 个文件 |

平台上限:
- ChatGPT (≤25 文件, 单文件 ≤2M tokens)、Gemini (≤100 文件)、Notebook (≤50 来源, ≤50 万词/来源): 都在上限内。
- Claude Context 能否装下, 需要网页实测。装不下时的备选: 删 `13a`、`13c` 两个长尾术语文件 (约 0.18M tokens)。

## 3. 核对与抽检结论

- **复现**: 先用 v1.4 KB 重跑历史脚本, ChatGPT 9/9 逐字节一致, 其余平台的差异都能解释 (`evidence/step_00_baseline.md`)。
- **全量**:
  - 原样合并的 809 段与 KB 全部一致。
  - Claude 压缩文件中各域的变量数、assumption 数、Example 数都对得上 KB。
  - 抓到 5 处「脚本不报错但丢内容」, 用沙箱补丁修了 (`evidence/step_02_integrity.md`)。
  - 修好之后: Claude 例子文件补回了 RELREC / RS 示例表, MB / PC 例子带上了标题。
- **规则 A 抽检** (N=24, 每平台 6 条, 种子 20261218, 独立 verifier): **结论 PARTLY, 23/24 CONFIRMED**。
  - 脚本生成的 23 条全部一致。
  - GE6 (Gemini 手写 04 §1.24b) 改了 3 处: 1 处是这次补修弄失效的来源指针, 另外 2 处是早期错误。
  - 3 处改动由另一个独立 critic 复核, 全部 CORRECT。
  - 04 里还有 v1.5 就存在的错误, 没有修, 交主人决定。
  - 详见 `evidence/step_06_audit.md`、`failures/step_06_attempt_{1,2}.md`。
- **网站**: build 49 页 (页数不变), vitest 65/65, e2e 31/31 (用系统 Chrome), check_links 的 live docs 为 42 (等于基线)。
  - 下载链接和下载 JSON 仍为 v1.5, 站上没有指向 v1.6 ZIP 的链接。
  - 文案里没有出现禁用域名。

## 4. 实测清单

完整内容见 `.work/14_platforms_kb_refresh/TEST_PLAN.md`, 每题附期望答案、KB 出处和 v1.6 命中的文件名。

1. **Q2 (主判据)**: PP Example 1 中第 1 天原药的 TMAX 和 CMAX。
   - 期望 1.87 h、44.5 ug/L, PPRFTDTC 2001-02-01T08:00。来源 `domains/PP/examples.md` L5–20。
   - v1.5 会答 0.65 h / 6.92 ng/mL。
2. **Q1**: Findings 类中 --LLOQ 的类型和 Role (Num, Variable Qualifier)。--EXCLFL 的标签、类型、Role 和限制 (Exclude from Statistics, Char, Record Qualifier, Not in human clinical trials)。来源 `model/02_observation_classes.md` L259/L262。
3. **Q3**: SDTM v2.0 为什么不给表编号 (每节最多 1 张表)? 版本历史移到了哪一节 (Section 7)? 来源 `model/01_concepts_and_terms.md` L48/L51。
4. **Q4 (测 Gemini)**: PC/PP Method D 中 RELID 1 有几行。
   - 期望 19 行 (12 + 7)。来源 `domains/PC/examples.md` L146。
   - v1.5 的 Gemini 04 写的是相乘。

Q1 和 Q3 是公开内容, 模型凭训练知识也可能答对。每题都应要求模型写出来源文件名或引用原表行。

## 5. 需主人决定

1. v1.6 是否发布, 何时打 tag 和建 Release。
   - 网站提交 `77e4db99` 应与 v1.6 发布同时合入, 并在那时把下载链接切到 v1.6。
   - 发布前要在干净的提交上重建 ZIP 和 `releases/v1.6/BUILD_MANIFEST.json` (现在的哈希是在未提交的工作区上生成的)。
2. Gemini 04 是否做全文专项修订。以下错误都是 v1.5 就有的:
   - 7 处 Core / 变量名错误 (AEBODSYS、RFXSTDTC、RFICDTC、RFPENDTC 的 Core 写成 Perm; AESOCD、AELAT、VSMETHOD 在 KB 中不存在);
   - §1.24b 另有 3 处表述错误、1 处说过头;
   - BE 写成了 "Bulk Events"。
3. Claude Context 实测是否超限; 超限时是否删 13a/13c。
4. ChatGPT 历史 validator V5 的内部预算有 3 个文件超出 (01/03/05)。这是脚本自设的预算, 不是平台上限; 是否调整预算。
5. KB 补修删了 PP 的「Method label mapping」表 (PDF 里没有)。指令里仍保留这个映射, 示例在 PC §6.3.5.9.3。是否接受。
6. 本机 Playwright 缺 chromium 1217, e2e 靠临时配置借用系统 Chrome。是否安装。

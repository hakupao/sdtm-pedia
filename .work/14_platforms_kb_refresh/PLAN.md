# 14 四平台包按当前 KB 重生 (v1.6 候选) — PLAN

> 状态: **已完成 (待协调方实测)** (2026-12-18)
> Tier: 2 (约 9 step, 1 天内)
> 分支: `hakupao/regen-platform-bundles-kb` (只本地提交; 不 push / 不打 tag / 不建 Release / 不部署; 不改 `knowledge_base/` 与 kb-* 标签)
> 依据: 协调方派单 2026-12-18; 13 阶段后续项「按当前 KB 重生四平台包」(`.work/13_platforms_refresh/RETROSPECTIVE.md`)

## 0. 范围

- 输入: `knowledge_base/` @ `kb-2026.11.28` (= HEAD, 296 文件)。相对 v1.4 (KB 2026-05-22) 改 194 文件, 均在 chapters / model / VARIABLE_INDEX / domains; terminology / ROUTING / INDEX 未改。
- 产出: `releases/v1.6/` (由 v1.5 复制; 四平台上传文件重生, 指令/教程/顶层文档改版本与数字)。`releases/v1.5/` 已发布, 不动。
- 站点: 下载链接保持 v1.5。站点内容切到 v1.6 单独成一个提交, 合入时机由主人定 (见 §5)。
- 不做: Claude Skills (≤200 文件合并另做); GPT → plugin; 平台网页实测 (协调方用 Chrome 做)。

## 1. 方法: 沙箱重跑历史脚本

`work/sandbox.sh <ref> <dir>`: 把 `<ref>` 的 `knowledge_base/` 和 `archive/ai_platforms/*/` 下的历史脚本按原目录层级放进仓库外的临时目录, 脚本内容不改。
`work/regen.sh <dir>`: 在沙箱内按 v1.4 的参数跑全部脚本。补丁只打在沙箱副本上, 由 `work/patch_scripts.py` 先断言原文再替换, 共 5 类 (DI 段; VARIABLE_INDEX 中英骨架兼容; Notes 列阈值 66000→70000; H3 Example 回退; CT 计数改实数), 理由见 `RETROSPECTIVE.md`。

**先证可复现 (S0 已做)**: 用 v1.4 标签的 KB 重跑, 与 `releases/v1.4/` 比对 (`evidence/step_00_baseline.md`):
ChatGPT 9/9 字节一致; NotebookLM 41/42 一致 (42 号仅 chars 计数差 9, 见证据); Gemini 01-03 仅生成时间与 v1.4 追加的 PP 表差异; Claude 18 个脚本产物仅首行生成注释不同, 00 = `ROUTING.md` 原样。

**冻结项** (不随新 KB 重算, 保持 v1.4 口径, 指令里的分层数字才继续成立):
Claude 的高频域清单 `D1_domain_list.md`、码表分层清单 `F1/G1/V6.1`; ChatGPT 的 `HIGH_FREQ_CORE_HINTS`; NotebookLM `bucket_config.json`。
**手写项**: Gemini `04_business_scenarios_and_cross_domain.md` 不是脚本产物, 不能重生; 对照 194 处补修逐条查是否有失效表述 (S3)。

## 2. 步骤

| # | 步骤 | 产物 | 审 |
|---|---|---|---|
| S0 | 定向 + 沙箱 + v1.4 基线复现 | `work/sandbox.sh`, `evidence/step_00_baseline.md` | advisor |
| S1 | `work/regen.sh` 在 kb-2026.11.28 上重生四平台 | 临时目录产物 | — |
| S2 | 防静默丢失: 逐域比对新旧产物的条目数 (assumption 顶层条数 / Example 数 / 变量数 / Related Domains); 原样合并文件逐段与 KB 全量比对 | `evidence/step_02_integrity.md` | 脚本 |
| S3 | Gemini 04 手写文件对照补修检查 | `evidence/step_03_gemini04.md` | — |
| S4 | 组装 `releases/v1.6/`, 平台上限检查, 跑历史校验脚本 | `releases/v1.6/`, `evidence/step_04_limits.md` | — |
| S5 | 文档: KB_VERSIONS / CHANGELOG / 教程 / 顶层文档 / 指令里的数字 | `releases/v1.6/**` | S6 |
| S6 | 规则 A 抽检 (§3), 独立 verifier | `evidence/step_06_audit.md` | verifier |
| S7 | 打包 + BUILD_MANIFEST; 站点改 v1.6 (单独提交); build / vitest / e2e / check_links | `evidence/step_07_tests.md` | — |
| S8 | 实测清单与问题; RETROSPECTIVE; worklog / PROGRESS; 提交 | `TEST_PLAN.md`, `RETROSPECTIVE.md` | — |

## 3. 规则 A 抽检

合并 (含 Claude 有损压缩 04/06/07/12/13) 属高压缩/改写步骤。

- **全量 (非抽样)**: 原样合并的文件 (ChatGPT 9、Gemini 01-03、NotebookLM 01-41 的 KB 段、Claude 00/02/03/05/09/10 的 KB 段), 每个 `<!-- source: -->` 段与 `kb-2026.11.28` 的对应文件比对; 结果进 `evidence/step_02_integrity.md`。
- **抽样**: N = 每平台 6 条, 共 24 条。种子固定 (`work/sample_audit.py --seed 20261218`) 从 v1.4→kb-2026.11.28 的 KB diff 块抽取; Claude 6 条中至少 3 条落在有损/抽取文件 (04/05/06/07), Gemini 6 条中 1 条为 04 手写文件的事实核对。
  每条由独立 verifier (`oh-my-claudecode:verifier`, 与写作方不同) 判定: 新文本在平台包中出现 (或被正确压缩), 旧文本不再出现。
- 判定: 24/24 CONFIRMED 才算 PASS; 任一 FAIL 归档 `failures/step_06_attempt_N.md` 后修复重抽。
- **执行偏差 (2026-12-18)**: 结果 23/24, 只有 GE6 (手写 04) PARTLY。没有整体重抽, 因为另外 23 条所在的脚本产物在抽检后没再改过。
  GE6 修了 3 行后由独立 critic 复核; 04 中其余早期错误交主人。S6 终判记 PARTLY, 见 `failures/step_06_attempt_{1,2}.md`。

## 4. 平台上限 (沿用 13 阶段 2026-12-10 官方复核)

ChatGPT Projects: Go/Plus 25 文件, 单文本文件 2M tokens · Gemini skill: ≤100 文件、合计 100 MB · Claude Projects: 30 MB/文件, 须装进 Context (付费档 RAG) · Gemini Notebook: 免费 50 来源, 500K 词/来源。
超限须说明并给方案。Claude Context 占用率本地无法测, 报 token 增量, 交协调方实测。

## 5. 需主人决定

见 `RETROSPECTIVE.md` 末节与最终报告 (站点切 v1.6 的合入时机、v1.6 是否发布等)。

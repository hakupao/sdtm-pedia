# 14 四平台包按当前 KB 重生 (v1.6) — PLAN

> 状态: **已完成, v1.6 已发布并上线** (2026-12-18): 四平台实测 16/16; Claude 09 已修; 发布记录 `evidence/step_15_release.md`
> Tier: 2 (约 9 step, 1 天内)
> 分支: `hakupao/regen-platform-bundles-kb` (第一至三轮只本地提交; 第四轮经主人授权合入 main、打 v1.6、建 Release、上线; 始终不改 `knowledge_base/` 与 kb-* 标签)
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

## 6. 第二轮: 协调方裁定 (bot 受托代裁, 2026-12-18)

> 下列裁定由协调方依主人授权作出, 记为「bot 受托代裁」, 不是主人逐条裁定。来源: 派单 task_d8bc415761d9。
> 边界不变: 只做本地提交; 不 push / 不打 tag / 不建 Release / 不部署。

| # | 裁定 | 执行 | 证据 |
|---|---|---|---|
| 1 | Gemini 04 做全文专项修订: 修掉 REPORT §5 第 2 条列出的全部 v1.5 遗留错误, 并把全文对 KB 再过一遍, 找同类错误 (Core、变量是否存在、域名全称、计数)。修完由独立 verifier (不同 subagent_type) 逐处复核, 失败按规则 B 归档 | S10 | `evidence/step_10_*` |
| 2 | ChatGPT validator V5 不改包内容; FAIL 线改为平台上限 (单文件 2M tokens), 超出 2026-04 估算只记 WARN | S11 | `work/patch_scripts.py` 补丁 6, `evidence/step_11_v5.md` |
| 3 | 接受 KB 删除 PP「Method label mapping」表; 指令中的映射改为指向 PC §6.3.5.9.3 示例的说法, 不再引用已删的表 | S12 | 三份指令 + 已知局限三语 |
| 4 | 安装 chromium 1217 (含 headless shell) 到共享缓存 `/Volumes/DevSSD/caches/ms-playwright`, 删除借用系统 Chrome 的临时配置, 用标准配置重跑 e2e | S13 | `evidence/step_13_tests.md` |
| 5 | 修完后在已提交的干净工作区上重建 v1.6 四个 ZIP 与 BUILD_MANIFEST; 重跑 build / vitest / e2e; 同步 CHANGELOG 三语与 TEST_PLAN | S13 | 同上 |

**S10 方法 (Gemini 04)**:
- 机械扫描:
  - `work/scan_gemini04.py`: 变量存在、域名全称、Class、Core (表格按表推断所属域)、计数行。
  - `work/check_g04_pointers.py`: 来源指针 (文件、小节、chNN 与 §N 对应)。
  - `work/check_gemini04.py`: §1.26 Core 表。
- 命中逐条人工判定, 误报理由写进审计。
- 修订: `work/fix_gemini04.py`。每处先断言原文再替换, 并生成修订清单; §8 域速查表按 KB `spec.md` 整节重新生成。

**S10 结果**: 7 轮修订, 216 处替换 + §8 重生; 第 1-4 轮复核 FAIL (按规则 B 归档 `failures/step_10_attempt_{1..4}.md`),
第 5 轮 PASS, 第 6 轮 5 处、第 7 轮 10 处 (推断收回 KB 原话) 全部 CORRECT。四份指令对齐 19 处 (I1-I19, `evidence/step_10_instructions_edits.md`), 复核 r7 FAIL (归档 `failures/step_10_attempt_7.md`) → r8 / r9 PASS。汇总 `evidence/step_10_summary.md`; 清单 `evidence/step_10_g04_edits.md`。

**S11-S13 结果**: V5 改 WARN (9/9 rc=0, `evidence/step_11_v5.md`); 指令映射改指 PC §6.3.5.9.3;
Playwright 1217 装入共享缓存 (官方安装器卡死, 归档 `failures/step_13_attempt_1.md`)、标准配置 e2e 通过; 在已提交的干净工作区重建 ZIP 与 BUILD_MANIFEST (`evidence/step_13_tests.md`)。

## 7. 第三轮: 实测后修 Claude 09 (bot 受托代裁, 2026-12-18)

> 来源: 派单 task_517251dea17e。边界不变: 只做本地提交。

- 实测 (`evidence/step_09_live.md`): 四平台 16/16; Claude 容量 80%; Gemini「替换技能」报错, 删除后重建可绕过。
- 缺陷: Claude 09 缺 PC §6.3.5.9.3 的 Method A–D 小标题。原因与修法见 `evidence/step_14_claude09.md`; `work/patch_scripts.py` 补丁 7。
- S14: 重生 → 全量核对 (`integrity.py` 结果不变) → 规则 A 抽检 N=9, 独立 verifier PASS (`evidence/step_14_audit.md`) →
  干净提交上重建 ZIP / BUILD_MANIFEST → build / vitest / e2e / 两个 validator。

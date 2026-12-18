# v1.6 候选包 — 各平台实测清单 (交协调方用 Chrome 执行)

> 状态: **已实测** (2026-12-18, 协调方用 Chrome): 四平台 16/16 PASS, 结果见 §4 和 `evidence/step_09_live.md`。
> 根目录 `R=releases/v1.6/self_deploy`。ZIP 由 `bash tools/build_release.sh v1.6 --skip-jp` 生成在 `web/dist-bundles/` (gitignored)。

## 1. 各平台上传清单

| 平台 | 指令 (粘贴) | 上传文件 | 数量 / 大小 |
|---|---|---|---|
| ChatGPT Projects | `$R/chatgpt/system_prompt.md` → Project instructions | `$R/chatgpt/uploads/01…09_*.md` | 9 个 / 9.51 MiB |
| Claude Projects | `$R/claude/system_prompt.md` → Project instructions | `$R/claude/uploads/00…13c_*.md` | 19 个 / 4.73 MiB (约 134 万 tokens; 第三轮前 4.72 MiB) |
| Gemini Skills | 无单独指令 (SKILL.md 即入口) | 把 `$R/gemini/sdtm-pedia/` 整个目录打成 zip 上传 (SKILL.md + 01–04) | 5 个 / 2.44 MiB |
| NotebookLM | `$R/notebooklm/instructions.md` → 笔记本自定义指令 | `$R/notebooklm/uploads/01…42_*.md` (不传 `MANIFEST.md`) | 42 个来源 / 9.56 MiB (含 MANIFEST) |

各平台的上传步骤详见同目录 `tutorial.zh.md`。

Claude Projects 需要特别确认: 上传后项目知识用量不能超过上下文窗口。如果超了, 先删 `13a_terminology_tail_core.md`、`13c_terminology_tail_supp.md`
(约 0.18M tokens, 属长尾术语), 再重新确认。实测结果: 占用 80% (v1.5 为 77%), 装得下, 不用删。

## 2. 实测问题 (覆盖 194 处补修)

选题规则:
- 期望答案的原文在 v1.6 四个包里都能找到 (grep 命中)。
- Q1–Q3 的原文在 v1.5 四个包里都找不到; Q4 只对 Gemini 区分新旧, 见该题说明。
- 复跑命令见 §3。

**Q2 是主判据**: 新旧包给出的数值不同 (v1.5 为 0.65 h / 6.92 ng/mL, v1.6 为 1.87 h / 44.5 ug/L)。
Q1、Q3 是公开的 SDTM v2.0 内容, 模型凭训练知识也可能答对, 所以答对不能证明用的是新包。
每题都请模型**写出来源文件名或引用原表行**, 以此判断答案是否来自上传文件。

### Q1 — Findings 类的 --LLOQ / --EXCLFL (SDTM v2.0 §3.1.3)

- **问**: 按 SDTM v2.0, Findings 观察类中 --LLOQ 的数据类型和 Role 是什么? --EXCLFL 的标签、类型、Role 是什么? 使用上有什么限制?
- **期望**:
  - --LLOQ: Lower Limit of Quantitation, Num, Variable Qualifier (限定 --STRESC/--STRESN)。
  - --EXCLFL: Exclude from Statistics, Char, Record Qualifier, Usage Restrictions 为 "Not in human clinical trials"。
  - 加分: 该表共 100 个 Topic/Qualifier 变量, --EXCLFL 是第 95 个。
- **出处**: `knowledge_base/model/02_observation_classes.md` L158 (表头 "100 variables")、L259 (--LLOQ)、L262 (--EXCLFL)
- **v1.6 命中**:
  - ChatGPT: `03_model_all.md`
  - Claude: `03_model.md`
  - Gemini: `01_navigation_and_quick_reference.md`
  - NotebookLM: `31_model_obs_classes.md`
- **v1.5**: 这张表只有摘要 (Topic/Result 少数几行), 没有逐行的 100 个变量, 所以大概率答不出 Role 和限制。

### Q2 — PP Example 1 的 Day 1 原药参数 (SDTMIG §6.3.5.9)

- **问**: SDTMIG PP 域 Example 1 中, 第 1 天原药 (DRUG A PARENT) 的 TMAX 和 CMAX 分别是多少? PPRFTDTC 取什么值?
- **期望**: TMAX = 1.87 h, CMAX = 44.5 ug/L, PPRFTDTC = 2001-02-01T08:00 (PPGRPID = DAY1_PAR)。
- **出处**: `knowledge_base/domains/PP/examples.md` L5–L20 (Example 1, rows 1–2)
- **v1.6 命中**:
  - ChatGPT: `06_domain_examples_all.md`
  - Claude: `09_examples_data_high.md`
  - Gemini: `03_domains_examples.md`
  - NotebookLM: `16_fnd_pharma_pc_pp.md`
- **v1.5**: 会答成 TMAX 0.65 h、CMAX 6.92 ng/mL。这组值在新 KB 里属于 Example 3 (PPSTINT/PPENINT 示例) 的数据。
  如果 v1.6 仍给出这组值, 应确认模型没有把 Example 3 当成 Example 1 (两组值都在包里)。

### Q3 — SDTM v2.0 相对旧版的结构变化 (SDTM v2.0 §1.4)

- **问**: SDTM v2.0 为什么不再给表格编号? 旧版 "SDTM Version History" 的内容现在放在哪一节?
- **期望**:
  - 因为没有任何一节含有超过 1 张表, 表号不提供额外信息。
  - 版本历史移到了 Section 7 "Changes from SDTM v1.8 to SDTM v2.0"。
  - 加分: 所有表新增 Variable Qualified 列和 Usage Restrictions 列, "不用于人类临床试验" 的说明现在写在 Usage Restrictions 列。
- **出处**: `knowledge_base/model/01_concepts_and_terms.md` L48 (Section 7)、L51 ("tables are not numbered")、L55–L63 (列清单)
- **v1.6 命中**:
  - ChatGPT: `03_model_all.md`
  - Claude: `03_model.md`
  - Gemini: `01_navigation_and_quick_reference.md`
  - NotebookLM: `32_model_concepts_study_rel.md`
- **v1.5**: §1.4 整节缺失, 应答不出或靠推测。

### Q4 (可选) — PC/PP RELREC Method D 的行数 (SDTMIG §6.3.5.9.3)

- **问**: SDTMIG PC/PP Example 1 用 Method D (PCSEQ + PPSEQ, 一对一) 建 RELREC 时, RELID "1" 共有多少行? 是怎么算出来的?
- **期望**: 19 行, 即 12 条 PC 记录 (PCSEQ 1–12) 加 7 条 PP 记录 (PPSEQ 1–7)。是相加, 不是相乘。
- **出处**: `knowledge_base/domains/PC/examples.md` L144–L168 (Method D; L146 "Rows 1-19")
- **用途**: 对 ChatGPT、Claude、Notebook 不区分新旧包 (v1.5 也有原文)。它主要用来测 Gemini:
  - v1.5 的 Gemini 手写 04 写的是「行数 = 浓度数 × 参数数」(错误)。v1.6 已改成「浓度数 + 参数数, 12 + 7 = 19」(commit c7d80ced)。
  - 所以 Gemini 答成相乘, 说明用的是旧包, 或者手写说明压过了原文; 答 19 (相加) 才符合 v1.6。
  - 第二轮 (S10) 04 全文修订后该节仍为「12 + 7 = 19」, 本题期望不变。04 现为 55,560 tokens, Gemini 包合计约 72.8 万 tokens。

## 3. 复跑核对命令 (仓库根)

```bash
for s in "| 95 | --EXCLFL | Exclude from Statistics | Char | Record Qualifier" \
         "DAY1_PAR | CMAX | Max Conc | DRUG A PARENT | 44.5 | ug/L" \
         "In this version of the SDTM, tables are not numbered" \
         "Rows 1-19: The relationship with RELID"; do
  echo "### $s"
  for v in v1.5 v1.6; do for p in chatgpt claude gemini notebooklm; do
    echo "$v/$p: $(grep -rlF -- "$s" releases/$v/self_deploy/$p | xargs -n1 basename 2>/dev/null | tr '\n' ' ')"
  done; done
done
# 候选行全集 (KB 新增行里, v1.6 四包都有、v1.5 四包都没有的):
python3 .work/14_platforms_kb_refresh/work/find_test_lines.py | less
```

## 4. 实测结果 (2026-12-18, 协调方用 Chrome)

| 平台 | Q1 | Q2 (主判据) | Q3 | Q4 | 合计 | 备注 |
|---|---|---|---|---|---|---|
| ChatGPT Projects | PASS | PASS | PASS | PASS | 4/4 | 来源写到 03 / 06 |
| Claude Projects | PASS | PASS | PASS | PASS | 4/4 | 容量占用 80% (v1.5 为 77%); 发现 09 缺 Method A–D 小标题, 第三轮已修 (`evidence/step_14_claude09.md`), 修复后未在平台复测 |
| Gemini Skills | PASS | PASS | PASS | PASS | 4/4 | Q4 答 12 + 7 = 19 (相加), 没有 v1.5 的相乘说法 |
| Gemini Notebook | PASS | PASS | PASS | PASS | 4/4 | 新建测试笔记本, 42 来源 |

- 合计 16/16; Q2 四个平台都答 TMAX 1.87 h / CMAX 44.5 ug/L / PPRFTDTC 2001-02-01T08:00。
- Gemini 上传: 「替换技能」连续两次报「上传技能时出错，请重试」。绕过办法: 删除旧 skill → 创建 → 上传 5 个文件。
  技能列表更新慢, 创建后要等待并刷新; 重复创建会报「该技能名称已存在」并多出一个副本, 需删掉。
- Notebook: 原生文件选择框一次传 42 个不稳定, 分两批 (35 + 7) 上传。


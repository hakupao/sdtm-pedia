# S0 基线复现: 历史脚本 @ v1.4 KB vs releases/v1.4

> 命令 (仓库根):
> `export PY=$TMPDIR/sdtm14venv/bin/python; W=.work/14_platforms_kb_refresh/work; bash $W/sandbox.sh v1.4 $TMPDIR/sdtm14/old && bash $W/regen.sh $TMPDIR/sdtm14/old && python3 $W/compare_baseline.py $TMPDIR/sdtm14/old/out releases/v1.4/self_deploy`
> 环境: tiktoken 0.14.0 (`uv venv $TMPDIR/sdtm14venv --python 3.11 && uv pip install tiktoken`); 补丁 1-5 (`work/patch_scripts.py`) 全部生效

**chatgpt**: 9 文件, 字节一致 9, 仅生成时间行不同 0

- claude/07_examples_catalog.md: 17 行差异 (除生成时间行):
    -- (no ## Example headings found)
    +- Example 1: related/PK, PCGRPID+PPGRPID (84 rows)
    +- Example 2: related/PK, PCGRPID+PPGRPID (38 rows)
    +- Example 3: related/PK, PCGRPID+PPGRPID (68 rows)
    +- Example 4: related, PCGRPID+PPGRPID+RELREC (68 rows)
    -- Example 3: grouped/coded, PPGRPID+RELREC+PCGRPID (36 rows)
    +- Example 3: grouped/coded, PPGRPID+RELREC+PCGRPID (40 rows)
    -- (no ## Example headings found)
    +- Example 1: related/concomitant, RELREC (6 rows)
    +- Example 2: concomitant/lab (5 rows)
    +- Example 3: grouped/related, CMGRPID+RELREC (4 rows)
    +- Example 1: related, RELREC (2 rows)
    -- (no ## Example headings found)
    +- Example 1: RSLNKGRP+RSTESTCD+RSTEST (7 rows)
- claude/09_examples_data_high.md: 85 行差异 (除生成时间行):
    -#### §6.3.5.9.3 Relating PP Records to PC Records — Worked Examples
    +#### Example 1 (§6.3.5.9.3 Relating PP Records to PC Records — Worked Examples)
    +
    +All PC records used to calculate all pharmacokinetic parameters.
    +#### Example 2 (§6.3.5.9.3 Relating PP Records to PC Records — Worked Examples)
    +
    +Only some records in PC were used to calculate all pharmacokinetic parameters; time points 8 and 9 on day 1 were not used for any pharmacokinetic par
    +
    +
    +#### Example 3 (§6.3.5.9.3 Relating PP Records to PC Records — Worked Examples)
    +
    +Only some records in PC were used to calculate some parameters; time points 8 and 9 on day 1 were not used for half-life calculations, but were used 
    +
    +#### Example 4 (§6.3.5.9.3 Relating PP Records to PC Records — Worked Examples)
- claude/10_examples_data_others.md: 54 行差异 (除生成时间行):
    -(no data tables in source)
    +
    +#### Example 1
    +
    +This example illustrates the use of the RELREC dataset to relate records stored in separate domains for USUBJID = "123456". This example represents a
    +
    +**relrec.xpt**
    +
    +| Row | STUDYID | RDOMAIN | USUBJID | IDVAR | IDVARVAL | RELTYPE | RELID |
    +|-----|---------|---------|---------|-------|----------|---------|-------|
    +| 1 | EFC1234 | AE | 123456 | AESEQ | 5 | | 1 |
    +| 2 | EFC1234 | CM | 123456 | CMSEQ | 11 | | 1 |
    +| 3 | EFC1234 | CM | 123456 | CMSEQ | 12 | | 1 |
    +| 4 | EFC1234 | AE | 123456 | AESEQ | 5 | | 2 |
**claude**: 19 文件, 字节一致 1, 仅生成时间行不同 15

- gemini/03_domains_examples.md: 13 行差异 (除生成时间行):
    -> Total tokens (cl100k_base): 225,451
    +> Total tokens (cl100k_base): 225,614
    +### Method label mapping (anti-drift anchor)
    +
    +| Method | Cardinality | PC-side IDVAR | PP-side IDVAR |
    +|--------|-------------|---------------|---------------|
    +| **A** | Many-to-Many | `PCGRPID` | `PPGRPID` |
    +| **B** | One-to-Many | `PCSEQ` | `PPGRPID` |
    +| **C** | Many-to-One | `PCGRPID` | `PPSEQ` |
    +| **D** | One-to-One | `PCSEQ` | `PPSEQ` |
    +
    +These four pairs are the canonical mappings from SDTMIG v3.4 §6.3.5.9.3. When answering Method-label questions, cite this table directly — do not inf
    +
- gemini/04_business_scenarios_and_cross_domain.md: 手写文件, 非脚本产物 (不比)
**gemini**: 4 文件, 字节一致 0, 仅生成时间行不同 2

- notebooklm/42_req_variable_coverage_audit.md: 2 行差异 (除生成时间行):
    -> - **Chars**: 24,612
    +> - **Chars**: 24,621
- notebooklm/MANIFEST.md: 48 行差异 (除生成时间行):
    -> **总 words**: 1,582,085
    +> **总 words**: 1,601,033
    -| 03 | `03_sp_demographics_subject.md` | 6 | 10,619 | DM (Special-Purpose) + SC (Findings, subject characteristics 归并) |
    -| 04 | `04_sp_se_sm_sv_co.md` | 12 | 9,417 | SE + SM + SV + CO (Special-Purpose 剩余 4) |
    +| 03 | `03_sp_demographics_subject.md` | 6 | 10,698 | DM (Special-Purpose) + SC (Findings, subject characteristics 归并) |
    +| 04 | `04_sp_se_sm_sv_co.md` | 12 | 9,984 | SE + SM + SV + CO (Special-Purpose 剩余 4) |
    -| 06 | `06_int_concomitant_cm_ag_ml.md` | 9 | 11,070 | Interventions: CM + AG + ML |
    +| 06 | `06_int_concomitant_cm_ag_ml.md` | 9 | 11,124 | Interventions: CM + AG + ML |
    -| 09 | `09_ev_disposition_ds_dv_ce.md` | 9 | 13,732 | Events: DS + DV + CE |
    -| 10 | `10_ev_history_mh_ho_be.md` | 9 | 11,141 | Events: MH + HO + BE |
    -| 11 | `11_fnd_lab_lb.md` | 3 | 5,863 | Findings: LB (lab, 单独 slot) |
    +| 09 | `09_ev_disposition_ds_dv_ce.md` | 9 | 13,756 | Events: DS + DV + CE |
    +| 10 | `10_ev_history_mh_ho_be.md` | 9 | 11,230 | Events: MH + HO + BE |
    +| 11 | `11_fnd_lab_lb.md` | 3 | 5,887 | Findings: LB (lab, 单独 slot) |
**notebooklm**: 43 文件, 字节一致 41, 仅生成时间行不同 0

## 差异解释 (全部可解释, 结论: 历史脚本 + 补丁可复现 v1.4; 差异只来自 v1.4 包本身的手改/陈旧, 或补丁 4 补上的旧缺口)

- **ChatGPT 9/9 字节一致。**
- claude: 15 个文件仅首行 `<!-- generated by ... -->` 时间不同; 00_routing = `knowledge_base/ROUTING.md` 原样 (字节一致); 06 的 DI 段靠补丁 1 复现。
  - 07: (a) v1.4 的 07 生成于 05-20, 未在 v1.4 加 PP Method 表后重跑, 重跑数到 40 行; (b) 补丁 4 让 PC / RELREC / RS 的例子 (KB 只有 `###` 级标题) 不再是「(no ## Example headings found)」。
  - 09 / 10: 补丁 4 让 PC (§6.3.5.9.3 四个 worked example) 与 RELREC 的例子带上标题和说明; v1.4 的 10 里 RELREC 是「(no data tables in source)」, 即 v1.4 起 Claude 包就缺 RELREC 例子表。
  - 补丁 2 / 3 / 5 在旧 KB 上不改变产物 (中文骨架、Notes 精简未超 66K、CT 条数恰为 135)。
- gemini/01-03: 生成时间行不同; 03 多出 PP Method 表 = v1.5 的 Gemini 文件生成于 v1.3 (KB 2026-05-20), 缺 v1.4 的这处增补 (13 阶段已登记)。04 为手写文件。
- notebooklm/42: v1.4 的 42 号在生成后手改了 3 处 bucket 名 (`_oi` → `_oi_di`), 头部字符数未同步; 本次由新跑的证据文件生成, 名称与字符数一致。
- notebooklm/MANIFEST.md: v1.4 带的是 2026-04-21 的旧清单 (不上传); 本次随 merge 重生。

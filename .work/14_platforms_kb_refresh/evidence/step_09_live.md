# v1.6 平台实测（2026-12-18，协调方用 Chrome）

## ChatGPT Projects — PASS 4/4
- 项目「SDTM Pedia v1.5 test」：删除 9 个旧文件，上传 v1.6 的 9 个文件（核对文件名 9/9）；指令替换为 v1.6（6254 字符，重开核对含两处新改动）。
- Q1 PASS：--LLOQ Num / Variable Qualifier (--STRESC/--STRESN)；--EXCLFL Exclude from Statistics / Char / Record Qualifier / Not in human clinical trials；来源 03_model_all.md，引用原表第 92、95 行。
- Q2 PASS（主判据）：TMAX 1.87 h、CMAX 44.5 ug/L、PPRFTDTC 2001-02-01T08:00、PPGRPID DAY1_PAR；来源 06_domain_examples_all.md，引用 pp.xpt 第 1–2 行。
- Q3 PASS：每节最多一张表；Version History 移到 Section 7；原文引用，来源 03_model_all.md。
- Q4 PASS：19 行 = 12 PC + 7 PP，明确不是 12×7；来源 06_domain_examples_all.md。

## Claude Projects — PASS 4/4（发现 1 处包缺陷）
- 项目「SDTM Pedia v1.5 test」：批量删除 19 个旧文件，上传 v1.6 的 19 个文件；容量占用 80%（v1.5 为 77%），装得下，不需要删 13a/13c。指令替换为 v1.6（与文件 sha256 一致，仅缺末尾换行，与 v1.5 同），重开核对通过。
- Q1–Q4 全部答对，均写出来源文件（03_model.md、09_examples_data_high.md、02_chapters.md）。Q2 TMAX 1.87 h / CMAX 44.5 ug/L / PPRFTDTC 2001-02-01T08:00。Q4 19 行 = 12 + 7。
- 缺陷：Claude 包的 09_examples_data_high.md 里 PC §6.3.5.9.3 没有「#### Method A–D」小标题（grep 0 处；KB 原文 15 处，ChatGPT 06 和 Gemini 03 都保留了 15 处）。模型因此指出「文件里没有 Method D 标签，只出现在指令里」，并按 IDVAR 组合认定了正确的表。v1.6 指令说「restate the Method A–D headings of the PC worked examples」，和 Claude 包实际内容不一致。需要修 Claude 包的合并脚本（保留 h4 小标题）后重建。
- 模型另指出：relrec 示例的 USUBJID（ABC-123-0001、PCSEQ 1–24）和 PC Example 1 的 pc.xpt（123-0001，32 行）不是同一套数据。这是 KB 原文的情况，非包缺陷，记录备查。

## Gemini Skills — PASS 4/4（上传过程有平台问题）
- 「替换技能」上传连续两次报「上传技能时出错，请重试」。改为删除旧 sdtm-pedia skill，再「创建 → 上传」5 个 v1.6 文件（核对附件 5/5）。第一次创建后列表迟迟不显示，第二次保存提示「该技能名称已存在」，改名 sdtm-pedia-v16 才保存成功；随后列表同时出现 sdtm-pedia（第一次创建，已生效）和 sdtm-pedia-v16，已删除多出的 sdtm-pedia-v16，@sdtm 只出现 sdtm-pedia。教训：Gemini 技能列表更新慢，创建后应等待并刷新，不要重复创建。
- 第一个对话问 4 题：Q1、Q2 答完后回复中途被替换成「当前会话无法访问或读取 @sdtm-pedia 附带的参考文件」（平台不稳定）。Q1 PASS（来源 01_navigation_and_quick_reference.md，引第 92、95 行）；Q2 PASS 主判据（TMAX 1.87 h、CMAX 44.5 ug/L、PPRFTDTC 2001-02-01T08:00，来源 03_domains_examples.md，引 pp.xpt 第 1–2 行）。
- 新对话补问 Q3、Q4：Q3 PASS（Section 7，原文引用，来源 01）；Q4 PASS（19 行 = 12 + 7，引 Method D 原文，来源 03）。没有出现 v1.5 的「相乘」说法。

## Gemini Notebook — PASS 4/4
- 没有可复用的 v1.5 测试笔记本，也没有动主人现有的「SDTM Knowledge Base」笔记本；新建「SDTM Pedia v1.6 test」。上传 42 个来源（拦截原生文件选择框后分两批上传，35 + 7），页面显示「42 个来源」。对话设为「自定义」，填入 v1.6 instructions.md（与文件 sha256 一致，仅缺末尾换行）。
- Q1 PASS（31_model_obs_classes.md，引第 92、95 行）；Q2 PASS 主判据（16_fnd_pharma_pc_pp.md，TMAX 1.87 h、CMAX 44.5 ug/L、PPRFTDTC 2001-02-01T08:00）；Q3 PASS（32_model_concepts_study_rel.md，Section 7，原文引用）；Q4 PASS（19 = 12 + 7）。
- 模型附注：共享的 pp.xpt 示例里 Day 1 列出的 PPSEQ 是 1、2、3、5、6、7，而 relrec 说明写 PPSEQ 1–7。这是 KB 原文的情况，记录备查。

## 结论
四个平台 16/16 题全部答对，主判据 Q2 四个平台都给出 v1.6 的值（v1.5 会答 0.65 h / 6.92 ng/mL）。需修 1 处：Claude 包 09_examples_data_high.md 缺少 §6.3.5.9.3 的 Method A–D 小标题，与 v1.6 指令不一致。

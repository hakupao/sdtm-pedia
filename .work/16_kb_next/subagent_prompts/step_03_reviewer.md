# 派单: reviewer (code-reviewer, opus) — 审知识库批次 (规则 D, 只读)

对象: 当前 worktree 相对 `cd9b3bd0` 在 `knowledge_base/` 与 `.work/10_tier_b_repair/work/t2_pdf_typo_registry.jsonl` 的改动 (`git diff cd9b3bd0 -- <路径>`)。
**不要先看** `.work/16_kb_next/evidence/checkpoints/step_02_writer.md` 与 `PLAN.md` §3 — 先自己得出结论, 之后可以对照。
只读: 不改仓库文件, 不 commit / stash / checkout。`.work/10_tier_b_repair/scripts/` 下的脚本**不要在这里直接跑** (写死了别的检出目录)。

PDF (只读): `/Volumes/DevSSD/Project/sdtm-pedia/source/cdisc/SDTMIG v3.4 (no header footer).pdf`、同目录 `SDTM_v2.0.pdf`。页码 = PDF 物理页。涉及 PDF 的改动**自己渲染页面看图** (`pdftoppm -r 110 -f N -l N -png`, 输出到临时目录), 不要只看文本层。

规矩: 知识库正文以 PDF 为准; PDF 自身的不一致照录并登记; KB 自写内容 (非 PDF) 要与同文件标题一致; `ROUTING.md` 整份进下游问答站的系统提示词, 只允许改指错的地方, 不允许改措辞、重排、增删条目; `VARIABLE_INDEX.md` 必须等于生成器 `.work/04_optimization/scripts/generate_variable_index.py` 的产物 (**不带参数会覆盖知识库文件, 一定要给临时输出路径**)。

逐条回答, 每条给证据 (PDF 页 / 文件:行 / 命令输出):
1. MK (PDF p293)、CE (p151-153)、PP (对照 PC/examples.md 的目标锚点是否存在, p280-284)、model/06 (同文件标题; SDTM v2.0 目录) 每处改后是否等于 PDF 或同文件标题? 有没有因此丢掉 PDF 里有、知识库别处没有的内容? 同表 / 同文件里还有没有同类没改到的?
2. `ROUTING.md` 每个改动行: 改后的文件 + 小节编号 + 括号里每个词, 打开目标小节逐个确认真的在那里。改前是不是真的错? 有没有改了不该改的? 再自己通读全文, 找**没改但仍然指错**的 (编号、文件名、或「那里有什么」的说法)。
3. `INDEX.md` 没有改动: 你自己抽看, 有没有指错的链接 / 小节?
4. `VARIABLE_INDEX.md`: 重跑生成器到临时文件, 除日期行外是否逐字节相同? 差异是否只来自 `spec.md` 的现值?
5. 登记表: 三行的页码、片段、行号、出现次数、处理方式是否属实 (看 PDF p293 / p432-433 / p220)? 其余行字节是否未变? 新增两行是否符合这张表已有的用法 (看 `cat` = `obs` 的旧行)? 全表每行的片段在 `kb_line_now` 上还找得到吗 (只报因本批而变坏的)?
6. 有没有范围外的改动、夹带的空白 / 编码 / 行尾变化?

判定: `PASS` / `CONDITIONAL` / `FAIL`, 发现按 HIGH / MEDIUM / LOW 列, 每条写 文件:行、问题、证据、建议。查不了的写明没查。最后把完整报告作为回复返回 (中文; 引用 PDF 原文每处 ≤ 25 词; 不写含用户名的绝对路径)。

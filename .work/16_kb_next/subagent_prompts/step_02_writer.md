# 派单: writer (executor, opus) — 知识库小改 + 登记表

工作目录 = 当前 worktree 根 (下称根)。只做下面列的改动, 逐字照做; 发现规格与文件对不上就停下报告, 不要自己变通。

**禁止**: git 的 commit / stash / checkout / reset / push; 运行 `.work/10_tier_b_repair/scripts/` 下任何脚本 (它们写死了主检出路径, 会读写别的目录); 改 `releases/`、`web/`、`archive/`、`INDEX.md`、生成器脚本; 顺手改措辞或格式。

## A. 知识库

1. `knowledge_base/domains/MK/examples.md` 第 52、57 行 MKORRES 格: `76-95%` → `76–95%` (U+2013)。同格的 `MODERATE-SEVERE` 连字符不动。
2. `knowledge_base/model/06_relationship_datasets.md` 第 190 行第 1 格: `AP Related Subjects` → `Associated Persons Relationships`。
3. `knowledge_base/domains/CE/examples.md` 第 7 行整行 → `**CRF**`; 第 70 行整行 → `**Bone Fracture Assessment**`。
4. `knowledge_base/domains/PP/examples.md`: 删第 110 行 (`*See PC examples for the full description …*`) 与它后面的一个空行。
5. `knowledge_base/ROUTING.md` (整份会进下游的系统提示词, 除下列各行外一个字节都不许动):
   - 第 49 行 → `    → 方法 1: 查 VARIABLE_INDEX.md §三 找到引用该码的变量 → 该域 spec.md 末尾 Cross References → Controlled Terminology 有 terminology 链接`
   - 第 54 行 → `  → 查 VARIABLE_INDEX.md §三 找到引用该码的变量 → 该域 spec.md 末尾 Cross References → Controlled Terminology 有 terminology 链接 → 读取`
   - 第 61 行: `§4.2` → `§4.3`
   - 第 76 行 → `    - §4.1: 域级假设 (拆分域、命名、Core 定义、Origin metadata、EPOCH)`
   - 第 77 行 → `    - §4.2: 变量级假设 (文本大小写、自由文本、多值处理、--OBJ、--CAT、result qualifiers)`
   - 第 78 行 → `    - §4.3: 编码与受控术语假设 (编码)`
   - 第 79 行 → `    - §4.4: 时间变量 (--DTC, --DY, --DUR, reference time points)`
   - 第 112 行: `§8.5` → `§8.8`; 第 116 行: `§8.6` → `§8.7`
6. `knowledge_base/VARIABLE_INDEX.md`: `python3 .work/04_optimization/scripts/generate_variable_index.py <临时文件>` → `python3 -I .work/16_kb_next/scripts/index_diff.py knowledge_base/VARIABLE_INDEX.md <临时文件>` 分类须为: 日期 1 / Type 2 / 单码加短名 510 / 多码加短名 10 / `—`→`*` 107, 共 630, 第 1、3 节 0 → `cp` 落盘 → `cmp` 与临时文件相同。不手改。

## B. 登记表 `.work/10_tier_b_repair/work/t2_pdf_typo_registry.jsonl` (每行一个 JSON, `ensure_ascii=False`, 其他行字节不变)

1. `B-MK T-1` 行: `kb_text_span` 里的 `76-95%` → `76–95%`; `note` → `KB 范围原为 hyphen, 2026-12-23 (16_kb_next) 改为 en dash, 与 PDF p293 一致`。其余字段不动。
2. 末尾加两行 (先自己核对 PDF 文本层与知识库行号、片段出现次数, 对不上就停):
   - `{"batch": "KB16", "id": "KB16 SUPPQUAL N-1", "kb_file": "knowledge_base/domains/SUPPQUAL/examples.md", "kb_line_now": 16, "kb_text_span": "| Derived | SPONSOR |", "pdf_page": 433, "pdf_value": "ig34 p433 §8.4.3 Example 1 suppae Row 2: QORIG Derived + QEVAL SPONSOR; p432 正文与规格表: 收集或推导的客观数据 QEVAL 为空", "kb_value": "照录", "handling": "照录", "basis": "PDF 自身不一致: p432 规则与 p433 示例字面不合; KB 两处副本照录, 不改", "cat": "obs", "span_count_in_file": 1, "other_kb_lines": ["knowledge_base/chapters/ch08_relationships.md:239"], "note": "= K-1 / O72; 主人 2026-12-22 定 A (知识库不动), .work/15_kb_spot_check/CHECK_RECORD.md §2、§6"}`
   - `{"batch": "KB16", "id": "KB16 CP N-1", "kb_file": "knowledge_base/domains/CP/examples.md", "kb_line_now": 305, "kb_text_span": "at runtime to for measuring", "pdf_page": 220, "pdf_value": "at runtime to for measuring", "kb_value": "照录", "handling": "照录", "basis": "疑似多一个词 (to / for), 不能由 PDF 单值确定哪个多余; KB 照录, 不改", "cat": "obs", "span_count_in_file": 1, "note": "= O71 ①"}`

PDF 只读: `/Volumes/DevSSD/Project/sdtm-pedia/source/cdisc/SDTMIG v3.4 (no header footer).pdf` (页码 = PDF 物理页)。

## C. 交付

写 `.work/16_kb_next/evidence/checkpoints/step_02_writer.md` (中文, 简短): 每处改动的 文件:行、改前、改后、依据; `git diff --stat`; 所跑命令与输出。不写绝对路径里的用户名 (临时目录写成 `$S`)。回报 ≤ 10 行, 有任何与规格不符处写在最前。

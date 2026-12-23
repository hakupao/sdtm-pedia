# step 02 — writer 改动记录

> executor (opus), 2026-12-23. 规格: `subagent_prompts/step_02_writer.md`. 未提交. `$S` = 仓库外的临时目录. PDF = SDTMIG v3.4, 页码为物理页.

> 补记 (2026-12-23, 主控): 本记录写成之后有三处变化. ① `B-MK T-1` 的 note 已补上 p294; ② PP 的删除已撤回, 该文件与 `cd9b3bd0` 逐字节相同; ③ 审查之后又改了 4 行 (`ROUTING.md:56`、`:60`, `INDEX.md:167`、`:178`), 由主控照协调方裁定的写法改, 不是本 writer 做的. 正文没有改.

## 与规格的出入 / 要留意的

1. **登记行 `B-MK T-1` 的 `note` 只写了「PDF p293」, 但第 57 行 (Row 7) 在 PDF p294**; 两页文本层都是 `76–95%` (en dash), 知识库改动本身不受影响. `note` 照规格写, 没有改.
2. 工作树里另有 4 个文件的改动**不是本步做的** (开工时工作树干净, 改动期间出现): `.work/10_tier_b_repair/HANDOFF.md`、`.work/15_kb_spot_check/CHECK_RECORD.md`、`.work/MANIFEST.md`、`.work/meta/worklog/INDEX.md`. 没有碰.

其余与规格一致: 改前文本、行号、片段出现次数都对得上.

## A. 知识库

| 文件:行 | 改前 | 改后 | 依据 |
|---|---|---|---|
| `domains/MK/examples.md:52` | `76-95%` | `76–95%` (U+2013) | PDF p293 Example 2 Row 2 |
| `domains/MK/examples.md:57` | `76-95%` | `76–95%` (U+2013) | PDF p294 Row 7 |
| `model/06_relationship_datasets.md:190` 第 1 格 | `AP Related Subjects` | `Associated Persons Relationships` | 同文件 :138 §6.6 标题 |
| `domains/CE/examples.md:7` | `**CRF: CE Example 1 — Prespecified Clinical Events**` | `**CRF**` | PDF p151 标签是 "CRF" |
| `domains/CE/examples.md:70` | `**CRF: CE Example 3 — Bone Fracture Assessment**` | `**Bone Fracture Assessment**` | PDF p153 首行 |
| `domains/PP/examples.md:110-111` | `*See PC examples for the full description of RELREC Methods A through D and their corresponding relrec.xpt tables.*` + 空行 | (删) | 与下一行带链接的指针重复 |
| `ROUTING.md:49` | `…§三 找到 CT Code 对应的 terminology 文件` | `…§三 找到引用该码的变量 → 该域 spec.md 末尾 Cross References → Controlled Terminology 有 terminology 链接` | §3 只列变量, 不列文件 |
| `ROUTING.md:54` | `…§三 → 找到 terminology 文件路径 → 读取` | `…§三 找到引用该码的变量 → 该域 spec.md 末尾 Cross References → Controlled Terminology 有 terminology 链接 → 读取` | 同上 |
| `ROUTING.md:61` | `§4.2` | `§4.3` | ch04:651 |
| `ROUTING.md:76` | `(拆分域、命名、Core 定义、Origin metadata)` | `(拆分域、命名、Core 定义、Origin metadata、EPOCH)` | ch04:27 §4.1.3.1 |
| `ROUTING.md:77` | `(编码、文本大小写、自由文本、多值处理)` | `(文本大小写、自由文本、多值处理、--OBJ、--CAT、result qualifiers)` | ch04:314、322、393、464、527、547 |
| `ROUTING.md:78` | `§4.3: 观察类特定假设 (--OBJ, --CAT, result qualifiers)` | `§4.3: 编码与受控术语假设 (编码)` | ch04:651 |
| `ROUTING.md:79` | `(--DTC, --DY, --DUR, EPOCH, reference time points)` | `(--DTC, --DY, --DUR, reference time points)` | ch04:713 起; EPOCH 在 §4.1.3.1 |
| `ROUTING.md:112` | `§8.5` | `§8.8` | ch08:417 RELSPEC |
| `ROUTING.md:116` | `§8.6` | `§8.7` | ch08:343 RELSUB |
| `VARIABLE_INDEX.md` | 2026-08-07 版 | 生成器输出原样落盘 (630 行不同) | 见下 |

## B. 登记表 `t2_pdf_typo_registry.jsonl` (274 → 276 行)

| 行 | 改动 | 核对 |
|---|---|---|
| 119 `B-MK T-1` | `kb_text_span` 的 `76-95%` → `76–95%`; `note` `KB 范围 hyphen, PDF en dash (U1 待 S-TYPO)` → `KB 范围原为 hyphen, 2026-12-23 (16_kb_next) 改为 en dash, 与 PDF p293 一致` | 片段在 :52 / :57, 共 2 次 = `span_count_in_file` |
| 275 `KB16 SUPPQUAL N-1` | 新增, 逐字取自规格 | PDF p433 suppae Row 2 = Derived / SPONSOR; p432 正文与规格表 QEVAL 格都说客观数据为空; `SUPPQUAL/examples.md:16` 1 次, 另一处 `ch08_relationships.md:239` |
| 276 `KB16 CP N-1` | 新增, 逐字取自规格 | PDF p220 Rows 2-7 原文相同; `CP/examples.md:305` 1 次 |

与 HEAD 逐字节比: 原 274 行里只有第 119 行不同.

## 命令与输出 (仓库根)

```
$ python3 .work/04_optimization/scripts/generate_variable_index.py $S/VI.md
C1-C5 PASS (1917 / 1523 / 63 / 63 域 / 1917)
$ python3 -I .work/16_kb_next/scripts/index_diff.py knowledge_base/VARIABLE_INDEX.md $S/VI.md    # 落盘前
不同的行: 630 = 单码加短名 510 + — → * 107 + 多码加短名 10 (2 码 6 / 3 码 2 / 5 码 2) + Type DateTime → Char 2 + 日期 1
第 1 节 0, 第 3 节 0; 第 2 节全量对 spec.md: 1499 行 x 6 格, 不符 0; exit 0
$ cp $S/VI.md knowledge_base/VARIABLE_INDEX.md && cmp $S/VI.md knowledge_base/VARIABLE_INDEX.md
(无输出 = 相同)
$ python3 -I .work/16_kb_next/scripts/pointer_check.py
666 项; WRONG 0 / ROUTE 0; ROUTING OK 131 / LABEL 11, INDEX OK 519 / LABEL 3 / COUNT 2
$ python3 tools/check_links.py 2>&1 | grep "live docs"
broken relative links: 24935 (live docs: 42)
$ git diff --stat -- knowledge_base .work/10_tier_b_repair/work/t2_pdf_typo_registry.jsonl
 .../work/t2_pdf_typo_registry.jsonl                |    4 +-
 knowledge_base/ROUTING.md                          |   18 +-
 knowledge_base/VARIABLE_INDEX.md                   | 1260 ++++++++++----------
 knowledge_base/domains/CE/examples.md              |    4 +-
 knowledge_base/domains/MK/examples.md              |    4 +-
 knowledge_base/domains/PP/examples.md              |    2 -
 knowledge_base/model/06_relationship_datasets.md   |    2 +-
 7 files changed, 647 insertions(+), 647 deletions(-)
```

PDF 核对用 `pdftotext -layout -f N -l N <PDF> -`, N = 151、153、220、293、294、432、433.

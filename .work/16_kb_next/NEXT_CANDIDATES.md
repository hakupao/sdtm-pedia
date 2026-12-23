# 下一版知识库的候选 (只登记, 没改)

> 状态: 登记 (2026-12-23). 来自 16 的审查、抽检与脚本核对. 更早的候选在 `.work/15_kb_spot_check/CHECK_RECORD.md` §5.

## 知识库内容

| # | 位置 | 现状 | 会把人带到错误的内容吗 |
|---|---|---|---|
| N1 | `domains/PP/examples.md:110` (O65) | 与 `:112` 重复的指针. 要和台账目标文件的更正一起做, 见 `evidence/failures/step_05_attempt_1.md` | 不会 |
| N2 | `INDEX.md:4` | 写 293 个文件, 磁盘 296, 见下一节 | 不会 |
| N3 | `INDEX.md` | `DI` 目录没有列出 | 不会 |
| N4 | `ROUTING.md:56-57` | 问 BDI-II 仍会按「问卷类」去 `questionnaires/`. 那里没有它的码表, 只有同缩写的 BDI (呼吸困难指数, `questionnaires_part3.md:555`); BDI-II 只在 `core/qs_part1.md:30` 作为一个类别值 | 有可能 (只按缩写搜时). 说错的例子这一版已去掉 |
| N5 | `ROUTING.md:53-54` | 索引 §3 只含 147 个码, 术语文件共 1005 个码表; 其余的没有路线 | 不会, 是找不到 |
| N6 | `ROUTING.md:58` | 让人去 INDEX 的问卷小节「确认范围」, 那里没有量表到分片的对照 | 不会 |
| N7 | `ROUTING.md:49-50` | 方法 1 的终点就是方法 2, 多绕一步 | 不会 |
| N8 | `ROUTING.md:74-80` | 问题里提到 Natural Key (§4.1.9) 和变量命名 (§4.2.1), 下面的小节清单没有列 | 不会 |
| N9 | `ROUTING.md:100` | 说域的 `spec.md` 末尾有 Related Domains; 63 个域里只有 `OI` 没有 | 不会 |
| N10 | `INDEX.md:157`、`:167` | `findings_about.md` 含 SR 的码表没写; `other_part*` 还含 BE、BS、DA、DD、FT、HO、MH、RELREC、RELSUB 的码表和 PK 单位, 没列全 | 不会 |
| N11 | `INDEX.md:88`、`:108` | FA、SR 列在 Findings 组, 它们的 spec 写的类是 Findings About | 不会 |
| N12 | `VARIABLE_INDEX.md` | `*` 有两种含义 (§1 = 各域不一致; §2 受控术语列 = 可能受控), 文件里只说明了前一种. 要改生成器 | 可能误解 |
| N13 | `domains/ML/examples.md:10`、`:21` | 标签比 PDF p123 多了「CRF: 」前缀 | 不会 |
| N14 | `domains/EX/examples.md:171`、`:241`、`:337`、`:422` | `**CRF:**` 在 p114-120 文本层里没有对应标签; 还没有看页面图像 | 不会 |

## 293 与 296

磁盘上 `find knowledge_base -name '*.md'` 是 296 个. 「293」有两种算法, 只是数字碰巧相同:

- **README 的算法 (对得上)**: 293 个内容文件 (63 域 x 3 = 189, `DI/assumptions.md` 1, 术语 91, 模型 6, 章节 6) + 3 个索引 = 296.
- **`INDEX.md:4` 的算法 (少 3 个)**: 189 + 91 + 6 + 6 + 1 个索引 = 293. 没算进去的是 `domains/DI/assumptions.md`、`ROUTING.md`、`VARIABLE_INDEX.md`.

写着 293 的公开位置 (`git grep -nw 293`, 去掉同数的无关内容):

- `knowledge_base/INDEX.md:4`, 以及各版平台包里它的拷贝 (`releases/v1.0` 到 `v1.6`).
- `README.md:45`、`:49`、`:96`; `README_CN.md` 同样三行 (都写明另有 3 个索引).
- `docs/REFERENCE.md:11`、`:54`; `docs/REFERENCE_CN.md` 同样两行 (同上); `docs/PROGRESS.md:15`、`:44`; `CLAUDE.md:6`.
- 网站首页三语: `web/src/i18n/landing.ts:86`、`:194`、`:302` (只写 293 个文件, 没提另有索引).

## 工具

- `verify_v8_full.py` 退出码 0, 实际检查 0 条 (按旧的中文标题找), 等于没查.
- `.work/10_tier_b_repair/scripts/` 写死了主检出的绝对路径, 别的工作区只能走 `scripts/tierb_sandbox.sh`.
- 6 条 `relrec.xpt` 原子 (N1) 在台账里的目标文件应改成 `domains/PC/examples.md`. 照先例登记会让 5 条标签从 EQUIVALENT 变 EXACT, 台账标签由主人定.

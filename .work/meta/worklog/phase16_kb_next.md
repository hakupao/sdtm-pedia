# Worklog — 16 下一版知识库的准备

> 入口: `.work/16_kb_next/PLAN.md`; 复盘 `RETROSPECTIVE.md`; 下一版候选 `NEXT_CANDIDATES.md`. 状态看 `docs/PROGRESS.md` 16 行.

## 2026-12-23 — 本地改、审、过闸完成, 未发版

- 授权: 主人在协调方待办项上答复「现在准备现在做」(经转达; 只在本地改和审, 发版另外问). 收哪些、怎么改由协调方裁定 (bot 受托代裁).
- 知识库改了 6 个文件 (相对 `kb-2026.11.28`; 数字用 `git diff --stat kb-2026.11.28 HEAD -- knowledge_base` 复查):
  - `VARIABLE_INDEX.md` 全量重新生成, 630 行; 与生成器输出逐字节相同.
  - `ROUTING.md` 11 行、`INDEX.md` 2 行: 指错或说错的指针.
  - `domains/MK/examples.md` 2 格 en dash; `domains/CE/examples.md` 2 行标签; `model/06_relationship_datasets.md` 1 格.
- PDF 笔误登记表 274 → 276 行 (`KB16 SUPPQUAL N-1` = K-1, `KB16 CP N-1` = O71 ①), `B-MK T-1` 随 en dash 同步.
- O65 (PP 重复指针) 做了又撤回: 删掉会让 6 条原子回退. 归档 `evidence/failures/step_05_attempt_1.md`.
- 审: writer `executor` → reviewer `code-reviewer` 首轮 CONDITIONAL (发现 4 行原有的错误说法), 改后增量 PASS; 规则 A 抽检 `verifier` 40 行 0 错.
- 闸: 旧基线回退 0; 台账逐字节不变; T0 基线重建, 13 个变异全部符合预期; live docs 42 (= 基线). 数字见 `evidence/checkpoints/step_05_gates.md`.
- 没做 (等主人定): 合并、推送、KB tag、Release、README 徽章、`releases/`、通知 sdtm-rag.

## 2026-12-23 — 发版 `kb-2026.12.23`

- 授权: 主人在协调方待办项上答复「发版并更新两个站」「四个平台包这次不重做」(经协调方任务转达). 协调方说明: 「两个站」指 sdtm-rag 的两个问答站, 不含知识库网站.
- 检索影响: sdtm-rag 用提交 `f545031` 的知识库在本机预跑 (本仓没有重跑; 预跑报告尚未公开): CDISC 140 题两档逐题没有下降; 另一套题集有 1 题按预登记的字面标准未过, 查明是近似检索自身的波动 (旧知识库上同一题也掉过); 预跑没有发现需要退回 K-3 改法 2 的理由, 最终以它「KB 更新」时的正式检索闸为准.
- 发版提交只改文档: README{,_CN} 的徽章与「当前」版本, `docs/`、`.work/` 里的状态. `knowledge_base/` 从 `f545031` 起没有改动 (`git diff --stat f545031 HEAD -- knowledge_base` 为空).
- 平台包没有重做: `releases/v1.6/` 仍由 `kb-2026.11.28` 生成, 里面是旧的变量索引与旧的指针.
- 「重跑索引生成器并比对」已在 MANIFEST Chain D, 不用再补; 发版前重跑, 输出与 `VARIABLE_INDEX.md` 逐字节相同.
- 没做: sdtm-rag 的「KB 更新」(另行处理); 知识库网站 (`web/`) 没有改, 首页与页脚仍显示 `kb-2026.11.28`, 要不要改由协调方另问主人.
- 本条写在推送之前; 推送、标签、Release 的实际结果以两个远端和 GitHub Release 页为准.

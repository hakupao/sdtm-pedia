# Worklog — 15 知识库三处疑点核对 (K-1 / K-2 / K-3)

> 入口: `.work/15_kb_spot_check/CHECK_RECORD.md` (记录) + `evidence/review_verifier.md` (独立复核原文)。Tier 1, 没有 `_progress.json`; 状态看 `docs/PROGRESS.md` 15 行。

## 2026-12-22 — 核对完成, 记录合入 main 并注册 (Chain C)

- 来源: 下游 sdtm-rag 2026-11-29 抽检记下的三处疑点; 主人 2026-12-22 同意做只读核对。核对与记录由另一个会话在分支 `kb-check/2026-12-22-k1-k3` 上完成 (提交 `84a0d557`、`ce9afb08`), 本条记合入与注册。
- 结论 (详见记录 §1): 三处都对过原文并经独立复核 (规则 D, `verifier`); 知识库正文未改。
  - K-1 SUPPQUAL 示例 1 第 2 行 QORIG Derived + QEVAL SPONSOR: 原文如此 (知识库 = PDF, PDF 的规则与示例字面不合); 记为观察项 O72。
  - K-2 ch08 正文「COMBO 1」与同例表格 COMBO1: 原文如此, 此前已裁定照录。
  - K-3 `VARIABLE_INDEX.md` 里 RFSTDTC / RFENDTC 的 Type = DateTime, DM spec 是 Char: 派生的变量索引过期 (Tier B 改了 spec 之后没重生成), 现仍是旧值。
- 合入: `git merge --ff-only kb-check/2026-12-22-k1-k3` (main `7a9013af` → `ce9afb08`, 快进), 之后 `git branch -d` 删本地分支。
  - `git diff --name-status 7a9013af ce9afb08` → 3 个文件: `M .work/10_tier_b_repair/work/out_of_scope_findings.md` (末尾加 O72 一行)、`A .work/15_kb_spot_check/CHECK_RECORD.md`、`A .work/15_kb_spot_check/evidence/review_verifier.md`
  - `git diff --shortstat 7a9013af ce9afb08 -- knowledge_base releases web tools` → 空 (没有碰)
  - `python3 tools/check_links.py 2>&1 | grep 'live docs'` → 合入前后都是 live docs 42 (= 基线)
- 注册 (Chain C): 本文件 + `INDEX.md` 两处; `docs/PROGRESS.md` 加 15 行与子板指针; `.work/MANIFEST.md` 目录树与对照表各一条; `.work/AGENT_GUIDE.md` phase 入口表加一行。`CHECK_RECORD.md` 头部加一行合入补记 (正文是另一个会话的记录, 其余不改)。
- 裁定现状 (2026-12-22):
  - K-1: **主人已定 A, 知识库不动**。主人在协调方待办项「知识库三处疑点对照 PDF 核对」上的选项回复, 经协调方消息转达; 问题、回答、选项 A 原文逐字登记在 `CHECK_RECORD.md` §6 第 1 条后。知识库正文未动, 没有加 KB note; 抽检口径由下游 sdtm-rag 在重抽之前登记。
  - K-3: 改法由协调方定, 先等 sdtm-rag 确认它是否读索引的 Type / CT 列; 确认之前不重新生成索引、不发版。
  - 候选清单 (记录 §5) 与「要不要进 PDF 笔误登记表」: 留到真要出下一版知识库时再定 (协调方裁定, bot 受托代裁)。
- 现状核对 (可复跑):
  - `sed -n '430,431p' knowledge_base/VARIABLE_INDEX.md` → 两行 Type 列仍是 `DateTime`
  - `grep -n -A3 '^### RFSTDTC' knowledge_base/domains/DM/spec.md | grep -i type` → `**Type:** Char`
  - `git diff --shortstat kb-2026.11.28 HEAD -- knowledge_base` → 空 (知识库自该 tag 以来没有改动)

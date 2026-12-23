# .work/ MANIFEST — 文件清单与变更链

> **AI 工作入口** — 新 session 先读 `.work/AGENT_GUIDE.md` (一页纸), 再回本文件查结构 + 链路.
> 最后更新: 2026-11-25 (拆仓: RAG 迁出; 布局重组 R2)
> **2026-11-25 布局变更 (R2)**: `milestones/` 解散 — `release` → 顶层 `releases/`; 06_deep_verification / ai_platforms / jp_delivery / archive → `archive/{deep_verification,ai_platforms,jp_delivery,legacy}/`. 对照表 `../docs/PATH_MAP.md`. archive/ 与 .work/ phase 目录内的历史正文中的 `milestones/` 路径故意未改.
> **2026-07-21 布局变更 (restructure v3)**: `branches/` 解散 — 06_deep_verification / jp_delivery / ai_platforms / release / archive 收进 `milestones/`。历史文档 (worklog 正文 / closed checkpoint / release 内部 / superpowers 已执行 spec·plan) 中的 `branches/`、顶层 `ai_platforms/`·`release/`·`archive/` 均为旧布局, 故意未改。

本文件只列**文件结构 + 变更链 + Key Paths 指针**. 当前进度看 `docs/PROGRESS.md`. 历史细节看 `.work/meta/worklog/INDEX.md` (按 phase 拆分).

---

## 变更链 (Change Chains)

修改某文件后, **必须沿链检查并更新所有关联文件**. 每个链有触发条件 + 一条更新路径.

### Chain A: 验证进度链

**触发**: 验证步骤完成、发现问题、步骤状态变更

```
03_verification/plan.md              ← 更新步骤状态
  ↓
03_verification/results/step*.md     ← 添加详细验证结果
  ↓
03_verification/issues_found.md      ← 汇总问题（如有）
  ↓
meta/findings.md                     ← 全局质量问题记录
  ↓
meta/worklog/phase03_verification.md ← 记录工作内容
  ↓
progress.json                        ← 更新程序化进度
  ↓
../docs/PROGRESS.md                  ← 更新面向读者的进度看板
```

### Chain B: 工作日志链

**触发**: 任何阶段性工作完成

```
meta/worklog/phase{NN}_xxx.md        ← 按 phase 记录做了什么
  ↓
{相应 phase 的} _progress.json        ← 更新状态字段
  ↓
../docs/PROGRESS.md                  ← 更新看板
```

### Chain C: 新阶段启动链

**触发**: 开始新的工作阶段

```
0N_xxx/ (新目录)                     ← 创建工作文件
  ↓
meta/worklog/phase{NN}_xxx.md        ← 记录启动 (新建文件 + 加进 INDEX.md)
  ↓
../docs/PROGRESS.md                  ← 更新看板
  ↓
MANIFEST.md (本文件)                  ← 注册新目录到下方目录结构表
```

### Chain D: 溯源链

**触发**: knowledge_base/ 内容变更

```
knowledge_base/ 文件变更
  ↓ 改过任何 domains/*/spec.md 的批次, 收尾时重跑索引生成器并比对 (见下)
  ↓
meta/mapping.md                      ← 更新源文件→产出映射 (如有新源)
  ↓
../docs/TRACEABILITY.md              ← 更新溯源矩阵
  ↓
meta/worklog/phase0N_xxx.md          ← 记录变更
```

**改了 `spec.md` 的批次, 收尾加一步** (`VARIABLE_INDEX.md` 由脚本从 63 个 `spec.md` 生成, 不重跑就会过期):

1. 先输出到临时文件 (不带参数会直接覆盖知识库里的索引): `python3 .work/04_optimization/scripts/generate_variable_index.py <临时文件>`
2. 比对: `python3 -I .work/16_kb_next/scripts/index_diff.py knowledge_base/VARIABLE_INDEX.md <临时文件>` — 每一类差异都要能说出是哪处 `spec.md` 改动带来的, 「CT 其他」与「与 spec 不符」须为 0. 脚本断言报错 = 出现了它没见过的差异形态, 要逐行看.
3. 除日期行外有差异 → 把临时文件原样落盘 (不手改), 与本批一起过审、一起提交; 没有差异 → 不动, 免得只改日期.

> RAG 索引侧的溯源/切分问题归 RAG 仓 (独立的公开仓 `hakupao/sdtm-rag`) 维护, 本链只管 KB 侧。KB push 后到 sdtm-rag 仓说「KB 更新」bump submodule。

### Chain E: 方案变更链

**触发**: 项目方案/架构调整

```
00_planning/*.md                     ← 修改方案文档
  ↓
meta/worklog/phase00_planning.md     ← 记录决策变更
  ↓
../docs/PROGRESS.md                  ← 如影响阶段则更新
  ↓
../README.md / ../README_CN.md       ← 如影响项目描述则更新
```

### Chain J: 日本同事交付链 (archive/jp_delivery/, iTMS 様 納品) — ⏸ CLOSED 冻结 2026-06-15

> **本链已停用**: jp_delivery (日语提交产物) 线收口冻结 (用户决策, 以后不再更新), 故本链不再触发. 以下定义仅历史保留.

**触发** (历史): `archive/jp_delivery/` 配下任何文件修改

```
archive/jp_delivery/PLAN.md / EXECUTION_PLAN.md          ← 規範改訂
  ↓ archive/jp_delivery/_progress.json (Tier 2 schema)
  ↓ archive/jp_delivery/CHANGELOG.md
  ↓ archive/jp_delivery/glossary/{term_blacklist,term_mapping}.yml  (用語規律変更時)
  ↓ archive/jp_delivery/templates/style_guide.xlsx                  (配色/フォント変更時)
  ↓ .work/MANIFEST.md                                   (入口登録 + Quick Ref)
  ↓ .work/meta/worklog/phase_jp_delivery.md             (作業記録)
  ↓ ../CLAUDE.md Key Paths                              (新規 Key Path のみ)
```

下流 (J'): `EXECUTION_PLAN.md` 改訂時は `prompts/`, `failures/`, `scripts/` 整合性を確認.

---

## 计划导航 (Plan Map)

各 phase 主计划文件入口 + 依赖关系. **状态看 `docs/PROGRESS.md`**, 本图只显示结构.

```
03_verification/plan.md ── Phase 5 验证主计划
│
├─→ Step 0~3.6 详细验证结果在 results/
├─→ repair_plan.md ── Issue 2 修复 (派生)
│   └─→ followup_plan.md ── M1~M5 残余风险
└─→ Step 4 汇总报告 (results/step4_summary_report.md)

04_optimization/retrieval_optimization.md ── Phase 6 检索优化
     P0~P3 任务清单, 前置 = Phase 5 完成

(Phase 7 RAG+KG: 独立公开仓 `hakupao/sdtm-rag`; 拆仓过程记录在 sdtm-rag 仓)

../archive/deep_verification/PLAN.md ── 字面级 PDF→KB 深审 (旁枝)
     P1-P7 全 COMPLETE 2026-05-12 (coverage 99.02%, Issues 5-16 修复). multi_session/ 含 batch/round kickoff.


07_website/phase{6,7,8}/PLAN.md ── 公开站点 (closed)
     prod sdtm-pedia.pages.dev. handoffs 在 meta/website_phase*_handoff_*.md.

../archive/ai_platforms/ ── Phase 6.5 AI 平台部署 (旁枝) — 2026-06-15 冻结, 历史只读 (v1.4 及以前)
     README.md / SYNC_BOARD.md / retrospectives/.

13_platforms_refresh/ ── 多平台部署 v1.5 刷新 (2026-12-10 解冻; Tier 3)
     PLAN.md / _progress.json / trace.jsonl / evidence/ / failures/ / OWNER_CHECKLIST.md / RETROSPECTIVE.md.
     产物: ../releases/v1.5/ (4 种平台部署包; claude_skill/ 目录保留但未发布) + ../tools/build_claude_skill.py + web/ 平台页.

14_platforms_kb_refresh/ ── 四平台包按 kb-2026.11.28 重生, v1.6 (2026-12-18 已发布; Tier 2)
     PLAN.md / _progress.json / evidence/ / failures/ / work/ (sandbox.sh + regen.sh + patch_scripts.py 等) / TEST_PLAN.md / RETROSPECTIVE.md.
     产物: ../releases/v1.6/.

15_kb_spot_check/ ── 知识库三处疑点核对 K-1 / K-2 / K-3 (2026-12-22; Tier 1, 只读核对)
     CHECK_RECORD.md / evidence/review_verifier.md. 知识库正文未改; 观察项 O72 记在 10_tier_b_repair/work/out_of_scope_findings.md.

16_kb_next/ ── 下一版知识库的准备 (2026-12-23 随 `kb-2026.12.23` 发版; Tier 2)
     PLAN.md / _progress.json / evidence/ / subagent_prompts/ / scripts/ (指针核对 / 索引比对 / Tier B 沙箱) / RETROSPECTIVE.md / NEXT_CANDIDATES.md (再下一版的候选) / REPORT.md.

../archive/jp_delivery/ ── iTMS 納品旁枝 (Chain J) — ⏸ CLOSED 冻结 2026-06-15
     线收口不再更新; 停于 P0 2/4 + 01 v1.1-draft. 历史只读 PLAN.md + EXECUTION_PLAN.md.
```

---

## 目录结构

```
.work/
├── AGENT_GUIDE.md           ← 一页纸 agent 进入指引 (优先读)
├── MANIFEST.md              ← 本文件 (结构 + 链路)
├── 00_planning/             ← Phase 0: 分析与方案设计
├── 01_generation/           ← Phase 1: xlsx 自动生成 (scripts/)
├── 02_indexing/             ← Phase 2: PDF 页码索引 (page_index.json)
├── 03_verification/         ← Phase 5: 全量验证 (plan + issues + results/ + scans/ + rescan/)
├── 04_optimization/         ← Phase 6: 检索优化 (P0-P2 完成)
├── (06_deep_verification/ 已迁移 → ../archive/deep_verification/)
├── 07_website/              ← Phase 6-8 公开站点 (closed)
├── 10_tier_b_repair/        ← 06 deferred Tier B 内容补修 (Tier 3)
├── refactor_v1/             ← 项目重构 v1 (临时, 段 3 close 后归档)
└── meta/
    ├── worklog/             ← 工作日志 (按 phase 拆分, INDEX.md 入口)
    ├── retrospective.md     ← 阶段性反思 + 四条预防规则 ⚑ 必读
    ├── mapping.md           ← 源文件→产出映射
    ├── findings.md          ← 质量问题全局记录
    ├── notes/               ← 工作笔记类
    └── *_handoff_*.md       ← 段间 / phase 间 handoff 记录
```

## Phase 编号映射

| .work/ 目录 | 项目 Phase | 说明 |
|-------------|-----------|------|
| `00_planning/` | Phase 0 | 分析与方案设计 |
| `01_generation/` | Phase 1 | xlsx 自动生成 spec.md + terminology |
| `02_indexing/` | Phase 2 | PDF 页码索引 |
| *(无 .work/ 目录)* | Phase 3-4 | PDF 提取, 直接写 knowledge_base/ |
| `03_verification/` | Phase 5 | 全量验证 |
| `04_optimization/` | Phase 6 | 检索精度优化 (P0-P2 完成) |
| *(`../archive/ai_platforms/`)* | Phase 6.5 | AI 平台部署 (2026-06-15 冻结; 历史只读) |
| `13_platforms_refresh/` | 13 | 多平台部署 v1.5 刷新 (2026-12-10 解冻) |
| `14_platforms_kb_refresh/` | 14 | 四平台包按 kb-2026.11.28 重生 (v1.6, 已发布) |
| `15_kb_spot_check/` | 15 | 知识库三处疑点核对 (只读核对, 知识库正文未改) |
| `16_kb_next/` | 16 | 下一版知识库的准备 (变量索引重新生成 + 指针修正 + 小改) |
| `05_rag_kg/` | Phase 7 | RAG + KG → 已拆到 sdtm-rag 仓 (2026-11) |
| `(→ ../archive/deep_verification/)` | 06 (旁枝) | 字面级 PDF→KB 深审 (COMPLETE) |
| `07_website/` | 07 Website | sdtm-pedia 公司发布版静态网站 (closed) |

---

## Quick Reference (核心入口指针)

详细路径速查见 `.work/AGENT_GUIDE.md` + `CLAUDE.md` Key Paths. 本表只列入口级.

| 找什么 | 去哪 |
|--------|------|
| 当前进度看板 | `docs/PROGRESS.md` (唯一状态源) |
| RAG+KG 问答服务 (已拆仓) | 独立公开仓 `hakupao/sdtm-rag` |
| 历史工作日志 | `meta/worklog/INDEX.md` → 各 phase 文件 |
| 完整方案 | `00_planning/restructure_plan.md` |
| 验证状态 | `03_verification/plan.md` |
| Domain 页码 | `02_indexing/page_index.json` |
| 源→产出映射 | `meta/mapping.md` |
| 质量问题 | `meta/findings.md` |
| AI 工作四条规则 | `meta/retrospective.md` ⚑ 必读 |
| 06 Deep Verification | `../archive/deep_verification/PLAN.md` + `multi_session/` |
| Phase 6.5 总览 (CLOSED 冻结) | `../archive/ai_platforms/README.md` + `SYNC_BOARD.md` (只读) |
| Phase 6.5 范本 (CLOSED) | `../archive/ai_platforms/_template/README.md` |
| 07 Website 入口 | `07_website/phase{6,7,8}/PLAN.md` |
| archive/jp_delivery/ 入口 (CLOSED 冻结) | `../archive/jp_delivery/PLAN.md` + `EXECUTION_PLAN.md` (只读) |
| 重构 v1 | `refactor_v1/PLAN.md` |
| Tier B 补修 | `10_tier_b_repair/PLAN.md` + `inventory.md` |
| 发布包 (v1.0-v1.5 冻结; v1.6 现行) | `../releases/v1.{0-6}/` |
| 新旧路径对照 | `../docs/PATH_MAP.md` |

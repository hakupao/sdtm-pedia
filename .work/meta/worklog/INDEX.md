# Worklog Index — 按 phase 拆分入口

> 本目录为 `.work/meta/worklog.md` 重构后产物 (refactor v1 段 2 close 2026-05-06). 原单文件 2498 行已按以下方式拆分:
>
> - **历史段 (frozen)**: `historical_2026_04.md` — 原 worklog.md 的 lines 207-1936, 涵盖 Phase 0-4 generation + Phase 5 verification + Phase 6 P0-P2 + Phase 7 design + Phase 6.5 Claude/NotebookLM. 不再写入.
> - **活跃 phase 文件**: 按主题拆分, 新 entry append 到对应文件.
> - **元数据**: `_meta.md` — 原 worklog.md 的 header (恢复指引 + 项目参数 + 执行阶段 + 工作记录 H1).

## 文件清单

| 文件 | 主题 | 行数 | 最新 entry | 写入策略 |
|------|------|------|------------|----------|
| `_meta.md` | 恢复指引 + 项目参数 + 执行阶段总览 | 206 | (元数据) | 仅在阶段总览变化时改 |
| `historical_2026_04.md` | Phase 0-4 + Phase 5 + Phase 6.5 + Phase 7 design (frozen) | 1738 | 2026-04-28 | **不要 append**, frozen 历史 |
| `phase06_deep_verification.md` | 06 字面级 PDF→KB 深审 (P1 close + P2 进行中) | 448 | 2026-05-05 | 06 round/batch close 时 append |
| `phase07_website.md` | 07 公开发布版站点 (sdtm.bojiangz.com / sdtm-pedia.pages.dev) | 141 | 2026-12-22 | 07 phase close 时 append (Phase 6-11 closed; 2026-12-10 改版已上线; 12 对外内容审查本仓条目, 已合入并上线; 2026-12-22 看板对账) |
| `phase_07_release.md` | 07 Release v1.0 + v1.1 (公司发布版 release/) | (new) | 2026-05-15 | release cut 时 append |
| `phase_jp_delivery.md` | docs/jp/ iTMS 様 納品 (Chain J) | 98 | 2026-06-15 | **FROZEN** — 线 CLOSED 冻结, 不再 append |
| `phase10_tier_b_repair.md` | 10 Tier B 内容补修 (T2 60 批 + 全库扫描) | 77 | 2026-12-22 | T 阶段 close 时 append (已完成 2026-11-28; 2026-12-22 补记 M-11 追认两条) |
| `phase13_platforms_refresh.md` | 13 多平台部署刷新 (v1.5, 2026-12 解冻; 2026-12-10 上线) | 77 | 2026-12-22 | 已收口; 重生四包已由 14 完成, Claude Skills 压缩与 GPT→plugin 搁置 (主人 2026-12-22), 重启时 append |
| `phase14_platforms_kb_refresh.md` | 14 四平台包按 kb-2026.11.28 重生 (v1.6, 2026-12-18 发布) | (new) | 2026-12-18 | 实测 / 发布时 append |
| `phase15_kb_spot_check.md` | 15 知识库三处疑点核对 K-1 / K-2 / K-3 (只读核对, 知识库正文未改) | 39 | 2026-12-23 | 裁定落地 (下一版知识库执行 K-3 全量重新生成等) 时 append |
| `phase16_kb_next.md` | 16 下一版知识库的准备 (索引重新生成 + 指针修正 + 小改; 随 `kb-2026.12.23` 发版) | 26 | 2026-12-23 | 下游更新或补记时 append |
| `phase_meta_refactor.md` | refactor v1 段 1/2/3 (Chain REFACTOR-v1) | (生成) | 2026-05-06 | 段 close 时 append, 段 3 close 后可归档 |

## 按 Phase 反向查找

| 项目 Phase | 主要文件 | 备注 |
|------------|----------|------|
| Phase 0 (planning) | `historical_2026_04.md` | 早期方案, frozen |
| Phase 1 (generation) | `historical_2026_04.md` | xlsx 自动生成, frozen |
| Phase 2 (indexing) | `historical_2026_04.md` | PDF 页码索引, frozen |
| Phase 3-4 (extraction) | `historical_2026_04.md` | PDF 提取, frozen |
| Phase 5 (verification) | `historical_2026_04.md` | Step 0-4 + Issue 2/3/4 修复, frozen |
| Phase 6 (optimization) | `historical_2026_04.md` | P0-P2 完成, frozen; P3 → Phase 7 |
| Phase 6.5 (AI 平台部署) | `historical_2026_04.md` + `phase_07_release.md` | 2026-06-15 冻结 (4 平台 signed-off + Release v1.4); 2026-12-10 解冻后的记录在 `phase13_platforms_refresh.md` (v1.5) 与 `phase14_platforms_kb_refresh.md` (v1.6), 均已上线 |
| Phase 7 (RAG + KG) | `historical_2026_04.md` | 设计记录 (frozen); 实现已拆到独立公开仓 `hakupao/sdtm-rag` |
| 06 旁枝 (Deep Verification) | `phase06_deep_verification.md` | P7 COMPLETE 2026-05-12 |
| 07 旁枝 (RAG+KG) | (已迁出) | RAG 问答服务已拆到独立的公开仓 `hakupao/sdtm-rag`; worklog 在该仓 `docs/worklog/phase_07_rag_kg.md` |
| 07 旁枝 (Website) | `phase07_website.md` | Phase 6/7/8/9/10/11 closed |
| 07 Release (公司发布) | `phase_07_release.md` | **CLOSED 冻结** — v1.0-v1.4 全 closed (tag v1.4-company-release) |
| docs/jp 旁枝 | `phase_jp_delivery.md` | **CLOSED 冻结** 2026-06-15 — 停于 P0 2/4 + 01 v1.1-draft |
| 10 旁枝 (Tier B 补修) | `phase10_tier_b_repair.md` | 完成 2026-11-28 (标签 `kb-2026.11.28`) |
| 11 旁枝 (README 作品展示改版) | `phase07_website.md` | 2026-12-10 两条 (README 改版完成 / 合入 main); 目录 `.work/11_readme_redesign/` |
| 12 旁枝 (对外内容审查) | `phase07_website.md` | 2026-12-10 两条 + 2026-12-22 补记; 没有 `.work/` 目录, 审查清单不入库 |
| 13 旁枝 (多平台部署刷新 v1.5) | `phase13_platforms_refresh.md` | v1.5 已上线 2026-12-10 |
| 14 旁枝 (四包按新 KB 重生) | `phase14_platforms_kb_refresh.md` | v1.6 已发布并上线 2026-12-18 |
| 15 旁枝 (知识库三处疑点核对) | `phase15_kb_spot_check.md` | 核对完成 2026-12-22, 知识库正文未改 |
| 16 旁枝 (下一版知识库的准备) | `phase16_kb_next.md` | 已发版 2026-12-23 (标签 `kb-2026.12.23`) |
| refactor v1 (临时) | `phase_meta_refactor.md` | 段 2 close 2026-05-06 |

## 写入约定

1. **新 entry 格式**: `## YYYY-MM-DD <topic> <verb>` (H2), 内部用 H3 列细节
2. **大事件 (cycle close, milestone)** 单独成条
3. **小修小补** 可合并到当日条目末尾
4. **不要往 `historical_2026_04.md` 写** — 它是 frozen 历史, 改它会破坏溯源
5. **链路同步** 见 `.work/MANIFEST.md` Chain B

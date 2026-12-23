# 进度看板

> **唯一进度状态源**. 历史细节看 `.work/meta/worklog/INDEX.md`. 文件结构看 `.work/MANIFEST.md`. 一页纸入门看 `.work/AGENT_GUIDE.md`.
> 最后更新: 2026-12-23 (16 随标签 `kb-2026.12.23` 发版, 含 15 的 K-3; 平台包没有重做; 下游 sdtm-rag 待更新)

---

## 状态总览

| Phase | 状态 | 当前活动 | 下一步 / 阻塞 |
|-------|------|----------|---------------|
| **Phase 0** 方案设计 | ✅ 完成 | — | — |
| **Phase 1** xlsx 自动生成 | ✅ 完成 | — | — |
| **Phase 2** PDF 页码索引 | ✅ 完成 | — | — |
| **Phase 3-4** PDF 提取 | ✅ 完成 | 293 md / 63 域 | — |
| **Phase 5** 全量验证 | ✅ 完成 | Step 0-4 全过 | — |
| **Phase 6** 检索优化 | ✅ 完成 (P0-P2) | — | P3 → 已合并到 Phase 7 |
| **Phase 6.5** AI 平台部署 | ✅ 完成 (解冻后 v1.5 / v1.6 均已上线) | 2026-06-15 冻结 (终态 v1.4); 2026-12-10 主人决定解冻: ChatGPT GPT 退役 / Gemini Gems 由 skills 取代 / NotebookLM 更名, 原教程失效 → 见 13 旁枝 (v1.5, 2026-12-10 上线) 与 14 旁枝 (v1.6, 2026-12-18 上线) | 历史只读 `archive/ai_platforms/` + `releases/v1.{0-4}/` |
| **Phase 7** RAG + KG | ↗ 已拆仓 | 独立公开仓 `hakupao/sdtm-rag` | — |
| **06 旁枝** Deep Verification | ✅ 完成 | P1-P7 全 PASS ★★ (coverage 99.02%, Issues 5-16 repaired, P7 content error 3.3%, RETROSPECTIVE.md 归档) | `archive/deep_verification/RETROSPECTIVE.md` |
| **07 旁枝** Website | ✅ 已上线 (2026-12-10) | Phase 6-11 closed; 2026-12-10 落地页按方案 A 改版两轮 (作品展示 + 63 域 + 评测 + 作者; 四平台降为 `/platforms/`), 已合入 main, Cloudflare Pages 上线, 主域 sdtm.bojiangz.com | 12 对外内容审查的修改已合入 main 并上线 (2026-12-22 核对); 记录 `.work/meta/worklog/phase07_website.md` |
| **10 旁枝** Tier B 内容补修 | ✅ 完成 (2026-11-28, 标签 `kb-2026.11.28`) | T0-T4 全过: 范围内 174 节残留 0; 过闸口径 99.27% (strict 95.58%, 内容指标 90.62%); KB 改 193 文件; 改台账三批 83 条; 总闸 PASS (attempt 3 + 两次 delta) | 下游 sdtm-rag 已钉 `kb-2026.11.28` (2026-12-22 核对: 其 `vendor/sdtm-pedia` 指向 `b2bd8376` = 该 tag); M-11 主人已追认 (2026-12-22, 经协调方待办项转达); 已知局限与后续项见 `.work/10_tier_b_repair/RETROSPECTIVE.md` |
| **11 旁枝** README 作品展示改版 | ✅ 已上线 (2026-12-10) | README{,_CN} 与 sdtm-rag 统一视觉 (横幅 / 徽章 / 章节顺序 / 亮暗截图 / 社交预览); 内部细节迁 `docs/REFERENCE{,_CN}.md`; 已合入 main | GitHub 设置 (topics / 社交预览) 已设 (2026-12-22 核对: 15 个 topics 与建议清单一致, 已用自定义社交预览图); 记录 `.work/11_readme_redesign/README.md` |
| **12 旁枝** 对外内容审查 | ✅ 已合入并上线 (2026-12-22 核对) | 2026-12-10 审查清单中属于本仓的条目已改; 提交 `038d3519` `a986b443` `e4f84337` `d309d1a4` 均在 main 历史中并已推送; 线上 sdtm.bojiangz.com 已带上这些改动 (guide 页存档横幅的文案其后被 13 / 14 改写) | 清单「需要主人决定」的 6 条均已于 2026-12-10 处理, 记录在协调方的待办项; 清单不入库, 存于协调方的待办项附件; 记录 `.work/meta/worklog/phase07_website.md` |
| **13 旁枝** 多平台部署刷新 (v1.5) | ✅ 已上线 (2026-12-10) | 四种部署 (Claude Projects / ChatGPT Projects / Gemini Skills / Gemini Notebook) 教程三语重写并按主人账号实测回改; `releases/v1.5/` (沿用 v1.4 文件 = KB 2026-05-22); 已合入 main; GitHub Release v1.5 (标签指 `7a148406`, 4 个 ZIP); 站点平台页 4 个下载链接已上线; Claude Skills 因 claude.ai skill ZIP 上限 200 文件 (本包 297) 撤下, 目录保留不发布 | 主人可选: OWNER_CHECKLIST C5 / D5 (需第二个账号); E2-E4 的操作路径已由 14 的 v1.6 实测走通 (免费档条件未测); F3: tag `v1.5` 已有, 未另打 `v1.5-company-release`; 后续: 按当前 KB 重生四平台包已由 14 旁枝完成 (v1.6, 2026-12-18); 搁置 (主人 2026-12-22 决定先不做): Claude Skills 压到 ≤200 文件、GPT→plugin 迁移; 复盘 `.work/13_platforms_refresh/RETROSPECTIVE.md` |
| **14 旁枝** 四平台包按 kb-2026.11.28 重生 (v1.6) | ✅ 已上线 (2026-12-18) | `releases/v1.6/` 由 kb-2026.11.28 重生; Gemini 04 全文修订 + 指令对齐; 四平台实测 16/16; 已合入 main; GitHub Release v1.6 (标签指 `cd48c78e`, 4 个 ZIP, 未设 Latest); 站点平台页 4 个 v1.6 下载链接已上线, sha256 核对一致 | 可选: Claude 09/10 h2/h3 分组标题; Claude 09 修复上平台复测; 复盘 `.work/14_platforms_kb_refresh/RETROSPECTIVE.md` |
| **15 旁枝** 知识库三处疑点核对 (K-1 / K-2 / K-3) | ✅ 核对完成 (2026-12-22) | 下游 sdtm-rag 抽检记下的三处疑点都对过原文并经独立复核 (规则 D); 知识库正文未改: K-1 (SUPPQUAL 示例 QORIG Derived + QEVAL SPONSOR) 与 K-2 (ch08 「COMBO 1」/ COMBO1) 原文如此, K-3 (`VARIABLE_INDEX.md` 里 RFSTDTC / RFENDTC 的 Type) 是派生的变量索引过期 (核对当时没有改); K-1 另记为观察项 O72; 记录已合入 main | K-1 主人已定 A (2026-12-22: 知识库不动; 抽检口径由下游 sdtm-rag 在重抽之前登记); K-3 的改法已裁定为全量重新生成索引 (2026-12-22 协调方裁定, bot 受托代裁, 主人可推翻; sdtm-rag 已回答它不解析索引的 Type / CT 列), 2026-12-23 已随 16 执行并发版 (`kb-2026.12.23`); 候选清单与登记表两点也已裁定并在 16 执行; 记录 `.work/15_kb_spot_check/CHECK_RECORD.md` |
| **16 旁枝** 下一版知识库的准备 | ✅ 已发版 (2026-12-23, 标签 `kb-2026.12.23`) | 6 个知识库文件: 变量索引全量重新生成 (630 行), `ROUTING.md` / `INDEX.md` 13 行指错的指针, MK / CE / model 06 小改; 笔误登记 276 行; 审查 PASS, 抽检 40 行 0 错, T0 基线已重建 | 下游 sdtm-rag 还没有钉到这个标签, 由它那边另做「KB 更新」; 四个平台包没有随这一版重做 (主人 2026-12-23 决定), `releases/v1.6/` 仍对应 `kb-2026.11.28`; 知识库网站没有改, 仍显示 `kb-2026.11.28`, 待主人定; 再下一版的候选 `.work/16_kb_next/NEXT_CANDIDATES.md`; 记录 `.work/16_kb_next/PLAN.md` |
| **refactor v1/v2/v3** 项目重构 | ✅ 完成 | v1 段1-3 (2026-05-11) · v2 release 提顶层 (2026-05-11) · v3 branches→milestones (2026-07-21) · **R2 milestones→releases+archive (2026-11-25)** | `docs/PATH_MAP.md` |

**图例**: ✅ 完成 · 🟢 进行中 · ⏸ 待启动 · 🔴 阻塞

---

## RAG+KG 问答服务

RAG 问答服务已拆到独立的公开仓 [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag) (2026-11), 其进度/milestone/证据在该仓维护; 拆仓过程记录在 sdtm-rag 仓。

---

## 数据指标速查

| 指标 | 值 | 来源 |
|------|----|----|
| 知识库 md 文件数 | 293 | `knowledge_base/` |
| 覆盖 domain 数 | 63 | 同上 |
| 06 累计 md_atoms | **10,435** ★★ | `archive/deep_verification/md_atoms.jsonl` (P2 B-03c 収官 COMPLETE) |
| 06 P2 B-03c 进度 | **143/143 = 100%** ★★ | P2 B-03c CLOSED 2026-05-11 |
| 06 P2 file coverage | **141/141 = 100%** ★★ | P2 B-03c CLOSED 2026-05-11 |
| 06 P2 domain coverage | **63/63 = 100%** ★★ | P2 B-03c CLOSED 2026-05-11 |
| 06 累计 pdf_atoms | 12487 | P1 CLOSURE (2026-04-29) |
| Phase 6.5 Claude v2.6 | 24/24 A/B PASS, 0 衰减, capacity 77% (历史) | `archive/ai_platforms/claude_projects/dev/test_results.md` |
| 13 Claude Skill 本机自测 (未发布) | 3/3 (Claude Code 2.1.341, 2026-12-10); claude.ai 上传超 200 文件上限失败 | `.work/13_platforms_refresh/evidence/step_07_skill_selftest.md` |
| Phase 6.5 NotebookLM smoke v4 R1 | 15/17 strict PASS (88.2%) | `archive/ai_platforms/notebooklm/dev/evidence/smoke_v4_results.md` |
| 07 Website prod | sdtm.bojiangz.com (同一构建也在 sdtm-pedia.pages.dev) | 主域 2026-12-10 定 |
---

## 详细子板

详细历史进度、reviewer reports、commit 链等见对应 phase 子文件:

- 06 旁枝 → `.work/meta/worklog/phase06_deep_verification.md` + `archive/deep_verification/_progress.json`
- 07 旁枝 → `.work/meta/worklog/phase07_website.md` + `.work/07_website/phase{6,7,8,9}/PLAN.md`
- Phase 6.5 多平台部署 (2026-06-15 冻结, 历史只读) → `archive/ai_platforms/SYNC_BOARD.md` + `retrospectives/` + `releases/v1.{0-4}/`
- 13 多平台部署刷新 (2026-12-10 解冻) → `.work/13_platforms_refresh/PLAN.md` + `releases/v1.5/`
- 14 四平台包按新 KB 重生 (v1.6 已发布) → `.work/14_platforms_kb_refresh/PLAN.md` + `releases/v1.6/`
- 15 知识库三处疑点核对 → `.work/15_kb_spot_check/CHECK_RECORD.md` + `.work/meta/worklog/phase15_kb_spot_check.md`
- 16 下一版知识库的准备 → `.work/16_kb_next/PLAN.md` + `.work/meta/worklog/phase16_kb_next.md`
- refactor v1 → `.work/refactor_v1/PLAN.md` + `_progress.json` + `phase_meta_refactor.md`

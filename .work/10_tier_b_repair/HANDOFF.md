# 10_tier_b_repair — 主控 handoff (压缩/换 session 时先读)
> 更新: 2026-11-27 下午 (接手主控: attempt 2 缺口补做后; **最新状态看文末 "终态" 一节**, 上面各节是历史). 本文件只记"在途状态 + 主控规程", 规则本体见 PLAN.md / subagent_prompts/t2_dispatch_notes.md / evidence/checkpoints/t1_user_ack.md (R1-R4, D1-D7).

## 每批流程 (主控只派发/裁定/提交, 不写 KB)
writer (oh-my-claudecode:executor, opus) → reviewer (oh-my-claudecode:code-reviewer) → auditor (oh-my-claudecode:verifier).
writer 在 reviewer PASS 后再改 → 回 reviewer 复审 delta 才派 auditor. auditor PASS → 主控 `git add` 本批 kb_files + 证据 + audit_matrix/trace/errata → 本地 commit (不 push; T4 后统一 push).
派发 prompt 模板: 见已提交的 t2_B-*.md 同类; writer 必读 t2_writer_v1.0.md + t2_dispatch_notes.md + batch json + t1_user_ack.md.
范围外发现 → work/out_of_scope_findings.md (O1-O25); 原子抽错 → work/t1_errata.json `t3_atom_err`; target 迁移 → `t3_target_remap`; T4 用户裁定项散落各 checkpoint, T4 前汇总 (O25).
check_links live docs 基线 42 (汇总行走 stderr: `2>&1 | grep "live docs"`); evidence 里 md 链接写法须反引号.

## 状态 (2026-11-26 晚): **T3 完成; T2S 全部完成 — 22/22 扫描批本地 commit (未 push)**
- 已提交 (writer→reviewer→auditor 全 PASS): S-EVT S-INT S-FND S-SPC1 S-SPC2 S-HOST S-TDM S-TUFA S-SPREL S-CH1 S-CH4 S-CH8 S-CH10 S-MOD1 S-MOD2 S-MOD3 S-SPEC1..4 S-CT (U5/U6 脚本批) S-TYPO (U1 排版脚本批)。
- 扫描批口径: brief `subagent_prompts/t2s_scan_writer_v1.0.md` / `t2s_scan_review_audit_v1.0.md`; 批中主控裁定在 `subagent_prompts/t2_dispatch_notes.md` 末尾; 用户/主控规则 U1-U8 在 `evidence/checkpoints/t2_post_user_ack.md`。
- 覆盖矩阵 (`scripts/t2s/t2_coverage_matrix.py`): 全部 domains/chapters/model 文件 FINAL; 残留 fn 缺口 3 个均假阳 (DI 无 spec 表 / ML O61 / SE O58)。
- 脚本 (已提交): `scripts/t2s/` — spec 比对 sc2/sc2w/speccmp2, CT ct_extract/ct_apply/ct_assert, 排版 typo_plan/typo_assert(--plan)/typo_mutate, reviewer 独立校验 review_S-TYPO/。
- T4 底稿: `work/t2_pdf_typo_registry.jsonl` (270 条 PDF_TYPO/T-n) + `evidence/checkpoints/t4_user_decisions.md` (O25 用户裁定汇总, 含 S-TYPO 追加项: CRF ○□ 口径、MH `History“`、残余 230 行)。
## T3 完成 (2026-11-26): attempt 4 PASS (attempt 1-3 FAIL 归档 `evidence/failures/step_T3_attempt_*.md`)
- 结果摘要: `evidence/checkpoints/t3_recompute.md` §0 顶部 (最终有效 = attempt 4); 审计 `evidence/step_T3_audit.md`; 复跑入口 §A4.5.
- 终态 EXACT 1016 / EQUIV 54 / IE 494 / ATOM_ERR 197 / PDF_TYPO 122 / FIG 11; 残留 1 (`ig34_p0056_a006` pending_user). G-TB2 170/174, G-TB3 99.3578%, live docs 42.
- 之后跑 fp_match 必加 `--sections work/section_coverage.wc.baseline.jsonl`.
## (历史) T4 attempt 1 阶段 (2026-11-27): T4.1 attempt 1 = **不通过 (CONDITIONAL)**; T4.2 样本已备; **全部等用户裁定**
- KB 冻结中 (sdtm-rag 用 00a2e93 内容做入库预演): 本阶段 **不改 `knowledge_base/`**, 不 push, 不打 kb tag, 不做 T4.3.
- 总闸: `evidence/checkpoints/t4_gate_review.md` (主控誊录 + 计数); 审查原文 `evidence/t4_gate_raw/{pack1..4,evidence_layer}.md`; brief `subagent_prompts/t4_gate_reviewer_v1.0.md`.
  - 样本 84/84 HOLDS (正式 72 + 补充 SUPP 12; seed 20261127). 证据层: G-TB1/2 NOT_MET (残留 p0056_a006 + 三类无 ack)、G-TB3 字面 NOT_MET (strict 96.0741%) / mapped 99.3578% 过但无用户认可.
- 用户待裁 (唯一入口): `evidence/checkpoints/t4_user_decisions.md` **§00 U-1~U-11** (口径/残留/父节/C 层/三类 ack/人工抽样/A-B 表/范围外 4/S-TYPO/KB 观察项/Mermaid); 三类逐条 `evidence/checkpoints/t4_ack_lists.md`; 人工抽样 `evidence/checkpoints/t4_human_sample.md` (42 条, 判定栏空).
- 复跑: `python3 -I $T/scripts/t4/t4_sample.py && python3 -I $T/scripts/t4/t4_render.py` (注意: render 会整体重写 t4_human_sample.md, 有用户判定后不要再跑或先誊出); `t4_ack_lists.py`; `t4_coverage_decomp.py`. HEAD 复跑结果 (live docs 42 / t3_mutation 同 T3 / census OK311 DIFF37 diffs144) 见 gate_review §3.
- 用户裁定回来后: ① 按 U-2/U-8 改 ledger (走 writer→reviewer, 主控不写); ② KB 解冻后按 U-7/U-9/U-10 改 KB (正常批流程); ③ 证据层审查者建议的补强 (pre_existing 58 条单独核、C7 38 条 ATOM_ERR 全检、FIG 11 条、C3 表结案清单、文档状态行过期) 视用户 U-5 选择做; ④ T4.1 attempt 2 (同角色 feature-dev:code-reviewer, 新实例) → T4.3 (Chain D + RETROSPECTIVE + push + kb tag + 提醒 sdtm-rag).
- 风险提示: 下一个会话若重跑 `t4_render.py` 会覆盖用户在 t4_human_sample.md 的勾选.
## (历史; 现状见最后一节) T4 attempt 2 阶段 (2026-11-27, 上一任主控会话): T4.1 attempt 2 = 不通过 (CONDITIONAL); KB 已解冻改完一次 (本地, 未 push)
- 裁定 = 协调 bot「sdtm开发」委托代裁 (非主人逐条), `evidence/checkpoints/t4_user_decisions.md` §000; 主控实施决定 M-1..M-7 单列 §000b (不在委托内, 待追认).
- 提交: `3a24a1c` 解冻前只读核查 (U-5 38/38、U-6 预筛 42/42、U-7 复核 21 B / 5 回 A / B 组 15 维持, Mermaid 42/42); `a59c2d3` 解冻轮 (KB 25 文件 +118/−179; W1/W2/W3 executor → reviewer ×2 code-reviewer → auditor verifier 全 PASS; 证据 `t4_thaw_*.md`); `d3f2ea9` 下游说明 + 状态行; 其后 attempt 2 誊录提交.
- 终值: ledger md5 `60729f7b64b7c1dfaf2174e394f6dd9c`; 残留 0; G-TB2 174/174 [严格 157]; G-TB3 strict 95.8041 / mapped 99.3561 / U-1 B 99.2690 / 内容 90.6948; live docs 42; t3_mutation M0/2/7 绿 M1/3-6 红; t0_mutation MISMATCH (既有, T0 baseline 过期).
- T4.2: 主人 (经协调方转达) 改口径为 "AI 预筛 42 + 主人抽查 6", 判 6/6 → `t4_human_verdicts.md`; 6 条解冻后未变. **勿重跑 `t4_render.py`** (包头已加指针; 模板 `scripts/t4/t4_human_header.md` 同步).
- 总闸 attempt 2: `t4_gate_review.md` §attempt 2; 缺: 主人确认 U-1 口径 / T4.2 口径 / M-1..M-7 + 仓内可核原话; C3 逐表结案清单; t0 baseline 刷新; pre_existing 58 / FIG 11 / 规则 0 抽中类; PLAN FIG 12→11 与 T4.2 口径修订; audit_matrix T3/T4 行.
- 下游: `t4_downstream_notes.md` 末节 (rag R4 只多 TSVALCD/TSVCDREF/TSVCDVER; 标题变动 8 文件; 勿改用 R4n).
- 禁止仍有效: 不 push、不打 kb tag、不做 T4.3.
- 门禁说明: HEAD 上 `typo_assert --plan` (86 violations) 与 `ct_assert` (期望计数写死于 S-CT 前) **按设计 FAIL**, 不是回归; 拆分证明与逐条归因见 `evidence/checkpoints/t4_thaw_W1.md` / `t4_thaw_review.md` §7.
- 已知未修 (记后续): trace 中本 session 追加行的时间戳为事后取整回填 (06:00Z / 12:00Z, 总闸 attempt 2 已指出); `t4_ack_lists.md` 把 p0362_a010 记在 U-7 名下 (实为主控决定 M-4); registry B-IS T-6 页号写 p241 应为 p239 (W1 发现); audit_matrix 缺 U-5 / 解冻轮 / attempt 2 行; MK 表 en dash (代裁 Q3); O63-O67; TT/TP DOMAIN 格 (M-2).
- 汇报文件: `evidence/checkpoints/t4_attempt2_report.md`.
- **2026-11-27 主人本人确认** U-1 口径 / T4.2 方案 / 追认 M-1..M-7 / §000 委托代裁全部 → `evidence/checkpoints/t4_owner_confirmation.md`; PLAN 升 v1.4 (T4.2 行改口径, FIG 12→11). 仍开: C3 逐表结案清单、t0 baseline 刷新、pre_existing 58 / FIG 11 / 规则 0 抽中类、audit_matrix 行 → 然后 T4.1 attempt 3.
## (历史; 其中 "待主人" "待追认" "台账未改" 等说法已被下一节取代) T4 接手主控 (2026-11-27 下午, 新 session): attempt 2 缺口已补做; 等主人第二轮回答, 之后改台账 → 总闸 attempt 3
- 入口: `evidence/checkpoints/t4_owner_decisions_round2.md` (给主人的一页, 第 3 稿, 问题 1-9, 含 4a-4d / 7a-7b). **不按委托代裁处理; 主人答复前不改台账.** 主人会在主控聊天里直接回答 → 原话逐字追加到 `t4_owner_confirmation.md` 新增一节, 并填该页末尾的 "主人选" 栏.
- 上一轮四件事 (U-1 口径 / T4.2 方案及 6 条 / M-1..M-7 / 委托本身): 以 `t4_owner_confirmation.md` (`c555bd8`, 上一任主控会话记录的主人直接确认) 为准往下走 (协调方 2026-11-27 指示, 原文留档 `t4_coordinator_note_20261127.md`); 局限照其自述保留, 由总闸 attempt 3 判断.
- 三轮独立核查 (都是 `oh-my-claudecode:tracer`, 原始结果在 `evidence/t4_supp_raw/`、`t4_q9_raw/`、`t4_round2_raw/`; 汇总 `t4_supp_fullcheck.md`):
  - 补检 203 全检: **PRE_EXISTING 层 2 条 NOT_HOLD → 触发 Q9**; 其余 9 个非空层通过. 归档 `evidence/failures/step_T4.SUPP_attempt_1.md`.
  - Q9 扩检 192: sv20 旧 EQUIVALENT 127 全检 → 51 条不成立 (标签问题, 非 KB 错); ig34 旧 EQUIVALENT 2207 抽 65 → 0 错.
  - 第二轮 175: 跨文档指针 27 全检 → 无内容错 (3 条标题口径); 已登记笔误的同类原子 103 全检 → 15 条应为 PDF_TYPO; PDF_TYPO 抽 45 → 0 错.
- 待改标签 **72 条** (`t4_relabel_pending.md`; 51 变量表行 + 2 目录条目 → IE, 19 → PDF_TYPO). 台账副本预演: U-1 B 99.2690 → 99.2651, strict 95.8041 → 95.5905 (`work/t4/supp/scenarios.json`). **台账未改** (md5 `60729f7b…`).
- G-TB4: `t4_c3_closeout.md` = census 三时点逐表比对 (50c3958 / 00a2e93 / HEAD: KB 表 501 / 500 / 497) + C3 60 张逐表结案. 脚本 `scripts/t4/t4_census_tablediff.py` → `t4_c3_closeout.py` → `t4_c3_report.py`.
- G-TB9: `t4_t0_refresh.md` — 现 KB 上重证 ALL MATCH (`scripts/t4/t0_mutation_head.sh`; 基线 `work/t4/t0_head/`, **T0 基线不覆盖**; M4a 换靶 = M-8 待追认). 基线绑定当前 KB + 台账: **改台账后必须重跑 `--make-baseline` 再跑变异**.
- 对主控这一轮产出的独立审查: `evidence/t4_gap_review_raw/review_a.md` (verifier: T0 + C3, CONDITIONAL, HIGH 0) / `review_b.md` (code-reviewer: 汇总 + 一页 + 文档, CONDITIONAL, HIGH 4 → 已按意见追加第二轮并重写) / `review_c.md` (code-reviewer 新实例 delta 复审: CONDITIONAL, HIGH 4 → 已照改; **第 3 稿未再送审**); 处理记录在各文档文末. 已知未做: 范围外笔误同类 6 条未经 tracer 确认、TYPO 宽筛候选 (范围内 169 / 范围外 142) 未审、标题类 305 条未审 — 都列在一页里等主人定.
- 文档更正: ack 清单 p0362_a010 归 M-4 (`t4_ack_lists.py` MAIN_CTRL); `t4_user_decisions.md` 状态行按确认层级重写 + §000b 加 M-8; PLAN v1.4.1 (闸表下加口径注, Q9 已触发); `audit_matrix.md` 补 T3 / U-5 / U-7 / U-6 / T4.2 / 解冻轮 / attempt 2 / 补检 / Q9 / 第二轮 / C3 行.
- **未做 (留到改台账那一批)**: registry 页号 `B-IS T-6` 241 → 239、`B-CP T-5` 211 → 212 (页号参与登记匹配 `t3_errata_build.py:150` / `t3_writeback.py:404`, 单改有改变台账的风险); 登记指针补全 (`t4_supp_fullcheck.md` §6). trace 里上一任会话的整点时间戳 (06:00Z / 12:00Z) 无法还原, 保持原样; 本会话追加行用真实 `date -u`.
- 总闸 attempt 3 用的预跑脚本已备: `scripts/t4/t4_gate_prerun.sh` (审查角色 `feature-dev:code-reviewer` 没有 Bash, 需要的复跑输出事先跑好). **不要与别的变异脚本同时跑** (共用 `work/scratch/` 下的 KB 副本).
- 脚本坑: **不要 import / 重跑 `t4_sample.py`、`t4_render.py`** (模块级写 gate / human 样本文件); 补检 / Q9 / 第二轮脚本是 exec 它们的定义段. 写含 heredoc 的 shell 脚本用写文件工具, 不要外层再套 heredoc.
- 禁止仍有效: 不 push、不打 kb tag、不做 T4.3; KB 冻结 (`git rev-parse HEAD:knowledge_base` = `63f857774a42cfaa71798705ad40ab51bc5e378a`). 同一工作树若出现不是自己做的新提交 → 先停下来告诉协调方.

## (历史; 数字与 "没动、仍开" 已被最后一节取代) T4 接手主控 (续; 2026-11-27 晚): 主人第二轮已答 → 改台账 (R2L) 完成 → 总闸 attempt 3
- **主人第二轮** (在主控聊天里直接发; 原话逐字在 `evidence/checkpoints/t4_owner_confirmation.md` 第二轮一节): 消息 1 「可以没问题」(范围不明 → 主控逐项列出 13 个小问的建议选项再问) → 消息 2 「是，都按建议」= 1A / 2A / 3A / 4a-B / 4b-B / 4c-B / 4d-A / 5 追认 M-8 / 6A / 7a-C / 7b-A / 8A / 9A → 第三轮核查后主控再问问题 A / B → 消息 3 「继续」(**没答 A / B; 主控没有替他定**). 逐项登记: `t4_user_decisions.md` §000c.
- **第三轮核查** (主人选的 4a / 4b / 4c / 7b; `oh-my-claudecode:tracer` ×13, 原始结果 `evidence/t4_round3_raw/`; brief `subagent_prompts/t4/t4_supp_round3_v1.0.md`): SDTMIG 旧 EQUIVALENT 再抽 150 → 0 错 (累计 215 条 0 错, 95% 上界约 1.4%, **不是全检**); PDF_TYPO 剩下 99 条全看 → 94 成立 / **4 条多标** (`ig34_p0412_a006` / `a007` / `a008`、`ig34_p0413_a010`: 登记的笔误在相邻原子里, 这 4 条应为 EXACT) / **1 条判不了** (`ig34_p0293_a038`, 折行歧义); 标题类抽 60 → 内容全成立 (5 条标签级别); 范围外笔误同类 6 条 → 全部对渲染页确认.
- **改台账 R2L** (提交 `5d7e4cb`): 78 条 = 51 条 v2.0 变量表行 + 2 条目录条目 → INTENTIONAL_EXCLUDE; 19 条范围内 + 6 条范围外 → PDF_TYPO. 台账 md5 `60729f7b…` → **`16024ac09721cb3f8519cd68fa455196`**; 清单外标签变化 0; 改前备份 `work/coverage_ledger.wc.pre_r2l.jsonl`. writer `oh-my-claudecode:executor` (`t4_round2_ledger_W.md`; 规格 `subagent_prompts/t4/t4_round2_ledger_spec_v1.0.md`) → reviewer `oh-my-claudecode:code-reviewer` PASS + 小修后 delta PASS (`t4_round2_ledger_review.md`) → auditor `oh-my-claudecode:verifier` 33 / 33 (`t4_round2_ledger_audit.md`). 同批: 登记表 272 → 274 行 (补两条 PDF 自身不一致 = 问题 9), 9 行页号 / 文字更正, 5 条原子补登记指针.
- **现数字** (`python3 -I .work/10_tier_b_repair/scripts/t4/t4_coverage_decomp.py`): U-1 B 9860/9933 = **99.2651%** (闸线 99.0192%); strict 9489/9933 = 95.5301%; mapped 9489/9551 = 99.3509%; 内容 8655/9551 = 90.6188%. 终态: EXACT 4706 / EQUIVALENT 3949 / IE 2559 / PDF_TYPO 174 / ATOM_ERR 197 / FIG 11. G-TB1 174/174 残留 0; G-TB2 范围内 174/174 (字面 157/174). 注意: 主人上一轮确认 U-1 口径时的值是 99.2690% (改前); 第二轮的一页里给他看过各选法的预演数字 (含 99.2651%).
- **没动、仍开** (如实): ① 问题 A (4 条多标 PDF_TYPO 是否改回 EXACT) 与问题 B (`ig34_p0293_a038` 怎么记) — 主人未答, 维持 PDF_TYPO; 改回对 U-1 B 无影响, strict +4 条. ② M-9 (R2L 的机制选择) 待主人追认 (`t4_user_decisions.md` §000b). ③ SDTMIG 旧 EQUIVALENT 仍是抽样; 标题类审过 71 / 316; TYPO 宽筛候选 (范围内 169 / 范围外 142) 未审 (主人 4d = A 到此为止); 范围外跨文档指针 146 条不动 (7a = C). ④ 约 80 条标签级别后续项 (内容成立, EXACT / EQUIVALENT / ATOM_ERR 之间的级别). ⑤ 给主人的一页第 3 稿未再送独立审查. ⑥ 审查者顺带记的 KB 观察项只记录不修 (KB 冻结): `work/out_of_scope_findings.md` O68-O71.
- **重跑**: `t4_supp_report.py` 已改为在改前备份台账上预演各选法、并逐条核对工作台账 (已执行 78 = 主人定的集合, 未执行 4 = 多标组; 改后实算四个数 = 预演值); T0 变异基线已重建并 ALL MATCH (`t4_t0_refresh.md` §6); 总闸预跑 `bash .work/10_tier_b_repair/scripts/t4/t4_gate_prerun.sh` → `work/t4/gate_prerun.log`.
- **总闸 attempt 3 = 不通过 (CONDITIONAL)** (`feature-dev:code-reviewer` 新实例; brief `subagent_prompts/t4_gate_reviewer_v3.0.md`; 原文 `evidence/t4_gate_raw/attempt3_report.md`; 誊录 `evidence/checkpoints/t4_gate_review.md` §attempt 3; 归档 `evidence/failures/step_T4.1_attempt_3.md`). G-TB1-9 无 NOT_MET; 审查者自挑 10 条改标全成立; 裁定来源三问都判 "足够"; attempt 2 的缺口除 "ATOM_ERR / PDF_TYPO 补抽" 判部分关外都判已关. **唯一挡闸项 = 问题 A**: 4 条多标的 PDF_TYPO (审查者自己用文本层复核, 确认应为 EXACT), 主人未答. 解法: 主人选 A1 (改回) → writer → reviewer 改这 4 条 → 重建 T0 基线 → 对这一处做 delta 闸审; 或主人选 A2 (维持) 并说明理由, 再送闸审判断. 不挡闸但要主人表态: M-9 追认、问题 B.
- 禁止仍有效: 不 push、不打 kb tag、不做 T4.3; KB 冻结 (`git rev-parse HEAD:knowledge_base` = `63f857774a42cfaa71798705ad40ab51bc5e378a`); 主人若日后对问题 A 选改回 EXACT, 走同一套 writer → reviewer 流程 (清单已在 `work/t4/supp/relabel_pending.json` 的 `typo-overlabel` 组), 之后重建 T0 基线. 注意: `scripts/t4/t4_supp_report.py` 现在硬断言 "工作台账里已执行的 = 主人已定的 78 条", 那 4 条一旦改回它会断言失败 — 届时把 `DECIDED` 与 `NOT_APPLIED` 两处断言按新的已定集合改掉再重生成.
- 改动集与样本交集的复核脚本 (只读): `python3 -I .work/10_tier_b_repair/scripts/t4/t4_r2l_sample_overlap.py` — 78 条改标与总闸样本 84 / T4.2 预筛 42 / 主人抽查 6 的交集都是 0; 78 条全部落在补检 / Q9 / 第二轮 / 第三轮各样本里 (6 + 51 + 15 + 6).

## (历史; 数字与 "仍开" "待追认" 已被最后一节取代) (2026-11-27 夜): **T4.1 总闸 PASS** — 主人答 A1 / B1 / 追认 M-9 → R3L 改 4 条 → attempt 3 的 delta 闸审 PASS; 下一步 T4.3 (等协调方放行)
- **主人消息 4** (直接在主控聊天里发; 逐字在 `evidence/checkpoints/t4_owner_confirmation.md`): 「A1、B1、追认 M-9」. A1 = 4 条多标的 PDF_TYPO 改回 EXACT; B1 = `ig34_p0293_a038` 维持 PDF_TYPO 并写明无法判定 (折行处有没有空格); M-9 追认. 登记 `t4_user_decisions.md` §000c.
- **R3L** (提交 `d794fb6`): `ig34_p0412_a006` / `a007` / `a008`、`ig34_p0413_a010` PDF_TYPO → EXACT (由现有 live-hit 判出, 不是硬写). 台账 md5 `16024ac0…` → **`438098704becc84eda01a925b80defaa`**; 清单外变化 0; 备份 `work/coverage_ledger.wc.pre_r3l.jsonl`. writer `oh-my-claudecode:executor` (`t4_round3_ledger_W.md`; 规格 `subagent_prompts/t4/t4_round3_ledger_spec_v1.0.md`) → reviewer `oh-my-claudecode:code-reviewer` PASS (`t4_round3_ledger_review.md`; 隔离副本整链三遍 + 7 个变异). 没有另设语义 auditor: 语义依据是第三轮审查者与总闸 attempt 3 审查者两次独立复核.
- **现数字** (`python3 -I .work/10_tier_b_repair/scripts/t4/t4_coverage_decomp.py`): U-1 B 9860/9933 = **99.2651%** (闸线 99.0192%; 与 R2L 后相同); strict 9493/9933 = 95.5703%; mapped 9493/9555 = 99.3511%; 内容 8659/9555 = 90.6227%. 终态: EXACT 4710 / EQUIVALENT 3949 / IE 2559 / PDF_TYPO 170 / ATOM_ERR 197 / FIG 11. G-TB1 174/174 残留 0; G-TB2 范围内 174/174 (字面 157/174). direct_hit GREEN (TB 1033 / stock 1748 / pre_existing 52). 待改清单 82 条全部已执行 (`t4_relabel_pending.md`).
- **总闸 = PASS**: attempt 3 = CONDITIONAL (唯一挡闸项 = 问题 A) → R3L 之后由另一个 `feature-dev:code-reviewer` 新实例对这一处做 delta 闸审 = **PASS** (4 条文本层重判 4 / 4 成立; 没有 G-TB 变坏; 没有新的挡闸项). 原文 `evidence/t4_gate_raw/attempt3_delta_report.md`; 誊录 `evidence/checkpoints/t4_gate_review.md` "§attempt 3 delta" (brief `subagent_prompts/t4_gate_reviewer_v3.1.md`). PASS 只指 T4.1; T4.3 / push / kb tag 都没做.
- **仍开** (都不是挡闸项; 如实): ① **M-10** (R3L 的机制选择) 待主人追认 (`t4_user_decisions.md` §000b). ② ATOM_ERR 的 S1-R1 类 157 条里约 83 条没有被单独逐条看过 (既有状态; 协调方说由主人定是否加一轮, 他说要之前不做). ③ 抽样而非全检: SDTMIG 旧 EQUIVALENT 2207 抽 215 (0 错); 标题类 71 / 316; TYPO 宽筛候选 (范围内 169 / 范围外 142) 未审 (主人 4d = A); 范围外跨文档指针 146 条不动 (7a = C). ④ 约 80 条标签级别后续项; KB 观察项 O68-O71 只记录不修. ⑤ `t4_owner_confirmation.md` 的记录局限 (短句 + 选项清单, 无截图). ⑥ R2L / R3L 后的 T0 基线重建未送独立审查 (脚本与用例未改).
- **坑**: `scripts/t3/t3_build_keep.py` 若被重跑会抹掉 keep 清单里的 `t4_r3l_drop` 标记 (writeback 的断言会直接失败, 不会悄悄回退) — 重跑整链用 `work/scratch/t4/r3l/run_chain.sh` 的顺序 (或 `t4_round3_ledger_W.md` §0), 先跑 `scripts/t4/t4_r3l_build.py`. `t3_writeback.py` 是先写台账后断言 (既有设计): 断言失败后要从备份还原再重跑. 改台账后必须 `t0_mutation_head.sh --make-baseline` 再跑变异; `t4_gate_prerun.sh` 不要与别的变异脚本并发.
- 禁止仍有效: 不 push、不打 kb tag、不做 T4.3; KB 冻结 (`git rev-parse HEAD:knowledge_base` = `63f857774a42cfaa71798705ad40ab51bc5e378a`).

## (历史; "等主人" "台账没改" "未答" 已被最后一节取代) 加查 (2026-11-27 夜, 加查会话; 任务 `task_5b6b27f6c68d`): ATOM_ERR 加查做完 — 1 条不成立, 当时等主人定问题 C
- 汇总: `evidence/checkpoints/t4_atomerr_fullcheck.md`. S1-R1 157 条 = 此前逐条判过 80 + 从未逐条判过 **77** (总闸估的 83 = 157 − 74). 全检 83 (77 + 6 盲复检), `oh-my-claudecode:tracer` ×4: 成立 82 / **不成立 1** / 判不了 0; 盲复检 6 / 6 一致. 原始结果 `evidence/t4_atomerr_raw/`.
- 不成立 = `ig34_p0124_a001` (标 ATOM_ERR, 实际原子没抽错, KB 逐字承载, 应为 EXACT); `general-purpose` 盲复看结论相同. 归档 `evidence/failures/step_T4.AE_attempt_1.md`.
- **问题 C 待主人直接答**: C1 改回 EXACT (建议; U-1 B 不变 99.2651%, strict → 95.5804%) / C2 维持并说明理由. 在本会话最后一条汇报里问的, 未答.
- **问题 D 待主人直接答 (口径, 主控没裁)**: `B-CE T-2` 那 8 条原子与 PDF 只差代码值里的一个空格; 两位审查者判成立, 一位写明若算空白归一则不成立. D1 维持 (建议) / D2 改 EXACT (strict +8) / D3 改 PDF_TYPO. 详 `t4_atomerr_fullcheck.md` §5a. 数字复跑 `python3 -I .work/10_tier_b_repair/scripts/t4/t4_atomerr_coverage.py` (也核 "ATOM_ERR 197 / PDF_TYPO 170 每条都有判定行").
- 主控写的汇总没有送独立审查. 主人答 C1 → 比照 R3L (executor → code-reviewer → 重建 T0 基线 → 总闸角色 delta 判断); 做法与要顺带补的 4 条登记指针见归档文件 "下一 attempt 输入". 注意 `t4_supp_report.py` 的硬断言 (已执行集合) 届时不受影响 (这条不在那 82 条里), 但 `t4_ack_lists.py` / `t4_coverage_decomp.py` / T0 基线要重跑.
- **M-10 仍未答** (本会话开头又问了一次; `t4_owner_confirmation.md` "第三个会话" 一节).
- "ATOM_ERR / PDF_TYPO 补抽 = 部分关" 改成什么、以及这 1 条对已 PASS 的总闸有无影响: 都由总闸角色 / 协调方判, 主控没判 (`t4_gate_review.md` 文末).
- 禁止仍有效: 不 push、不打 kb tag、不做 T4.3; KB 冻结 (树 `63f857774a42cfaa71798705ad40ab51bc5e378a`); 台账 md5 `438098704becc84eda01a925b80defaa`.

## (历史; 状态已被最后一节取代, 其中 "坑" 与 "仍开 / 已知局限" 两条仍有效) (2026-11-27 夜, 续; 任务 `task_015df04443e6`): 主人答 C1 / D1 / 追认 M-10 → R4L 改 1 条 → 等总闸角色的 delta 判断
- **主人消息 5** (直接在主控聊天里发; 逐字在 `evidence/checkpoints/t4_owner_confirmation.md`): 「C1、D1、追认 M-10」. 登记 `t4_user_decisions.md` §000b / §000c. D1 的口径 (代码值内部的空格算真实差异, 不属于空白归一) 写在 §000c 问题 D 行与加查 brief 文末.
- **主人对发版的同意** (经协调方待办项转达, 不是直接发的; 同一文件): 「直接发版，不用再问我」, 只覆盖 "这 1 条改完并复审通过" 这条路.
- **R4L** (提交 `65d6a0f`): `ig34_p0124_a001` ATOM_ERR → EXACT (撤掉原子抽错登记后由 `live-hit` 判出); 4 条 ATOM_ERR 行补登记指针. 台账 md5 `43809870…` → **`eef9bb14e5afab7e68a231ddd18cfa1c`**; 清单外标签变化 0; 备份 `work/coverage_ledger.wc.pre_r4l.jsonl`. writer `oh-my-claudecode:executor` (`t4_round4_ledger_W.md`; 规格 `subagent_prompts/t4/t4_round4_ledger_spec_v1.0.md`) → reviewer `oh-my-claudecode:code-reviewer` PASS → 小修 → delta PASS (`t4_round4_ledger_review.md`). 没有另设语义 auditor (语义依据 = 加查的两位审查者).
- **现数字** (`python3 -I .work/10_tier_b_repair/scripts/t4/t4_coverage_decomp.py`): U-1 B 9860/9933 = 99.2651%; strict 9494/9933 = 95.5804%; mapped 9494/9556 = 99.3512%; 内容 8660/9556 = 90.6237%. 终态 EXACT 4711 / EQUIVALENT 3949 / IE 2559 / PDF_TYPO 170 / ATOM_ERR 196 / FIG 11. G-TB1 174/174 残留 0; G-TB2 范围内 174/174 (字面 157/174). T0 变异基线第三次重建 ALL MATCH (`t4_t0_refresh.md` §8).
- **坑 (新增)**: ① 整链现在读 `work/t4/atomerr/verdicts.json` (R4L 清单必须等于其中 NOT_HOLD 的集合); 重跑 `scripts/t4/t4_atomerr_report.py` 若让 NOT_HOLD 集合变化, `t3_errata_build.py` / `t3_writeback.py` 会报错, 须先更新 `work/t4_r4l_relabel.json`. ② `scripts/t4/t4_atomerr_sample.py` 断言加查当时的台账, 现在按设计失败. ③ `t4_supp_report.py` 现在以 `coverage_ledger.wc.pre_r4l.jsonl` 为 "R3L 之后的台账", 并断言工作台账 = 它 + R4L 清单; 以后再改台账要同样处理. ④ 重跑整链顺序: `work/scratch/t4/r3l/run_chain.sh` (先 `scripts/t4/t4_r3l_build.py`、`t4_r4l_build.py`; 不要重跑 `t3_build_keep.py`). ⑤ 推送前检查 `scripts/t4/t4_prepush_check.sh` 的个人模式用环境变量传, 不写进仓库.
- **仍开 / 已知局限** (如实): 抽样而非全检 — SDTMIG 旧 EQUIVALENT 2207 抽 215 (0 错, 95% 上界约 1.4%)、标题类 71 / 316、TYPO 宽筛候选 (范围内 169 / 范围外 142) 未审、范围外跨文档指针 146 条不动; 约 80 条标签级别后续项; KB 观察项 O68-O71 只记录不修; T4.2 人工闸是 "AI 预筛 42 + 主人抽查 6" (6 / 6 零错的 95% 上界约 39%); 主人确认记录的形式局限 (短句 + 选项清单, 无截图); 加查汇总、R4L 后的 T0 基线重建、主控改的几份脚本没有送独立审查; R4L 清单与审查者判定文件耦合 (reviewer DL-1).
- 禁止: 不改 `knowledge_base/`、`archive/`、`releases/`、`web/`; 不写 sdtm-rag 仓; 不 force push. KB 树 `63f857774a42cfaa71798705ad40ab51bc5e378a`.

## 终态 (2026-11-28 本地 / UTC 2026-11-27): 项目完成 — 总闸 PASS, T4.3 收尾, 标签 `kb-2026.11.28`
- **总闸**: 加查与 R4L 之后的 delta 闸审 = PASS (`evidence/t4_gate_raw/attempt3_delta2_report.md`; 誊录 `evidence/checkpoints/t4_gate_review.md` 文末). "ATOM_ERR / PDF_TYPO 补抽" 一项 = 已关 (带局限).
- **发版**: 主人同意 "这 1 条改完并复审通过后直接发版" (经协调方待办项转达, `evidence/checkpoints/t4_owner_confirmation.md`). 推送前检查 `evidence/checkpoints/t4_prepush_check.md`; 推送 / 标签 / 网站核对的结果 `evidence/checkpoints/t4_release.md`. 标签 `kb-2026.11.28` 打在收尾提交上; KB 树 `63f857774a42cfaa71798705ad40ab51bc5e378a`.
- **现数字**: U-1 B 9860/9933 = 99.2651%; strict 9494/9933 = 95.5804%; mapped 9494/9556 = 99.3512%; 内容 8660/9556 = 90.6237%. 终态 EXACT 4711 / EQUIVALENT 3949 / IE 2559 / PDF_TYPO 170 / ATOM_ERR 196 / FIG 11. 台账 md5 `eef9bb14e5afab7e68a231ddd18cfa1c`.
- **复盘**: `RETROSPECTIVE.md` (保留的做法 / 缺口 / 决策复盘 / 终态数字 / 已知局限). 溯源: `docs/TRACEABILITY.md` §7、`.work/meta/mapping.md` 末节.
- **留给以后的** (都不挡这次发版): ① M-11 (R4L 的机制选择) — 发版时待主人追认, 2026-12-22 已追认 (经协调方待办项转达; `evidence/checkpoints/t4_owner_confirmation.md` 文末); ② D1 口径的折行边界 (值内空格恰好落在折行处时哪条优先) 待主人补一句; ③ 抽样而非全检的几类、约 80 条标签级别项、KB 观察项 O63-O71、MK 表 en dash、TT / TP 的 DOMAIN 格 — 清单见 `RETROSPECTIVE.md` 文末与上一节 "仍开 / 已知局限"; ④ 下游 sdtm-rag 的 "KB 更新" 由协调方另派, 给它的变更要点在 `evidence/checkpoints/t4_downstream_notes.md` 与 `work/t4/kb_heading_diff_kb-2026.11.25_HEAD.txt` / `kb_heading_diff_00a2e93_HEAD.txt`. (2026-12-22 补记: 下游已钉 `kb-2026.11.28` — sdtm-rag 的 `vendor/sdtm-pedia` 指向 `b2bd8376`, 即该标签所指的提交.)
- 以后若再改台账或 KB: 先读上一节的 "坑"; KB 改动走正常批流程与 Chain D (改了 `spec.md` 的批次, 收尾时重跑索引生成器并比对, 做法见 `.work/MANIFEST.md` Chain D; 2026-12-23 补), 标签级改动走 writer → reviewer, 之后重建 T0 基线. 本目录的脚本写死了主检出的绝对路径, 在别的 worktree 里要用沙箱跑: `.work/16_kb_next/scripts/tierb_sandbox.sh`.

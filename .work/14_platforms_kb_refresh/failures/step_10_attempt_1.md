# S10 attempt 1 — Gemini 04 全文专项修订, 独立复核未通过

> 状态: 失败 (归档, 规则 B). 下一轮 = attempt 2 (`work/fix_gemini04_r2.py`).

## 输入
- 原文: 提交 9b29d49c 中的 `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md`
  (sha256 `1781b0fd94d75c9334f8ef5a021c957113f44b4574b7b146e5f7953f19327ce9`)
- 裁定: 协调方第 1 条 (bot 受托代裁), 见 PLAN.md §6
- 方法: `work/scan_gemini04.py` (Core / 变量存在 / 域名 / 计数扫描) + `work/check_g04_pointers.py` (指针) + 人工分诊

## 产物
- `work/fix_gemini04.py` 75 处替换 + §8 按 KB 重生 (64 行); 清单 `evidence/step_10_g04_edits.md` #1-76
- 产物 sha256 `d7416d1a915243a5e94cdb4902748716bcc8e7e94df6bbcc169f5645f10681c2` (2831 行)
- 复跑: `git show 9b29d49c:<04> > /tmp/04.md && python3 .work/14_platforms_kb_refresh/work/fix_gemini04.py /tmp/04.md knowledge_base /tmp/edits.md`

## 技术判定 (独立 verifier, oh-my-claudecode:verifier, `evidence/step_10_audit.md`)
- 76 条: CORRECT 74 / PARTLY 2 (#36 NEWLPROG 释义, #37 同域用 --LNKID) / WRONG 0
- §8: 64 行程序全比对通过; DI 行 Topic "SPDEVID" 无法由 KB 核实
- diff 范围: 无清单外改动
- **同类遗漏 22 行 (O1-O22, 约 40 个行号)** → 按 brief 不能 PASS

## 业务判定
- 不合格. 已修的都对, 但同类错误没扫干净: 记录级 RELREC 仍填 RELTYPE (含 smoke Q10 主答案)、SUPPQUAL QORIG 写"可选"、
  AE Exp "约 10 个"、拆分数据集名 QSHAMA 超 4 字符、Study Day / Baseline / Visit / 拆分的章节号指错, 以及 5 个域名缩写.

## 根因
- 扫描器只认"变量 + Core 值"形状, 漏了"计数 + 列表"(约 10 个) 和"取值"(RELTYPE=ONE) 形状.
- 指针检查只验证章节号存在, 不验证章节标题与所述主题相符 (§4.4.3 存在但不是 Study Day).
- QSHAMA 被写作方按"sponsor 示例"判为误报, 没有对照 ch04 §4.1.7 的命名上限.
- 域名检查只认 `XX (Name)` 中 Name 与 KB 完全不同, 对 "ECG"/"Questionnaire" 这类缩写放过.

## 下一 attempt 输入
- attempt 1 产物 + `evidence/step_10_audit.md` §2 PARTLY、§5 O1-O22、FYI (C66731 / SCREENING FAILURE)
- 写作方补扫: 所有 `chNN … §X` 指针逐个对照章节标题语义 (新增 L593/612/1955/2237/2529 五处)
- 复核换另一个 subagent_type (oh-my-claudecode:critic), 范围 = attempt 2 全部新改动 + 全文同类再扫

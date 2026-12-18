# S10 attempt 2 — Gemini 04 第二轮修订, 独立复核未通过

> 状态: 失败 (归档, 规则 B). 下一轮 = attempt 3 (`work/fix_gemini04_r3.py`).

## 输入
- attempt 1 产物 (sha256 `d7416d1a…681c2`) + `evidence/step_10_audit.md` 的 PARTLY 2 条、O1-O22、FYI
- 写作方补扫: 逐个对照 `chNN §X` 指针的章节标题语义

## 产物
- `work/fix_gemini04_r2.py` 64 处替换, 清单 `evidence/step_10_g04_edits.md` #77-140
- 产物 sha256 前 16 位 `5ec6b192bc9e377b`
- 复跑: `git show 9b29d49c:<04> > /tmp/a.md && python3 work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md && python3 work/fix_gemini04_r2.py /tmp/a.md /tmp/e.md`

## 技术判定 (独立 critic, oh-my-claudecode:critic, `evidence/step_10_audit_r2.md`)
- #77-140: CORRECT 63 / PARTLY 1 (#125 ch02 §2.2 应为 §2.4) / WRONG 0; 第一轮遗留全部处理, 旧错误 grep 0 命中
- **5 类内遗漏 13 处** (R1-R14 去掉降级的 R11): 3 处高严重度 —
  L1703 AEDECOD 可为空 (KB 原文相反)、L2384/2408 SUPP-- USUBJID 可为空 (与 #85 自相矛盾)、L2374/2376/2795 单一 SUPPQUAL 合并数据集 (KB: deprecated);
  其余: 4 个 --TESTCD 取值违反 ≤ 8 字符规则、长文本 QNAM 规则写反、TI 变量数、2 处 assumptions 条目指针、§3.1 内部序号
- 另列判断项 10 条、5 类外实质问题 8 条、CT 取值问题 (§3.1 codelist 名 11 处、TSPARMCD TRT、RP/MB/OE 代码)

## 业务判定
- 不合格. 第二轮改的都对, 但 04 是 2026-04 手写的 2800 行文件, 错误分布在扫描器看不到的形状里 (取值命名、assumptions 条目号、"可选合并"这类规则性陈述).

## 根因
- 扫描器的变量 token 正则在 8 字符处截断, 看不到超长 QNAM / --TESTCD 取值.
- "assumptions §N" / "第 N 条" 指针没有校验.
- 写作方只修复核方点名的行, 没有把每类规则 (SUPP-- Core、QNAM/TESTCD 命名) 对全文做一次反向检索.

## 下一 attempt 输入
- attempt 2 产物 + `evidence/step_10_audit_r2.md` §2 #125、§4.1 R1-R14、§4.2-§4.4 全部 (含不计分项, 一并修)
- 写作方补扫: 全文 `--TESTCD=` / `QNAM=` / `--PARMCD=` 取值按 ch04:247 规则机检; 全文 domain assumptions 条目指针逐条对照 KB 原文

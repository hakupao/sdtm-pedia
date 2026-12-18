# S10 Gemini 04 全文修订: 独立逐处复核 (verifier brief)

只读核对. 唯一允许写入的文件: `.work/14_platforms_kb_refresh/evidence/step_10_audit.md`. 用中文写.
仓库根: /Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard. 从仓库根运行命令, 不要 cd 进 releases/.

## 对象
- 修订后文件: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` (工作区, 未提交).
- 修订前: `git show HEAD:releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md`.
- 全部改动: `git diff -- releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md`.
- 写作方给出的修订清单: `.work/14_platforms_kb_refresh/evidence/step_10_g04_edits.md`.
  共 76 条: 75 处替换, 外加 §8 域速查表按 KB 整节重新生成.
- 权威来源: `knowledge_base/` (= 标签 kb-2026.11.28).

## 要做的
1. **逐处复核 75 条替换.** 对每条, 到清单列出的 KB 出处核对新文是否正确.
   - 判定: CORRECT / WRONG / PARTLY.
   - 同时确认原文确实是错的. 如果原文本来是对的而被改错, 判 WRONG.
2. **复核 §8.** 从 `domains/*/spec.md` 抽查至少 12 行, 每个 Class 小节至少 1 行, 核对名称 / Class / Structure / Topic.
   - 核对各小节的计数: 63 个 spec 域 + DI = 64 行.
   - 确认 DI 那一行的说法与 `domains/DI/assumptions.md` 一致.
3. **确认 diff 中没有清单以外的改动.** `git diff` 的每个 hunk 都应能对上清单中的某一条或 §8.
4. **找同类遗漏.** 在修订后全文里查这 4 类错误: Core 取值、变量是否存在、域名全称 / Class、计数.
   - 写作方的扫描剩余命中在 `.work/14_platforms_kb_refresh/evidence/step_10_scan_after.tsv`. 写作方认为其中都是误报, 理由: ADaM 变量是作为反例引用的; QNAM 是 sponsor 自定义示例; QSHAMA 等是拆分数据集名示例; BESYLATE / PROPOFOL / PREG 是 CT 或取值; LBLNKID 是 --LNKID 的合法实例; DS (DSDECOD=...) 等是取值描述.
   - 请判断这些理由是否成立.
   - 另外至少独立通读 §1.1–§1.26、§2、§4、§9 以后任选 3 个小节, 找扫描抓不到的同类错误.
5. **输出.** 写入 `evidence/step_10_audit.md`, 包含:
   - 结论 (PASS / PARTLY / FAIL);
   - 逐条表 (编号 / 判定 / 依据 KB 文件:行);
   - §8 抽查表;
   - 遗漏清单 (行号 / 原文 / 应为 / KB 出处);
   - 可复跑的命令.

只要有 WRONG 或遗漏, 结论就不能是 PASS.

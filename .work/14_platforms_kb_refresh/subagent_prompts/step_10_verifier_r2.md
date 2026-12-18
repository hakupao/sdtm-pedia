# S10 attempt 2 独立复核 brief (subagent_type: oh-my-claudecode:critic, opus)

你是独立复核方, 不是写作方. 仓库根目录: `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard` (所有命令在根目录跑, 不要 cd 进 releases/).
**只读**: 不得修改除 `.work/14_platforms_kb_refresh/evidence/step_10_audit_r2.md` 以外的任何文件; 不 commit.

## 对象
`releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` (下称 04; 工作区未提交版本).
它是 Gemini 平台包里一份手写的业务场景说明, 必须与 `knowledge_base/` (KB, 唯一事实源, = tag kb-2026.11.28) 一致.

修订分两轮:
- 第一轮 (attempt 1): `work/fix_gemini04.py`, 清单 `evidence/step_10_g04_edits.md` #1-76. 上一位复核方 (oh-my-claudecode:verifier) 的结论在
  `evidence/step_10_audit.md`: 74 CORRECT / 2 PARTLY / 0 WRONG, 另有 22 处同类遗漏 (O1-O22) 和 FYI (DSDECOD codelist / 取值).
  失败归档 `failures/step_10_attempt_1.md`.
- 第二轮 (attempt 2): `work/fix_gemini04_r2.py`, 清单同一文件的 "第二轮" 表 #77-140 (行号是第一轮产物的行号).
  复现: `git show HEAD:<04> > /tmp/a.md && python3 .work/14_platforms_kb_refresh/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md && python3 .work/14_platforms_kb_refresh/work/fix_gemini04_r2.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md <04>`

## 任务
1. **逐条复核 #77-140**: 每条对照 KB 原文, 判 CORRECT / PARTLY / WRONG, 写出 KB 文件:行. 特别核对:
   原文确实有错; 新文没有引入新错; 新文没有说过头 (KB 无明文的推断要标出).
2. **确认 attempt 1 的 PARTLY 2 条、O1-O22、FYI 全部已处理** (或说明为何不需处理).
3. **全文同类再扫** (不限于改动行): 以下 5 类, 自己写脚本 + 通读, 不要信任写作方的扫描器
   (`work/scan_gemini04.py`, `work/check_g04_pointers.py` 第一轮已被证明有盲区: 只验章节号存在, 不验章节标题与所述主题是否相符;
   只认 "变量 + Core 值" 形状, 漏了 "约 N 个" 计数和 RELTYPE 这类取值):
   - Core (Req/Exp/Perm) 与 KB spec 不一致 (含 "约 N 个 / 全部 / 所有 timing" 这类概括);
   - 变量或数据集名在 KB 中不存在, 或违反 KB 命名规则 (QNAM ≤ 8, 拆分数据集名 ≤ 4 等);
   - 域名全称 / Class 与 `domains/*/spec.md` 第 1、3 行不一致;
   - 计数 (域数 / 变量数 / 条目数) 与 KB 或 04 自身不符;
   - 来源指针 (`chNN §X`, `knowledge_base/... §X`) 的章节标题与所述主题不符.
   CT 取值 (codelist 编号 / submission value) 发现明显错误也列出, 标 "范围外".
4. 写结论到 `evidence/step_10_audit_r2.md`: 总判定 (PASS / FAIL), 逐条表, 遗漏表 (行号 / 原文 / 应为 / KB 出处), 可复跑命令.
   **有任何 WRONG 或 4 类内遗漏, 判 FAIL**. 仅措辞偏好不算遗漏.

最后回复: 总判定 + 计数 (CORRECT/PARTLY/WRONG/遗漏数) + 报告路径, 控制在 15 行内.

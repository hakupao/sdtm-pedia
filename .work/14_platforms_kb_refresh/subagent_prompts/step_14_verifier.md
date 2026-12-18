# Step 14 规则 A 抽检 — 独立复核 (oh-my-claudecode:verifier, 只读)

仓库: /Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard (分支 hakupao/regen-platform-bundles-kb, 提交 a7b7ddeb)。不要修改任何文件, 不要 commit。

## 背景
Claude 包文件 `releases/v1.6/self_deploy/claude/uploads/09_examples_data_high.md` 由脚本从 `knowledge_base/domains/<X>/examples.md` 抽取 (保留示例标题、首段描述 ≤2 行、文件名标记和所有数据表, 丢弃逐行说明与叙述)。
提交 a7b7ddeb 改了抽取脚本的沙箱补丁 (`.work/14_platforms_kb_refresh/work/patch_scripts.py` 补丁 7), 并重新生成了 09。
上一版 09: `git show a7b7ddeb^:releases/v1.6/self_deploy/claude/uploads/09_examples_data_high.md`。

## 要你独立判定的项 (每项给 CORRECT / WRONG / PARTLY + 证据行号)
S1-S6: 对 KB `knowledge_base/domains/PC/examples.md` 的下列小标题, 判定 09 中:
 (a) 该小标题存在, 且位于正确的 Example 之下 (09 中对应 "#### Example N (§6.3.5.9.3 ...)" 之后、下一个 Example 之前);
 (b) 紧跟其后的 `**relrec.xpt**` 数据表与 KB 中该小标题下的 relrec 表逐行相同 (而不是相邻 Method 的表);
 (c) 小标题文字与 KB 一致 (级别可不同)。
 - S1 KB L68  Example 1 / Method A
 - S2 KB L211 Example 2 / Method B
 - S3 KB L331 Example 3 / Method C
 - S4 KB L436 Example 4 / Method D
 - S5 KB L398 Example 4 / Method A (Example 4 只有 A 与 D, 无 B/C; 确认 09 中 Example 4 下没有凭空多出 B/C)
 - S6 KB L144 Example 1 / Method D (RELID 1 的行数应与 KB 一致)
S7: 新旧 09 的 diff 只有新增行 (小标题 + 空行), 没有删除或修改其它内容; 09 中 "Method [ABCD]" 小标题总数与 KB 中 "#### Method" 小标题数相等。
S8: `releases/v1.6/CHANGELOG.{en,zh,ja}.md` 与 `KNOWN_LIMITATIONS.{en,zh,ja}.md` 在 a7b7ddeb 中改动的句子, 与实测记录 `.work/14_platforms_kb_refresh/evidence/step_09_live.md` 及实际 09 改动是否一致 (四平台 16/16、Claude 容量 80% / v1.5 77%、Gemini 替换技能报错的绕过办法、+224 tokens 用 cl100k_base 可自行核算; 若无 tiktoken 可写"未核算")。三语之间意思是否一致。
S9: 补丁 7 本身 (patch_scripts.py 中 extract_examples_data.py 的新增替换) 是否可能让别的域的输出改变; 用 `.work/14_platforms_kb_refresh/work/scan_claude_headings.py` 或你自己的方法确认 09/10 中除 PC 外没有其它非 Example 的 h4 小标题受影响。

## 输出
逐项表格 + 总判定 (全部 CORRECT 才 PASS)。另列你发现的任何口径外问题。不要只复述写作方的结论, 自己读文件核对。

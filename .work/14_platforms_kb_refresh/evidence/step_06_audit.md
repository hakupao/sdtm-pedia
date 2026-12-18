# S6 规则 A 抽检: 独立 verifier 结论

> 审阅者: oh-my-claudecode:verifier (独立 lane, 与写作方不同)。日期 2026-12-18。HEAD `65a0a770`。
> 前提核实: `git diff --stat kb-2026.11.28 -- knowledge_base` 输出为空, `git status --short knowledge_base` 也为空, 说明工作区 KB 等于标签 `kb-2026.11.28`。
> 平台根 `V=releases/v1.6/self_deploy`, 旧版 `V5=releases/v1.5/self_deploy`。

## 方法

1. **原文类 (18 条: CH1-6, GE1-5, NO1-6, CL5)**: 每条做了两层核对。
   - (a) 块级: 取 `git diff -U0 v1.4 kb-2026.11.28 -- <KB 文件>` 中对应的完整块 (不截断), 在平台文件该 KB 文件段落 (从 `<!-- source: knowledge_base/X -->` 或 `## Source: \`X\`` 到下一个分段标记) 内逐行定位新行, 确认旧行 (不在新行中的部分) 不再出现。同样在 v1.5 同名文件里检查, 确认旧版确实是旧文本。
   - (b) 全段: 用 difflib 比较该段落的非空行与当前 `knowledge_base/X` 的非空行。**18/18 段 0 处差异 (逐行一致)**。
2. **有损/抽取类 (CL1 05、CL2 04、CL3 06、CL4 09、CL6 10)**: 读了生成脚本的规则, 并结合 v1.5→v1.6 的段落 diff 人工判定。
3. **GE6**: 逐条将 §1.24b 与 `knowledge_base/domains/PC/examples.md` §6.3.5.9.3 (Method A-D 的 relrec.xpt) 以及 `PC/assumptions.md` (PC-PP Conclusions) 对照。

可复跑命令 (仓库根):
```bash
# 块级定位示例 (CH4)
git diff -U0 v1.4 kb-2026.11.28 -- knowledge_base/chapters/ch04_general_assumptions.md | sed -n '/^@@ -957,2 +1035,8/,/^@@/p'
grep -n 'Collection of "Outcome" includes checkboxes' $V/chatgpt/uploads/02_chapters_all.md $V5/chatgpt/uploads/02_chapters_all.md
# 全段逐行一致 (以 CH1 为例; 其余换 KB 文件/平台文件)
python3 - <<'PY'
from pathlib import Path; import difflib
kb="model/03_special_purpose_domains.md"; pf="releases/v1.6/self_deploy/chatgpt/uploads/03_model_all.md"
K=[l.rstrip() for l in Path("knowledge_base/"+kb).read_text().splitlines() if l.strip()]
L=Path(pf).read_text().splitlines()
st=[i for i,l in enumerate(L) if l.strip() in (f"<!-- source: knowledge_base/{kb} -->",f"## Source: `{kb}`")][0]
en=next((i for i in range(st+1,len(L)) if L[i].startswith(("<!-- source:","## Source: `"))),len(L))
P=[l.rstrip() for l in L[st+1:en] if l.strip()]
print(len(K),len(P),[o for o in difflib.SequenceMatcher(None,K,P,autojunk=False).get_opcodes() if o[0]!="equal"])
PY
```

## 逐条结果

| ID | 平台文件 | 判定 | 证据 (v1.6 行号 / v1.5 行号 / 简述) |
|---|---|---|---|
| CH1 | chatgpt/03_model_all.md | CONFIRMED | 段 613-836; 新句在 L696; 旧 "**Structure:** One record per comment…" 不在段内 (v1.5 L496 有)。全段 170 行与 KB 一致 |
| CH2 | chatgpt/04_domain_specs_all.md | CONFIRMED | GF 段 6464-7012; 两条脚注在 L6983/L6985 (纯新增; v1.5 无)。全段 482 行一致 |
| CH3 | chatgpt/06_domain_examples_all.md | CONFIRMED | TA 段 6182-7206; "assigned to the arm" 在 L6187; 旧 "to an arm" 句不在段内 (v1.5 L6239)。全段 846 行一致 |
| CH4 | chatgpt/02_chapters_all.md | CONFIRMED | ch04 段 427-2012; 新的 Assumptions 列表在 L1464-1469 (例: L1465 "Collection of \"Outcome\" includes checkboxes…"); 旧 2 行不在段内 (v1.5 L1437-1438)。全段 1044 行一致 |
| CH5 | chatgpt/02_chapters_all.md | CONFIRMED | ch08 段 2013-2489; "**Example 2**" 在 L2132, 正文在 L2134; 旧单行不在段内 (v1.5 L2074)。全段 306 行一致 |
| CH6 | chatgpt/06_domain_examples_all.md | CONFIRMED | DS 段 1599-2013; 行 13/14 (DSSEQ 3/2, 2003-09-22) 在 L1636-1637; 旧行不在段内 (v1.5 L1467-1468)。全段 283 行一致 |
| GE1 | gemini/02_domains_spec_and_assumptions.md | CONFIRMED | TU assumptions 段 21121-21238; 新文本在 L21173/L21175; 旧合并句不在段内 (v1.5 L20362)。全段 80 行一致 |
| GE2 | gemini/01_navigation_and_quick_reference.md | CONFIRMED | ch04 段 436-2021; 新句在 L1645; 旧 "**Special use of RELMIDS…**" 不在段内 (v1.5 L1605)。全段 1044 行一致 |
| GE3 | gemini/03_domains_examples.md | CONFIRMED | EX 段 2166-2630; 行 20 的 "TABLET, COATED \| TABLET, COATED" 在 L2452; 旧 "CAPSULE" 行不在段内 (v1.5 L2415)。全段 334 行一致 |
| GE4 | gemini/03_domains_examples.md | CONFIRMED | TA 段 6191-7215; mermaid 3 条 "Randomization" 边在 L6367-6369; 旧 P-5-10 等边标签不在段内 (v1.5 L6373-6375)。全段 846 行一致 |
| GE5 | gemini/03_domains_examples.md | CONFIRMED | CP 段 674-1001; "**Rows 7-9:**" 全文在 L791; 旧 "**Row 6:** …ratio…" 不在段内 (v1.5 L767)。全段 228 行一致 |
| NO1 | notebooklm/31_model_obs_classes.md | CONFIRMED | 段 417-640; 新句在 L501; 旧 Structure 行不在段内 (v1.5 L408)。全段 170 行一致 |
| NO2 | notebooklm/19_fnd_morphology_bs_cp_cv.md | CONFIRMED | CP assumptions 段 1023-1129; "## CP – Specification" 在 L1070, cp.xpt 行在 L1072 (纯新增; v1.5 无)。全段 69 行一致 |
| NO3 | notebooklm/41_variable_index.md | CONFIRMED | 段 14-2032; C71620/C74456 两行 (完整列表, 无 "… (共 58 个)" 截断) 在 L2002-2003; 旧截断行不在段内 (v1.5 L1990-1991)。全段 1878 行一致 |
| NO4 | notebooklm/25_td_meta_ti_ts_oi_di.md | CONFIRMED | TS assumptions 段 328-445; 新段落在 L398; 旧段落不在段内 (v1.5 L374)。全段 76 行一致 |
| NO5 | notebooklm/09_ev_disposition_ds_dv_ce.md | CONFIRMED | DS 段 253-668; SE 5 行 (TAETORD 列移位后) 在 L637-641; 旧 5 行不在段内 (v1.5 L625-629)。全段 283 行一致 |
| NO6 | notebooklm/23_td_arms_ta_tv.md | CONFIRMED | TV 段 1448-1556; `V4(("4"))` / `V5(("5"))` 在 L1492-1493; 旧 `V4(("V4"))` 不在段内 (v1.5 L1255-1256)。全段 79 行一致 |
| CL1 | claude/05_mega_spec.md (有损) | CONFIRMED | CP 段 L362 起。新增的是 spec 表后的两条脚注 (星号说明 + C-code 为 KB 添加)。05 的规则 (文件头 L6): 每域只输出 8 列表 + Cross References, "Pure prose is dropped"; `merge_specs.py` L104 只取标题后的 `> ` 行, 不取表后脚注。`grep -c asterisk` 在 v1.5/v1.6 都为 0, 省略有依据。05 的 CT 列只放裸 C-code, 没有星号, 与新 KB 不矛盾。v1.5→v1.6 的 CP 段唯一差异是 L370 DOMAIN 的 CT 列补上了 "CP" (另一处补修已生效) |
| CL2 | claude/04_variable_index.md (有损) | CONFIRMED | 这条 KB 改动是把 "How to Use" 的 3 条中文说明改成英文。04 压缩版不收 How to Use, 用自己的一句话说明 (L6) 和 3 个英文节标题代替: L8 "## 1. Common variables (2+ domains, 24)", L37 "## 2. Domain-specific variables", L230 "## 3. CT cross-reference"。`grep -n '通用变量\|领域专属\|CT 交叉'` 在 v1.5/v1.6 都为空, 没有旧中文残留。另外 L230 的 CT 码数从 v1.5 的 135 变为 147, 是 KB 补修的连带更新 |
| CL3 | claude/06_assumptions.md (有损) | CONFIRMED | SE 段 L1192; L1197 "…progress through the epochs and elements." 是新句截到首句的压缩 (06 规则 L6-7: 保留规则骨架, 删冗长叙述); v1.5 L973 为旧的 "…through the study elements of."。没有旧信息残留 |
| CL4 | claude/09_examples_data_high.md (抽取) | CONFIRMED | MB 段 2215-2392, Example 3 标题 L2279, relspec.xpt L2322。块内 54 行非空新行, 41 行 (全部数据表行) 逐字在段内。没找到的 13 行都是逐行说明散文 ("- Row 1: …"、"The RELSPEC table shows…"、"The RELREC table shows…") 和一行 `> See MS Example 3`。抽取规则 (文件头 + `extract_examples_data.py` L12/L21: 只保留首段描述 ≤2 行 + 全部数据表, 逐行散文删除) 明确规定删除这类内容。样本给出的新文本 (RELSPEC 说明段) 按规则省略, 有依据; 数据表齐全 |
| CL5 | claude/03_model.md | CONFIRMED | 02_observation_classes 段 216-616; 新段落在 L225; 旧 "Domains based on the general observation classes share…" 不在段内 (v1.5 L118)。全段 340 行一致 |
| CL6 | claude/10_examples_data_others.md (抽取) | CONFIRMED | TA 段 1160-1378; L1190 为 "> KB note (not in SDTMIG): Each arm represents a different order of treatments." (即新的首段)。长段 "The following diagram for a crossover trial…" 不在文件中, 属于首段之后的叙述, 按规则 ("first-description (<=2 lines)") 删除。旧的合并句 "A crossover trial comparing 3 treatments… 7 epochs" 不在段内 (v1.5 L1225) |
| GE6 | gemini/04_business_scenarios_and_cross_domain.md §1.24b (手写) | **PARTLY** | **一致的部分**: L977-980 的 Method A/B/C/D 与变量对 (PCGRPID+PPGRPID / PCSEQ+PPGRPID / PCGRPID+PPSEQ / PCSEQ+PPSEQ) 和基数 (many-many / one-many / many-one / one-one), 与 KB `PC/examples.md` L68/82/118/144 的标题及 relrec.xpt 的 IDVAR 值一致 (Method A 表 IDVAR=PCGRPID/PPGRPID, B=PCSEQ/PPGRPID, C=PCGRPID/PPSEQ, D=PCSEQ/PPSEQ); "A 记录最少、D 记录最多但最易实现"、"analysis dataset metadata 可替代" 与 `PC/assumptions.md` L25、L109 一致。**不一致 (3 处)**: (1) L997 源路径写 "`PP/examples.md` (… Method B/C/A 示例)", 但 kb-2026.11.28 已删掉 PP/examples 中的 "RELREC Method Quick Reference" 节, 现在只剩一行指向 PC/examples 的指针 (`git diff v1.4 kb-2026.11.28 -- knowledge_base/domains/PP/examples.md \| grep '^-.*Method'`); 同一行把 Method 表格归到 `PC/assumptions.md`, 实际 Methods A-D 的 relrec.xpt 在 `PC/examples.md` L60 起。这是本次 KB 刷新新引入的失效指针, S3 的机械核对 (只查 Core/C-code) 没有覆盖到。(2) L989 写 "Method D: relrec.xpt 行数 = PC 浓度数 × 相关 PP 参数数", KB 是相加不是相乘: PC/examples L146-147 中 RELID 1 = 12 条 PCSEQ + 7 条 PPSEQ = 19 行 (L152-170)。(3) 紧邻的 §1.24 L954 写 "PPGRPID … 用于 RELREC Method A/C", 按 KB 应为 A/B (C 用的是 PPSEQ), 与 §1.24b 自己的表格矛盾。(2)(3) 在 v1.5 就存在 (04 字节未变, 方法定义 v1.4 起没变), 不是补修引起的 |

## 自选 2 处 (不在清单中)

选择依据: 清单里的有损样本没有覆盖 Claude 07 (目录, 由脚本对例子做启发式概括, 最容易出现计数/条目漂移); Gemini 04 是唯一不能重生的手写文件, 风险最高, 所以在 §1.24b 之外再抽一节。

| # | 位置 | 判定 | 证据 |
|---|---|---|---|
| S1 | `$V/claude/uploads/07_examples_catalog.md` MB 段 (L184-189) | CONFIRMED | v1.6 列出 Example 1-4, Example 3 标 "50 rows"。当前 KB `domains/MB/examples.md` 的 Example 标题在 L5/31/93/231 (共 4 个), Example 3 数据行 `awk 'NR>=93&&NR<231&&/^\| [0-9]+ \|/' … \| wc -l` = 50。v1.5 只有 Example 1-3, Example 3 为 104 rows (对应 v1.4 KB 的旧结构)。目录已随 KB 更新 |
| S2 | `$V/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` §1.25 L1001-1004 | **FAIL (历史遗留, 不是补修引起)** | 写成 "BE (Bulk Events / Genetics) … 已废弃, 被 MB/MS 替代"。当前 KB `domains/BE/spec.md` L1 为 "BE — Biospecimen Events"; `BE/assumptions.md` L3 说 BE/BS/RELSPEC 是从 SDTMIG-PGx 复制并正在修订, 没有说被 MB/MS 替代。v1.5 L1001/1004 文字相同, 是手写文件的旧错误, 不在 S3 的 7 处已登记清单里 |

## 总结

- **CONFIRMED 23 / 24**; **PARTLY 1 (GE6)**; FAIL 0。
- 18 个原文类样本的整段与当前 KB 逐行一致, 平台脚本产物与 kb-2026.11.28 同步, 证据充分。5 个有损/抽取样本的省略都能对应到生成规则, 没有与新 KB 矛盾的旧信息残留。
- 需要主人决定是否修改的手写 04 问题 (不影响脚本产物结论):
  1. L997 源路径失效 (PP/examples 的 Method 节已删; 应指向 `PC/examples.md` §6.3.5.9.3 Worked Examples)。这是**本次刷新引入**的。
  2. L989 Method D 行数应为 "浓度数 + 参数数 (每个 RELID)", 不是乘积。
  3. L954 "Method A/C" 应为 "Method A/B"。
  4. §1.25 L1004 BE 应为 Biospecimen Events, 且不是 "已废弃被 MB/MS 替代"。
  建议把 1-4 和 S3 的 7 处一起列入手写 04 的修订清单; 另外 S3 结论 "补修引起的新不符: 0 条" 应补注第 1 条。

---

## 写作方追记 (2026-12-18, attempt 1 → 2)

- GE6 的 3 处已修: L954、L989、L997。经独立 `oh-my-claudecode:critic` 复核, 3 处全部 CORRECT。
- 复核还发现 §1.24b 另有 3 处错误、1 处说过头, 都是 v1.5 就有的手写错误, 详见 `failures/step_06_attempt_2.md`。
- **S6 终判: PARTLY**
  - 脚本生成的 23 条全部 CONFIRMED。
  - 手写 Gemini 04 有已知遗留错误, 交主人决定是否做全文专项修订。

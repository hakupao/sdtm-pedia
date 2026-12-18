# Step 10 收尾复核 (r7): Gemini 04 第七轮 + 四份指令文件

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28` (`git diff --quiet` 为真).

## 0. 总判定: **FAIL** (A 通过; B 有 2 处 5 类内遗漏，均为计数)

| 部分 | 结果 |
|---|---|
| A 复现 | 基线改为 `c7d80ced` (HEAD 已含 r1-r6，`git show HEAD:04` 与 r1-r6 重建结果一致)。重建 + r7 后 cmp 一致，REPRO_OK |
| A #208-217 | CORRECT 10 / PARTLY 0 / WRONG 0; 新文没有再引入 KB 无明文的说法 (L2177 一处已明确标为业务建议，见 §1) |
| A 全部脚本 | 与 r6 逐行相同; DM §4.a 检索只有 L278、L1082 两处变化，都与 KB 一致 |
| B I1-I7 | CORRECT 7 |
| B 四文件全文扫描 | **5 类内遗漏 2 处 (计数)**; 5 类外与 KB 矛盾 4 处; 判断项 3 处 |

## 1. A: 04 第七轮 (#208-217)

| # | 行 | 判定 | KB 出处 | 备注 |
|---|---|---|---|---|
| 208 | L996 | CORRECT | PC/assumptions.md:109; PC/examples.md:429 ("At least 2 other hybrid approaches would also be acceptable"); PC/spec.md PCSEQ Req | |
| 209 | L1394 | CORRECT | ch04:79 (§4.1.7 第 7 条: SUPP-- 的 RDOMAIN 填 2 字符); ch04:80 (第 8 条: 拆分 FA 的数据集级 RELREC 可填 4 字符) | |
| 210 | L2410 | CORRECT | SUPPQUAL/spec.md:31 USUBJID Req | 结论由 Req 直接推出，不算推断 |
| 211 | L454 | CORRECT | ch08:238 (AESOSP)、ch08 §8.4.3 示例 | 删掉了无出处的 "不能与标准变量重名" |
| 212 | L881 | CORRECT | DV/assumptions.md:17 (第 3 条: timing 变量可加入 DV) | |
| 213 | L2585 | CORRECT | FA/assumptions.md:9 (§6.4.1) | KB 原文还有 "or as a supplemental qualifier to such a record"，新文省略了，不算矛盾 |
| 214 | L278 | CORRECT | DM/assumptions.md:22-23 | |
| 215 | L292 | CORRECT | SE/spec.md:3 "One record per actual Element per subject" | |
| 216 | L1082 | CORRECT | DM/assumptions.md:22-23 | |
| 217 | L2177 | CORRECT | AG/spec.md §AGDOSU Core=Perm | "业务上有剂量就应给单位 (PET 常用 mCi/MBq)" 仍然不是 KB 内容，但已明确标为业务建议，并写明 "KB 不强制"，可接受 |

## 2. B: 指令修订 I1-I7

脚本是在原文件上原地修改，所以用 `git diff` 与清单比对。7 处 hunk 与清单一一对应。

| # | 判定 | KB 出处 |
|---|---|---|
| I1 | CORRECT | AE/spec.md: Exp 正好 16 个，与列表一致 |
| I2 | CORRECT | AE/spec.md 的 Timing 变量中只有 AESTDTC、AEENDTC 为 Exp，其余 (EPOCH/TAETORD/AESTDY/AEENDY/AEDUR/AEENRF/AEENRTPT/AEENTPT) 均为 Perm |
| I3 | CORRECT | 同 I1 |
| I4 | CORRECT | DM/spec.md:212, :221 ARMCD/ARM Exp |
| I5 | CORRECT | RELREC/spec.md:58-59 (RELTYPE 只在数据集级使用); ch08:160 (数据集级时 USUBJID 和 IDVARVAL 为空) |
| I6 / I7 | CORRECT | AE/spec.md §AEDECOD Role = Synonym Qualifier, Core = Req |

## 3. B: 四文件全文扫描

范围: gemini SKILL.md (299 行)、chatgpt system_prompt.md (107)、claude system_prompt.md (145)、notebooklm instructions.md (153)，全部逐行通读。提示工程措辞不计。

### 3.1 5 类内遗漏 (计入判定)

| 文件:行 | 类 | 原文 | KB | 修法 |
|---|---|---|---|---|
| notebooklm/instructions.md:100 | 计数 | `STUDYID → all 64 domains, Core=Req.` | KB 有 63 个 spec，STUDYID 出现在全部 63 个 (Python 遍历 `domains/*/spec.md` 统计); 同一包的 uploads/02_common_identifiers_and_timing.md:79 也写 63; 下面两行 DOMAIN 59、USUBJID 55 也是按 63 算的 | 改为 "all 63 domains" |
| notebooklm/instructions.md:10, :153 | 计数 | `176 independent Req variables` / `Req-variable coverage = 176/176 (∅ gap)` | KB 中 Core=Req 的不同变量名共 **186** 个。bucket 42 的名单漏了 10 个: ARM, ARMCD, ELEMENT, EPOCH, IDVAR, MIDS, NHOID, TAETORD, VISIT, VISITNUM (在 TA/TE/TV/SUPPQUAL/SM/MS 等域中为 Req)。所以 "∅ gap" 不成立 | 改为 186; 如果不重做 bucket 42，就删掉 "176/176 (∅ gap)" 的说法 |

### 3.2 5 类外、与 KB 明确矛盾 (不计入判定; 理由: 不属于 Core / 名称 / 域名 / 计数 / 指针，与 r5 口径一致。**建议必修**)

| 文件:行 | 原文 | KB |
|---|---|---|
| notebooklm/instructions.md:107 | `LBNRIND ... (C66769). Source: 34_ct_lb.md.` | LB/spec.md §LBNRIND CT = C78736 (C66769 是 AE Severity，同文件 :108 自己也这样写); 该 codelist 在 uploads/33_ct_general.md:2181，不在 34。改为 C78736、33_ct_general.md |
| notebooklm/instructions.md:104 | `Day 1 = first dose day` | ch04:871-876 §4.4.4: Day 1 = RFSTDTC (由 sponsor 定义; DM/assumptions.md:47 "usually" 首次给药)。改为 "Day 1 = RFSTDTC" |
| gemini/SKILL.md:191 | `ARMCD null assignment (observational / RWD / screen failure / unplanned): ARMCD → null; ARM → null` | 计划外治疗时 ARMCD/ARM 仍为计划分组，为空的是 ACTARMCD/ACTARM (DM/assumptions.md:22, :24; SE/examples.md:82 ARMCD=AR、ACTARMCD 为空、ARMNRS=UNPLANNED TREATMENT)。这正是 04 L269/L295 修过的同一错误。从括号里删掉 "unplanned"，另写 "unplanned → ACTARMCD/ACTARM null + ARMNRS='UNPLANNED TREATMENT' + ACTARMUD" |
| claude/system_prompt.md:36, :143 | `6 large MedDRA codelists ... e.g. C65047/C67154` | terminology/core/lb_part2.md、lb_part3.md: C65047 = Laboratory Test Code，C67154 = Laboratory Test Name，都不是 MedDRA (2536 个 term 这一数字正确)。改为 "large codelists" |

### 3.3 判断项 (不计分)

- notebooklm/instructions.md:97 `Timing variables (EPOCH, VISIT, VISITNUM, VISITDY, TAETORD) are mostly Perm`:
  - VISITNUM 在 KB 中 Exp 29 / Perm 5 / Req 2，多数是 Exp; 其余四个变量多数是 Perm。
  - 与 r2 §4.2 "VISITNUM Exp in Findings" 同属概括类，按先例不计分。
  - 建议把 VISITNUM 单列出来。
- gemini/SKILL.md:104/141 `BSTESTCD/BSTEST (Req, CT=C124300)`: C124300 只是 BSTESTCD 的 codelist，BSTEST 的是 C124299。
- gemini/SKILL.md:113 `XPT v5 ... 200-char label`: 不属于 KB 范围，无法对照 (XPT v5 通常是 40 字符 label、200 字符字符值，疑为笔误)。

### 3.4 已核实一致的事实 (摘要)

- SKILL:
  - 63 spec / 64 assumptions。
  - BE Events、BETERM Req、BECAT 示例 (BE/examples)。
  - RIN/VOLUME 在 C124300 中。
  - IS 第 2/5/6/8 条 (IS/assumptions.md:15-29) 及 ISTSTOPO 三值、不可扩展。
  - GF/CP 各变量名与 CT (C181177/C181172/C85492)，列出的 GF 禁用名在 KB 中均不存在。
  - PF→GF (ch10:382)。
  - SUPP-- 适用范围 (ch08:185)。
  - TSVAL-TSVALn (TS/assumptions.md:21)。
  - SUPPQUAL QNAM/QLABEL/QVAL/QORIG Req、QEVAL Exp C78735。
  - C142179 Extensible Yes (core/dm.md:19); C66770 为 VS 单位 codelist。
  - C66742 有 4 个值; C66767 不可扩展。
  - AESER 为 Record Qualifier/Exp; 只有 DM 有 SUBJID; KB 中没有 --DTF。
  - §4.4.3、§4.2.8.1 在 ch04 中存在。
- chatgpt: RELREC 7 个变量 (RELREC/spec.md); IS 第 2/5/8 条。
- claude:
  - 63 个域; 91 个 terminology 文件 (`find knowledge_base/terminology -name '*.md' | wc -l`)。
  - AE Example 2 中 FA 与 AEPRESP=Y 的关联 (AE/examples.md:21)。
  - C66742 有 4 个值; AESER Notes "Y and N"。
- notebooklm:
  - VARIABLE_INDEX 1523 (KB 不同变量名 1523)。
  - DOMAIN 59、USUBJID 55 (含所排除的域)。
  - --SEQ Req; AESER/AEREL Exp; AE Req 6 个。
  - C66769 AESEV; C66789 只有 NOT DONE; LBSTRESU→C71620。

## 4. 可复跑命令 (仓库根目录)

```bash
G=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md; W=.work/14_platforms_kb_refresh
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ
git show c7d80ced:$G > /tmp/a.md && python3 -B $W/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md \
 && for r in r2 r3 r4 r5 r6; do python3 -B $W/work/fix_gemini04_$r.py /tmp/a.md /tmp/e.md; done \
 && git show HEAD:$G | cmp - /tmp/a.md && echo HEAD_EQ_R6 && cp /tmp/a.md /tmp/b6.md \
 && python3 -B $W/work/fix_gemini04_r7.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md $G && echo REPRO_OK
diff /tmp/b6.md $G
git diff -U0 -- releases/v1.6/self_deploy/gemini/sdtm-pedia/SKILL.md releases/v1.6/self_deploy/chatgpt releases/v1.6/self_deploy/claude
# 计数核对: STUDYID 域数、不同 Req 变量名数、bucket 42 漏掉的名字
python3 - <<'PY'
import re,glob
req={};stud=0
for f in glob.glob('knowledge_base/domains/*/spec.md'):
    v=None; t=open(f).read(); stud+=('### STUDYID' in t)
    for l in t.splitlines():
        m=re.match(r'### ([A-Z][A-Z0-9]+)\s*$',l); v=m.group(1) if m else v
        if l.startswith('- **Core:** Req') and v: req[v]=1
b=open('releases/v1.6/self_deploy/notebooklm/uploads/42_req_variable_coverage_audit.md').read().split('Part B')[-1]
toks=set(re.findall(r'`([A-Z][A-Z0-9]{1,7})`',b))|set(re.findall(r'^\|\s*\d*\s*\|?\s*`?([A-Z][A-Z0-9]{1,7})`?\s*\|',b,re.M))
print('STUDYID domains',stud,'| distinct Req',len(req),'| missing from bucket 42',sorted(set(req)-toks))
PY
grep -A8 '^### LBNRIND$' knowledge_base/domains/LB/spec.md | grep Controlled; sed -n 871,876p knowledge_base/chapters/ch04_general_assumptions.md
sed -n 82p knowledge_base/domains/SE/examples.md; grep -rn '^## .*(C65047)\|^## .*(C67154)' knowledge_base/terminology
```

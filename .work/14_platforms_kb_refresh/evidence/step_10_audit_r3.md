# Step 10 — Gemini 04 第三轮修订 (attempt 3) 独立复核

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28` (`git diff --quiet` 为真).
> 对象: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md` (2830 行).

## 0. 总判定: **FAIL**

| 项 | 结果 |
|---|---|
| 复现 (两步 + r3 脚本 + cmp) | REPRO_OK, "applied 57 round-3 edits" |
| #141-197 逐条 | CORRECT 56 / PARTLY 1 (#150) / WRONG 0 |
| r2 遗留项 (#125, R1-R14, §4.2-§4.4) | 全部已处理 (见 §2) |
| 全文复扫 (5 类) | 新发现遗漏 **1** 处: L295 DM assumptions §4.a.iii 指针被套到它不覆盖的场景 (指针类) |
| --TESTCD= / QNAM= / --PARMCD= 取值按 ch04:247 检查 | 全部合规 (59 个取值, 0 违规) |

FAIL 的依据: 判定标准是 "5 类内出现任何 WRONG 或遗漏即 FAIL"。本轮 57 处修改没有 WRONG。FAIL **只由 1 处遗漏触发**: L295 本轮没有改动，r2 当时只核对了 §4.a.iii 这个条目是否存在 (存在)，没有核对它所支撑的说法，所以漏判。这次按协调方要求逐条对照内容后才发现。归入指针类的理由: 该指针引用的 DM/assumptions.md:23 只覆盖“换组”一种情况，而同一句列出的另外两种情况与 :22、:24 的规定相反。这与 r2 §4.2 中的 04 内部交叉引用、概括措辞性质不同。#150 PARTLY 是本轮编辑造成的行内矛盾 (新加的句子与保留的旧句相冲)，不对应 r2 的任何计分项。

## 1. #141-197 逐条

行号用 attempt 2 产物的编号。清单 L2411 之后的行号实际是 attempt 3 的编号 (整体少 1)，属于记账问题，见 §5。

| # | 判定 | KB 依据 (文件:行) | 推断 / 备注 |
|---|---|---|---|
| 141 | CORRECT | domains/AE/assumptions.md:30 (2.c "required ... must have a value"); AE/spec.md AEDECOD Req | |
| 142 | CORRECT | chapters/ch08_relationships.md:224 (§8.4.2 单一 SUPPQUAL 已废止; suppdm.xpt; SUPPFAMH) | |
| 143 | CORRECT | domains/SUPPQUAL/spec.md:31 USUBJID Req | |
| 144 | CORRECT | SUPPQUAL/spec.md:34 IDVAR; ch08:214 (§8.4.1; DM 父记录 IDVAR/IDVARVAL 为空) | |
| 145 | CORRECT | ch08:214 §8.4.1; SUPPQUAL/spec.md:31, :59 | **推断**: "研究层级信息放 TS 等" KB 无明文 |
| 146 | CORRECT | ch08:224 | |
| 147 | CORRECT | domains/TR/examples.md:23 起 (SUMDIAM 5 处, SCREEN 访视) | |
| 148 | CORRECT | domains/MB/examples.md:17; terminology microbiology_part2.md:405 (MCORGIDN) | |
| 149 | CORRECT | QS/spec.md:59 QSTESTCD Req; ch04:247 (EQ5D0201 ≤8) | |
| 150 | **PARTLY** | UR/assumptions.md:5; UR/spec.md §URTESTCD (COUNT/LENGTH/RBLDFLW); LB/assumptions.md:56 | 新增句 "尿常规 ... 放 LB (LBCAT=URINALYSIS)" 正确，但同一行 (L2670 新号) 开头仍写 "承载尿检 (urinalysis) 项 + 其他泌尿系统 findings"，前后矛盾。修法: 删掉 "承载尿检 (urinalysis) 项 +" |
| 151 | CORRECT | UR/spec.md:86, :90 (URNSTSCD C129942) | |
| 152 | CORRECT | chapters/ch04_general_assumptions.md:1409-1410 | |
| 153 | CORRECT | domains/TI/spec.md:5-68 (8 个变量) | |
| 154 | CORRECT | domains/PC/assumptions.md:19 (第 2 条 = CT Rules for PK) | |
| 155 | CORRECT | ch04 §4.5.1.1 (:1245); LB/assumptions.md:76 (第 7 条 LBORRESU 用 UNIT) | |
| 156 | CORRECT | 同 155 | |
| 157 | CORRECT | 本文件 §3.1 第 18 条 = C142179 | |
| 158 | CORRECT | chapters/ch02_fundamentals.md:61-68 §2.4 | |
| 159 | CORRECT | domains/*/spec.md: USUBJID 非 Req 只有 RELREC:31、RELSUB:22 (均 Exp) | |
| 160 | CORRECT | 同 159 | |
| 161 | CORRECT | CP/spec.md:461, IE/spec.md:110, SC/spec.md:164 VISITNUM Perm | |
| 162 | CORRECT | DM/spec.md:137 SITEID Req; DM Req 7 个 | 见 §4 非计分: 该段 Exp 列表漏 RFXENDTC (DM Exp 共 17 个，只列 16 个，是改动前就有的问题) |
| 163 | CORRECT | Events 7 域 AE/BE/CE/DS/DV/HO/MH (各 spec.md:3) | |
| 164-167 | CORRECT | domains/FA/spec.md:1 | |
| 168 | CORRECT | OE/spec.md:257, :266 OELOC/OELAT Exp; OE/examples.md:14 起 INTP/CUPDISC/LENSSTAT | "EYE" 出自 OE examples:100-103 中的 PR 行 |
| 169 | CORRECT | terminology C78736 四个值 (general_part4.md:69-72) | |
| 170 | CORRECT | terminology/core/trial_design.md:26 (C66738), :156 (C67152), :5 (C66788) | |
| 171 | CORRECT | 本文件 §18.4 (DS DEATH → DTHDTC) | |
| 172 | CORRECT | ch08:191, :238 (AESOSP/AETRTEM 示例) | **推断**: "不能与该域标准变量重名" KB 无明文 |
| 173 | CORRECT | ch08:238; ch04:582 (AELOC1) | |
| 174 | CORRECT | RELREC/spec.md:68 | |
| 175 | CORRECT | MS/examples.md:24 (MICROSUS, MIC); microbiology_part1.md:40; MS/spec.md:104 MSAGENT Exp | |
| 176 | CORRECT | ch04:566-568 (§4.2.8.3 MULTIPLE + 编号 QNAM) | |
| 177 | CORRECT | ch04 §4.4.5 (:896) | **推断**: DV spec 未列 VISITNUM，可作为 timing 变量添加 |
| 178 | CORRECT | ch04:1564-1576 §4.5.9; LB/spec.md:356 LBLOBXFL Exp, :365 LBBLFL Perm | |
| 179 | CORRECT | FA/assumptions.md:7 §6.4.1; FA/spec.md:1 | **推断**: "PD biomarker 放 LB" KB 无明文 |
| 180 | CORRECT | PC/spec.md:1, PP/spec.md:1 | |
| 181-182 | CORRECT | ch08:166-167 (TU/TR 数据集级); ch08:110-117 | |
| 183-184 | CORRECT | SM/spec.md:1 (Subject Disease Milestones); ch04:1183 §4.4.11 | |
| 185-195 | CORRECT | terminology/core/: general_part4.md:16 C66789; interventions.md:122 C66726; ae.md:30 C66768; ae.md:20 C111110; general_part3.md:5 C85492; general_part4.md:270 C78734; interventions.md:483 C66729; general_part4.md:398 C181175; general_part2.md:14 C177908; general_part4.md:89 C177910; general_part4.md:100 C179588 | |
| 196 | CORRECT | terminology/core/trial_design.md:151 TRT, :142 STYPE, :152 TTYPE | |
| 197 | CORRECT | RP/examples.md:19 (PREGST, 结果 N/Y) | |

## 2. r2 遗留项覆盖

| r2 项 | 对应 | 状态 |
|---|---|---|
| #125 | #158 | 已处理 |
| R1 / R2 / R3 / R4 | #141 / #143-145 / #142,#146 / #145 (删 STUDYGROUP) | 已处理 |
| R5 / R6 / R7 | #147 / #148 / #149 | 已处理 |
| R8 (URTESTCD "SPEC_GRAV" 命名) | #150-151 | 已处理 (SPEC_GRAV 已删; #150 的 PARTLY 来自本轮新加句子与旧句的矛盾，与 R8 无关) |
| R9 / R10 / R12 / R13 / R14 | #152 / #153 / #154 / #155-156 / #157 | 已处理 |
| §4.2 | #159-173, #179 | 已处理 |
| §4.3 | #174-184 | 已处理 |
| §4.4 | #185-197 (另有 VACUITY→#168, ORG→#148) | 已处理 |

## 3. 全文复扫

1. 复现: attempt 2 重建后加跑 `fix_gemini04_r3.py`，再与工作区 `cmp`，结果一致。b2→a3 共 50 个 hunk。
2. diff 与清单比对: 清单之外没有改动。差异只有两种: (a) 多行编辑的第二行未逐行列出 (455/775/898/1035/2376/2405-2406/2409-2410); (b) L2411 之后清单行号少 1 (见 §5)。
3. 旧错误模式残留 grep: 无输出。
4. Core 扫描: 只剩 L1546 (反问句) 和 L1983 (IE.TAETORD 前缀误判)，与 r2 相同，属预期误报。
5. 域名扫描: 命中的都是括号说明 (如 "DS (DSDECOD=...)" 或 Class 标注)，不是域名，无错误。
6. §8 全表: 64 行，KB 63 个 spec 全部覆盖，issues=1 (DI 无 spec，属预期)。
7. **取值命名** (ch04:247; QNAM 同规则): §6 脚本输出 59 行 ok (去重后 46 个 "变量 取值" 对，其中混入 'Y'/'CR'/'PR'/'SD' 等相邻结果值，也都合规)，全部 ≤8 字符且只含字母、数字、下划线，例如 EQ5D0201、MCORGIDN、DRUG_A、AEACNOT1、CMINDC2。被标 BAD 的都是中文说明、符号或同行其他变量的值 (QVAL "HYPERTENSION"/"25.4"、QSTEST "EQ5D02-Mobility" L845、RSORRES "CR/PR/SD/PD/NE" L2263)，不是 QNAM/TESTCD 取值。
8. **章节指针 (r2 §6 第 8 步)**: 分别对 b2 和 a3 提取 `§` 指针行并 diff，新增或改动的指针有 ch02 §2.4 (ch02:61)、ch04 §4.5.1.1 (ch04:1245)、LB 第 7 条、PC 第 2 条、AE 第 2 条 c 款，以及 04 内部的 §1.25 / §4.1 / §12.4 / §18.4 / §19 / §3.1 第 18 条。对应标题都存在 (04 L1002/1282/1903/2330/2369/1216)，内容也支撑原句。没有新的指针错误。
9. **--PARMCD**: TSPARMCD 取值 AGEMIN/AGEMAX/PLANSUB/TRT/INDIC/OBJPRIM/OBJSEC/TCNTRL/TDIGRP/RANDOM/TBLIND/STYPE/TTYPE 均在 terminology/core/trial_design.md 中存在，且都 ≤8。
10. **assumptions 指针逐条**:

| 文中指针 (行) | KB 条目 | 结论 |
|---|---|---|
| CM §2.a (46,70,71,76,1491,1495) | CM/assumptions.md:16 | 一致 |
| AE §7.a (86,113,1066,1706) | AE/assumptions.md:55-58 | 一致 |
| AE §7.c (115,426) | AE:67 | 一致 |
| AE §7.d (172,188,202,1709); §7.a-d (119) | AE:68 | 一致 |
| AE §4.d (609) | AE:41 | 一致 |
| AE §10 (1190) | AE:78 | 一致 |
| AE 第 2 条 c 款 (1703) | AE:30 | 一致 |
| PC 第 2 条 (239) | PC/assumptions.md:19 | 一致 |
| PC §6.3.5.9 / §6.3.5.9.3 (962,970,998,1759) | PC/assumptions.md:3, :23 | 一致 |
| DM §4, §4.a (276,300,1037) | DM/assumptions.md:19-24 | 一致 |
| DM §4.a.ii (300) | DM:22 | 一致 |
| **DM §4.a.iii (295)** | DM:23 | **错用 (遗漏, 指针类)**, 见 §4 |
| DM §6 (2764) | DM:35 | 一致 |
| DM §10.c (2171) | DM:49 | 一致 |
| FA §6.4 (923) | FA/assumptions.md:3 | 一致 |
| MS (3, 4) (1015) | MS/assumptions.md:23-27 | 一致 |
| DI §9.1 (1677) | DI/assumptions.md:10 | 一致 |
| MH §5.a (2321,2361) | MH/assumptions.md:46 | 一致 |
| LB 第 7 条 (2539,2621) | LB/assumptions.md:76 | 一致 |
| PR assumptions (2232) | PR/assumptions.md:24 (第 3 条只定义 PRINDC) | "建议填" 属**推断**，非计分 |

## 4. 遗漏与非计分项

**计分遗漏 (1)**

- **L295 (指针类)**: 原文 `当受试者换组 / 未治 / UNPLANNED TREATMENT 时 ACTARMCD ≠ ARMCD, 正合 assumption §4.a.iii (ARMNRS 不必填, 因 ARMCD≠ACTARMCD 已自解释)`。
  - KB DM/assumptions.md:23 (§4.a.iii) 只适用于 ARMCD 和 ACTARMCD 都有值的情况，也就是换组。
  - "未治" 时 ACTARMCD 为空，按 DM:22 (§4.a.ii) ARMNRS **必须**填 (KB 示例 DM/examples.md:38 即 "ASSIGNED, NOT TREATED")。
  - "UNPLANNED TREATMENT" 本身就是 ARMNRS 的取值，按 DM:24 (§4.a.iv) 还要填 ACTARMUD。
  - 这一句也和同节 L280 自己列出的 ARMNRS 取值矛盾。
  - 修法: 改为 "换组时 ARMCD≠ACTARMCD 即足以说明，ARMNRS 不填 (§4.a.iii)；未治 → ACTARMCD 空、ARMNRS='ASSIGNED, NOT TREATED' (§4.a.ii)；计划外治疗 → ARMNRS='UNPLANNED TREATMENT' + ACTARMUD (§4.a.iv)"。

**PARTLY (1)**: #150 / L2670 (新号) 行内矛盾，见 §1。

**非计分 (判断项)**

- L1035 DM Exp 列表漏 RFXENDTC (DM/spec.md 中 Exp=17)，同段的 Req 和 Perm 列表都是完整的，读者可能误以为 RFXENDTC 不属于 DM。
- L1047 PC Exp 列表漏 VISITNUM 和 PCDTC。LB/VS 两段有 "(其余 timing 变量为 Perm)" 的说明，PC 段没有。

## 5. 记账问题 (非计分)

edits 清单 #160/#167/#155/#179/#180/#197/#156/#148/#175/#168/#150/#151/#171/#184/#146 写的是 attempt 3 的行号 (比 attempt 2 少 1)，与 brief 说的 "attempt 2 行号" 不一致。建议统一改为 attempt 2 行号，或在表头注明。

## 6. 可复跑命令 (仓库根目录)

```bash
G=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md; W=.work/14_platforms_kb_refresh
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ_TAG
git show HEAD:$G > /tmp/a.md && python3 -B $W/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md \
  && python3 -B $W/work/fix_gemini04_r2.py /tmp/a.md /tmp/e.md && cp /tmp/a.md /tmp/b2.md \
  && python3 -B $W/work/fix_gemini04_r3.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md $G && echo REPRO_OK
# diff 与清单 #141-197 比对
diff /tmp/b2.md $G | grep -E '^[0-9]' | python3 -c "
import sys,re
ch=set()
for l in sys.stdin:
    p=list(map(int,re.split('[acd]',l)[0].split(','))); ch|=set(range(p[0],p[-1]+1))
lst=set()
for m in re.finditer(r'^\| (1[4-9]\d) \|(.*)$',open('$W/evidence/step_10_g04_edits.md').read(),re.M):
    if 141<=int(m.group(1))<=197: lst|=set(int(x) for x in re.findall(r'L(\d+)',m.group(2)))
print('changed-not-listed',sorted(ch-lst)); print('listed-not-changed',sorted(lst-ch))"
# 取值命名 (QNAM / --TESTCD / --PARMCD)
python3 - $G <<'PY'
import re,sys
for i,l in enumerate(open(sys.argv[1]),1):
    for m in re.finditer(r'(QNAM|[A-Z]{2}TESTCD|[A-Z]{2}PARMCD)\b',l):
        t=l[m.end():m.end()+60]; mm=re.match(r'\s*(?:=|:|\s)\s*(?:\*\*)?[`"]?([^\s`",;)|/(]+)',t)
        c=re.findall(r'"([^"]{1,30})"',t)[:3]+([mm.group(1)] if mm else [])
        for v in set(x.strip('*.') for x in c):
            if v and v not in('Req','Exp','Perm'):
                print(('BAD ' if len(v)>8 or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',v) else 'ok  ')+f'L{i} {m.group(1)} {v!r}')
PY
for c in AGEMIN AGEMAX PLANSUB TRT INDIC OBJPRIM OBJSEC TCNTRL TDIGRP RANDOM TBLIND STYPE TTYPE; do grep -cE "^\| C[0-9]+ \| $c \|" knowledge_base/terminology/core/trial_design.md; done
# assumptions 指针
grep -n 'assumptions' $G | cut -c1-200
sed -n 22,24p knowledge_base/domains/DM/assumptions.md; sed -n 276,296p $G     # L295 遗漏
sed -n 2670p $G                                                                  # #150 PARTLY
```

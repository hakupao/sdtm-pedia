# Step 10 — Gemini 04 第五轮修订 (attempt 5) 独立复核

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28` (`git diff --quiet` 为真).
> 对象: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md`

## 0. 总判定: **PASS** (按本轮口径: 原 5 类 + DM §4.a 专项)

| 项 | 结果 |
|---|---|
| 复现 (r1→r5 + cmp) | REPRO_OK; 五轮分别 applied 75/64/57/4/1 |
| #202 | CORRECT |
| DM §4.a 专项 (全文) | 检索到的所有陈述 (§2 表) 均与 KB 一致 |
| r4 全部脚本 | 输出与 r4 逐行相同 (只剩已知误报); 清单行号核对无误 |
| 全文规则性陈述通读 | 与 KB 明确矛盾 5 处，均不在验收口径内，**不计入判定**，各自理由见 §3。建议发布前一并修 |

## 1. #202 (L269)

**CORRECT**。新文 `ACTARMCD 必须是 TA 中的 ARMCD; 实际治疗不对应任何 Arm 时 ACTARMCD / ACTARM 留空, ARMNRS="UNPLANNED TREATMENT", ACTARMUD 填说明`。

KB 依据:
- DM/spec.md:230 起 §ACTARMCD Notes "must be a value of ARMCD in the Trial Arms dataset"
- DM/assumptions.md:22 (4.a.ii)、:24 (4.a.iv)
- SE/examples.md:82

与 L295 (#199) 不再矛盾。备注 (不计分): 句中省略了 "多阶段分组除外"，但同节 L296 已写明这一例外。

## 2. DM §4.a 专项: 全文检索与 KB 逐处对照

检索词: ARMNRS / ACTARMUD / ACTARM(CD) / SCREEN FAILURE / NOT ASSIGNED / NOT TREATED / UNPLANNED / 与 TA.ARMCD 的约束。

| 04 行 | 结论 | KB |
|---|---|---|
| 255-258 (变量表) | 一致 | DM/spec.md:230-264 |
| 262-263, 739, 1895 (ARM(CD)/ACTARMCD 取自 TA) | 一致 (L262、L1895 写了 multistage 例外; L263、L739 未写，属省略不算矛盾) | DM/spec.md §ARMCD/§ACTARMCD Notes; DM/assumptions.md:19 |
| 269 (#202) | 一致 | 见 §1 |
| 275, 278, 284-285, 290, 293-294, 1037, 1082, 1463, 2769 (ACTARM 属 DM、Exp、非 ADaM/EX) | 一致 | DM/spec.md:230-246 |
| 279 (ARMNRS 四个示例值, "L250-255") | 一致 | DM/spec.md:248-255 |
| 280-282 (ACTARMUD 语义; 六个变量都是 Exp; 只有 ARMNRS 绑定 C142179) | 一致 | DM/spec.md:248-264 |
| 295 (换组 / 未治 / 计划外) | 一致 | DM/assumptions.md:22-24; DM/examples.md:28, :38 |
| 296 (ACTARMCD 必须取 TA 值, 多阶段除外) | 一致 | DM/spec.md §ACTARMCD |
| 299-300 (指针) | 一致 | DM/spec.md 各 Order; DM/assumptions.md:22 |
| 1035 (Exp 列表 17 个) | 一致 | DM/spec.md |
| 1739 (ARMCD/ACTARMCD ≤20) | 一致 | DM/spec.md §ARMCD、§ACTARMCD Notes |
| 1745 (ARM 或 ACTARM 为空时必填 ARMNRS) | 一致 | DM/assumptions.md:21-22 |
| 1994, 1997, 2335, 2344, 2770, 2772 (SCREEN FAILURE → ARMNRS) | 一致 | DM/examples.md:36 |

判断项 (不计分): L278 和 L1082 写 "换组/脱落后与 ARM 不一致"。KB 没有讲 "治疗中途脱落" 时 ACTARMCD 怎么填。按 DM:23，只要所受治疗与某个 arm 一致，ACTARMCD 就等于该 arm；只有分配后完全未治疗才为空 (DM:22)。建议把 "脱落" 改成 "未治疗" 或删掉。KB 没有明文，所以不计入判定。

## 3. 全文规则性陈述通读: 与 KB 明确矛盾的条目

**方法**:
- 对全文 (§8 L1580-1690 总表除外) 抽出含 必须/必填/不得/禁/只能/不能/不可/唯一/一律/永远/只有/仅 的 111 行，逐行判断，涉及 KB 的都对照了原文。
- 其余行已由 r1-r4 的逐类脚本 (Core / 命名 / 域名 / 计数 / 指针) 和逐条复核覆盖。
- 限制: 不含上述关键词的叙述性规则句，本轮没有逐句人工通读。

| 04 行 | 原文 | KB | 不计入的理由 |
|---|---|---|---|
| 353 | `MHTERM 必须是诊断术语 (MedDRA PT)` | MH/assumptions.md:18 MHTERM 是 verbatim term; :20 字典 PT 放在 MHDECOD | 属于变量语义/用法，不在 5 类和 §4.a 内。**最实质的一条，建议必修**: 改为 "MHTERM 填病史原文 (verbatim)，字典 PT 放 MHDECOD" |
| 751 | `C66742 No Yes Response 只许 "Y"/"N"` | terminology/core/general_part4.md:5-14: C66742 不可扩展，共 4 个值 N / NA / U / Y | CT 取值，历来列为 "范围外"。建议改为 "只许 codelist 内已有的 Term" |
| 752 | `C66767 Action Taken with Study Treatment 多数是 extensible` | terminology/core/ae.md:7 C66767 "Extensible: No" | CT 属性，范围外。例子选错了，建议换成 extensible 的 codelist 或删掉 |
| 1151-1152 | `AEDECOD 必须是 MedDRA PT`; `AELLT ... 可选` | AE/assumptions.md:30 "standard dictionary **such as** MedDRA"; AE/spec.md AELLT Core=Exp | 前半句把 "如 MedDRA" 说成强制 (概括过度); 后半句 "可选" 不是 Core 值标签，按 r2 §4.2 "OELAT 必填" 的先例归为判断项 |
| 2343 | `DS.DSDECOD="DEATH" → DM.DTHDTC 必填` | DM/spec.md §DTHFL "Should be populated even when the death date is unknown" (即 DTHDTC 可以为空); DTHDTC Core=Exp | 同上先例 ("必填" 对 Exp 变量的口径); 建议改为 "DTHFL='Y'; 已知死亡日期则填 DTHDTC" |

另有一处推断，不算矛盾: L2177 `AGDOSU ... 必填`。KB 中 AGDOSU 是 Perm，"必填" 是业务建议，KB 没有明文。

## 4. 可复跑命令 (仓库根目录)

```bash
G=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md; W=.work/14_platforms_kb_refresh
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ
git show HEAD:$G > /tmp/a.md && python3 -B $W/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md \
 && python3 -B $W/work/fix_gemini04_r2.py /tmp/a.md /tmp/e.md && python3 -B $W/work/fix_gemini04_r3.py /tmp/a.md /tmp/e.md \
 && python3 -B $W/work/fix_gemini04_r4.py /tmp/a.md /tmp/e.md && cp /tmp/a.md /tmp/b4.md \
 && python3 -B $W/work/fix_gemini04_r5.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md $G && echo REPRO_OK
diff /tmp/b4.md $G
grep -nE 'ARMNRS|ACTARM|SCREEN FAILURE|NOT ASSIGNED|NOT TREATED|UNPLANNED|TA\.ARMCD' $G | cut -c1-200
grep -nE '必须|必填|不得|禁|只能|不能|不允许|唯一|不可|严禁|一律|总是|永远|绝不|\bmust\b|\bnever\b|只有|仅' $G | awk -F: '$1<1579||$1>1690' | cut -c1-200
sed -n 5,14p knowledge_base/terminology/core/general_part4.md; sed -n 5,8p knowledge_base/terminology/core/ae.md
sed -n 18,20p knowledge_base/domains/MH/assumptions.md; sed -n 30p knowledge_base/domains/AE/assumptions.md
grep -A8 '^### DTHFL$' knowledge_base/domains/DM/spec.md | grep Notes
# r4 全部扫描: 见 step_10_audit_r4.md §5、r3 §6、r2 §6
```

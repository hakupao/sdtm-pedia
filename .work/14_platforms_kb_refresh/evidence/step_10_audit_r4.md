# Step 10 — Gemini 04 第四轮修订 (attempt 4) 独立复核

> 复核人: critic (独立 subagent, 只读; 本文件是唯一写入). 日期 2026-12-18. KB = tag `kb-2026.11.28` (`git diff --quiet` 为真).
> 对象: `releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md`

## 0. 总判定: **FAIL** (单一项)

| 项 | 结果 |
|---|---|
| 复现 (r1→r2→r3→r4 + cmp) | REPRO_OK; 四轮分别 applied 75 / 64 / 57 / 4 |
| #198-201 | CORRECT 4 / PARTLY 0 / WRONG 0 |
| r3 遗留 (#150、L295、L1035、L1047) | 全部已处理 |
| 清单行号 | 三轮全部正确 (见 §2) |
| 全文复扫 (r3 全部脚本) | 与 r3 输出逐行相同，只剩已知误报 |
| **DM §4.a 专项全文检索** | **1 处与 KB 矛盾: L269** |

判 FAIL 的依据:

- L269 位于 §1.6 "中途换组" 表的 DM 行，原文: `ARMCD="A", ACTARMCD="B" (或者 ACTARMCD 填特殊值, ACTARMUD 填自由文本)`。
- 这与 KB 矛盾，三处 KB 证据:
  - DM/spec.md §ACTARMCD 的 CDISC Notes: 除多阶段分组外，ACTARMCD "must be a value of ARMCD in the Trial Arms dataset"，不存在"特殊值"。
  - DM/assumptions.md:22 (§4.a.ii) 与 :24 (§4.a.iv): 计划外治疗时 ACTARMCD/ACTARM 为空，ARMNRS="UNPLANNED TREATMENT"，ACTARMUD 填说明。
  - SE/examples.md:82: KB 示例中 ACTARMCD 和 ACTARM 为空，ARMNRS="UNPLANNED TREATMENT"，ACTARMUD="Drug B dispensed for part of Drug A element"。
- 本句与本轮新改的 L295 (#199) 也互相矛盾。L295 已经写对。
- 分类说明:
  - 这句没有来源指针，严格说属于原 5 类之外的规则陈述。
  - 但本轮协调方把 "DM §4.a 相关陈述逐处对照 KB" 列为专项验收项，所以按遗漏计。
  - 如果协调方只按原 5 类口径判，本轮结论是 "5 类内 PASS，§4.a 专项 1 处待修"。
- r1 到 r3 都没登记这一处。
- 修法: 把括号改为 `(若实际治疗不属于任何 TA 中的 arm: ACTARMCD/ACTARM 留空, ARMNRS="UNPLANNED TREATMENT", ACTARMUD 填自由文本描述; DM/assumptions.md §4.a.ii/iv)`。

## 1. #198-201 逐条

| # | 行 | 判定 | KB 依据 |
|---|---|---|---|
| 198 | L2670 | CORRECT | UR/assumptions.md:5; LB/assumptions.md:56。删掉 "承载尿检 (urinalysis) 项" 后，行内不再矛盾 |
| 199 | L295 | CORRECT | DM/assumptions.md:22 (ii), :23 (iii), :24 (iv); DM/examples.md:28, :38 ("ASSIGNED, NOT TREATED") |
| 200 | L1035 | CORRECT | DM/spec.md: Exp 共 17 个，现已全部列出 (新增 RFXENDTC) |
| 201 | L1047 | CORRECT | PC/spec.md: Exp 共 10 个 (PCORRES…PCSPEC、PCLLOQ、VISITNUM、PCDTC)，现已全部列出 |

## 2. 清单行号核对

方法: 每轮输入 vs 输出 diff，与清单 `L<n>` 比对。

| 轮次 | 清单有但未改 | hunk 起始行不在清单 |
|---|---|---|
| r2 (#77-140, b1→b2) | 无 | 无 |
| r3 (#141-197, b2→b3) | 无 | 2376 (属于 #142 两段改动的第二段，清单内容已包含) |
| r4 (#198-201, b3→a4) | 无 | 无 |

结论: 行号现在都按各轮输入原文计算，正确。

## 3. 全文复扫 (r3 全部脚本)

- 旧模式残留 grep 无输出。
- Core 扫描只剩 L1546 (反问句) 和 L1983 (IE.TAETORD 前缀误判)。
- 域名扫描命中的都是括号说明。
- §8 全表 64 行，63 个 spec 全覆盖，issues=1 (DI)。
- QNAM / --TESTCD / --PARMCD 取值: 59 行 ok，BAD 都是说明文字或 QVAL/QSTEST/RSORRES。
- 指针行数 381 = r3。
- 以上与 r3 输出逐行一致 (`diff` 为空)。

## 4. DM §4.a 专项 (全文检索 ARMNRS / ACTARMUD / ACTARMCD 为空 / SCREEN FAILURE / NOT ASSIGNED / NOT TREATED / UNPLANNED)

| 04 行 | 陈述 | KB | 结论 |
|---|---|---|---|
| 257 | ARMNRS: ARM/ACTARM 为空的原因代码 | DM/spec.md:255 | 一致 |
| 258, 280 | ACTARMUD: 实际 arm 不属于任何 planned arm 时的说明 | DM/spec.md ACTARMUD Notes | 一致 |
| **269** | ACTARMCD 可 "填特殊值" + ACTARMUD | DM/spec.md ACTARMCD Notes; DM/assumptions.md:22, :24; SE/examples.md:82 | **矛盾** (见 §0) |
| 279 | ARMNRS 示例四个值 | DM/spec.md:255 | 一致 |
| 281-282 | 六个 arm 变量均 Exp; 只有 ARMNRS 绑定 C142179 | DM/spec.md | 一致 |
| 295 | 换组 / 未治 / 计划外三种情形 | DM/assumptions.md:22-24 | 一致 (#199) |
| 300 | §4.a.ii: ACTARMCD 为空则 ARMNRS 必填 | DM/assumptions.md:22 | 一致 |
| 1745 | ARM 或 ACTARM 为空时必填 ARMNRS | DM/assumptions.md:21-22 | 一致 |
| 1994, 1997, 2335, 2344, 2772 | screen failure → DM.ARMNRS="SCREEN FAILURE" | DM/examples.md:36 | 一致 |
| 2770 | ARMNRS 用 C142179 | DM/spec.md:255 | 一致 |

## 5. 可复跑命令 (仓库根目录)

```bash
G=releases/v1.6/self_deploy/gemini/sdtm-pedia/04_business_scenarios_and_cross_domain.md; W=.work/14_platforms_kb_refresh
git diff --quiet kb-2026.11.28 -- knowledge_base && echo KB_EQ
git show HEAD:$G > /tmp/a.md && python3 -B $W/work/fix_gemini04.py /tmp/a.md knowledge_base /tmp/e.md && cp /tmp/a.md /tmp/b1.md \
 && python3 -B $W/work/fix_gemini04_r2.py /tmp/a.md /tmp/e.md && cp /tmp/a.md /tmp/b2.md \
 && python3 -B $W/work/fix_gemini04_r3.py /tmp/a.md /tmp/e.md && cp /tmp/a.md /tmp/b3.md \
 && python3 -B $W/work/fix_gemini04_r4.py /tmp/a.md /tmp/e.md && cmp /tmp/a.md $G && echo REPRO_OK
chk(){ diff $1 $2 | grep -E '^[0-9]' | python3 -c "
import sys,re
ch=set();first=set()
for l in sys.stdin:
    p=list(map(int,re.split('[acd]',l)[0].split(','))); ch|=set(range(p[0],p[-1]+1)); first.add(p[0])
lst=set()
for m in re.finditer(r'^\| (\d+) \|(.*)$',open('$W/evidence/step_10_g04_edits.md').read(),re.M):
    if $3<=int(m.group(1))<=$4: lst|=set(int(x) for x in re.findall(r'L(\d+)',m.group(2)))
print('$3-$4 listed-not-changed',sorted(lst-ch),'| hunk-start-not-listed',sorted(first-lst))"; }
chk /tmp/b1.md /tmp/b2.md 77 140; chk /tmp/b2.md /tmp/b3.md 141 197; chk /tmp/b3.md $G 198 201
grep -nE 'ARMNRS|ACTARMUD|ACTARMCD[^|]{0,30}(空|null|Null)|SCREEN FAILURE|NOT ASSIGNED|NOT TREATED|UNPLANNED' $G | cut -c1-200
sed -n 21,24p knowledge_base/domains/DM/assumptions.md; sed -n 82p knowledge_base/domains/SE/examples.md
grep -A8 '^### ACTARMCD' knowledge_base/domains/DM/spec.md | grep 'must be a value'
# r3 全部扫描: 见 step_10_audit_r3.md §6 与 step_10_audit_r2.md §6
```

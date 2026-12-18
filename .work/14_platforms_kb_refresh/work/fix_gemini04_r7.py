#!/usr/bin/env python3
"""Gemini 04 第七轮修订 (S10 收尾 2): 把复核报告标为"KB 无明文/推断"的新文改回 KB 口径 (audit #61/#102/#145/#172/#177/#179, r5 判断项).
在 fix_gemini04_r6.py 产物上运行.
用法: python3 fix_gemini04_r7.py <04.md> <edits.md>
"""
import sys
from pathlib import Path

F, LOG = Path(sys.argv[1]), Path(sys.argv[2])
s = s0 = F.read_text()
FA = "Findings About Events or Interventions"

# (复核编号, 类别, 原文, 新文, KB 出处)
E = [
("推断#61", "说过头", "- ❌ 在同一 RELID 下用 PCSEQ 和 PCGRPID 重复引用同一批 PC 记录 (注意: PCSEQ 是 Req, 必须有值; KB 也允许 GRPID 与 SEQ 混用的 hybrid 做法, 只是不要重复引用)",
 "- 注意: 不必在 GRPID 和 SEQ 之间择一, KB 允许二者混用的 hybrid 做法; PCSEQ 是 Req, 每条 PC 记录都有值",
 "domains/PC/assumptions.md:109 (hybrid); PC/spec.md §PCSEQ Core=Req"),
("推断#102", "说过头", "- RELREC 中只有拆分 FA 的数据集级关系才可在 RDOMAIN 填 4 字符 dataset name (如 \"FACM\"); 其他情况填 domain code",
 "- RELREC 中, 拆分 FA 的数据集级关系可在 RDOMAIN 填 4 字符 dataset name (如 \"FACM\", ch04 §4.1.7 第 8 条); SUPP-- 中 RDOMAIN 仍填 2 字符 domain code (第 7 条)",
 "chapters/ch04:79-80 (§4.1.7 第 7、8 条)"),
("推断#145", "说过头", "- 研究层级的信息不放 SUPP--, 放 TS 等试验设计域",
 "- SUPP-- 的 USUBJID 为 Req, 所以没有不对应受试者的 \"数据集级\" SUPP-- 记录",
 "domains/SUPPQUAL/spec.md:31 USUBJID Core=Req"),
("推断#172", "说过头", "- 常用父域前缀 (如 \"AESOSP\"、\"AETRTEM\"), 但不能与该域的标准变量重名",
 "- 常用父域前缀 (如 \"AESOSP\"、\"AETRTEM\")", "chapters/ch08 §8.4.3 示例"),
("推断#177", "补出处", "- DV 发生在某次访视 → 在 DV 中填 VISITNUM / VISIT 等 timing 变量, 不用 RELREC (见 §4.1 避免 RELREC 的情况).",
 "- DV 发生在某次访视 → 在 DV 中加 VISITNUM / VISIT 等 timing 变量 (DV assumptions 第 3 条: timing 变量可加入 DV), 不用 RELREC (见 §4.1 避免 RELREC 的情况).",
 "domains/DV/assumptions.md:17 (#3)"),
("推断#179", "说过头", "- **PD (药效学) biomarker**: 按检测性质放到相应 Findings 域 (如 LB); FA (Findings About Events or Interventions) 只用于关于某个事件或干预的发现",
 "- **FA (Findings About Events or Interventions)**: 只用于关于某个事件或干预、且无法放进该事件或干预记录的发现 (FA §6.4.1), 不是 PD 结果的通用容器",
 "domains/FA/assumptions.md:7-9 §6.4.1"),
("r5判断项", "说过头", "(受试者实际经过的 arm, 换组/脱落后与 ARM 不一致)",
 "(受试者实际接受治疗对应的 arm; 换组时与 ARM 不一致, 分配后未治疗时为空)",
 "domains/DM/assumptions.md:22-23 (4.a.ii-iii)"),
("r5判断项", "说过头", "- (4) 忘记 SE 域专门记录实际经过 Element — SE 是换组/脱落等实际情况的权威源.",
 "- (4) 忘记 SE 域 — SE 按受试者实际经过的 Element 逐条记录 (One record per actual Element per subject).",
 "domains/SE/spec.md:3"),
("r5判断项", "说过头", "- ACTARM/ACTARMCD = **actual**. 中途换组/脱落反映在这里.",
 "- ACTARM/ACTARMCD = **actual**. 换组、分配后未治疗等实际情况反映在这里.",
 "domains/DM/assumptions.md:22-23"),
("r5推断", "说过头", "- (3) AGDOSU 空着: PET tracer 必填 mCi 或 MBq (不是 mg).",
 "- (3) AGDOSU 空着: AGDOSU 为 Perm, KB 不强制; 业务上有剂量就应给单位 (PET tracer 常用 mCi / MBq, 不是 mg).",
 "domains/AG/spec.md §AGDOSU Core=Perm"),
]

rows = []
for n, (ref, cat, old, new, src) in enumerate(E, 208):
    c = s.count(old)
    assert c == 1, f"#{n} ({ref}) 原文出现 {c} 次: {old[:60]!r}"
    line = s0[:s0.index(old)].count("\n") + 1  # 行号按本轮输入 (未改动前) 计
    s = s.replace(old, new)
    rows.append((n, ref, cat, line, old, new, src))
F.write_text(s)

def cell(x): return x.replace("|", "\\|").replace("\n", "<br>")
out = ["", "## 第七轮 (S10 收尾 2): 推断措辞改回 KB 口径", "",
       "行号为第六轮修订后 的行号. `复核#` 对应 `evidence/step_10_audit{,_r2,_r3,_r5}.md`.", "",
       "| # | 复核# | 类别 | 行 | 原文 | 新文 | KB 出处 |", "|---|---|---|---|---|---|---|"]
out += [f"| {n} | {r} | {c} | L{l} | {cell(o)} | {cell(w)} | {cell(k)} |" for n, r, c, l, o, w, k in rows]
LOG.write_text(LOG.read_text().rstrip("\n") + "\n" + "\n".join(out) + "\n")
print(f"applied {len(rows)} round-7 edits")

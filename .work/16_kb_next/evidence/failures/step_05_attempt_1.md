# step 05 attempt 1 — 旧基线对新知识库: RED

> 状态: 未通过 (2026-12-23); 协调方已裁定 C (撤回 O65), attempt 2 通过, 见文末

## 输入

- 快照提交 `e07d82b1` (`git stash create`, 不在任何分支上; KB 树 `3457926c8d3c2a455eff981d0098c57df1f53439`), 在沙箱里跑 `scripts/gates.sh <sandbox> old` 与 `chain`.
- 对照: 改动前的提交 `cd9b3bd0` 上同一套检查为绿 (`evidence/checkpoints/step_00_baseline.md`).

## 产物

- `fp_match`: 回退 **6**, 新命中 0, RED. `t3_recompute`: 3 节不同, 范围内残留 0 → 6, G-TB1 171/174 (应 174/174), G-TB2 154/174 (应 157/174), RED.
- 表格普查 4 组 (BPCPP / MB / EG / REL): 与旧基线相同, GREEN.
- 整链: 台账 md5 不变 (`eef9bb14…`), 标签变化 0; 但 `s0_classify` 退出码 1 (改前为 0), 报 `NEW` 6 条, 与上面是同样 6 条.

## 技术判定: 未通过 (PLAN 通过条件「fp 回退 0」)

6 条是同一个字面量 `relrec.xpt` (SDTMIG v3.4 §6.3.5.9.3 主节 / Example 1 / Example 4 的表名):
`ig34_p0275_a018`, `ig34_p0277_a022`, `ig34_p0278_a001`, `ig34_p0278_a032`, `ig34_p0278_a053`, `ig34_p0283_a011`.

原因: 台账把它们的目标文件记成 `domains/PP/examples.md`. 该文件里只有一处 `relrec.xpt`, 就在本批删掉的旧指针句里 (O65). 旧命中是指针句碰巧带了这个词, 不是表本身.

## 业务判定: 没有丢内容

- 这些表在 `domains/PC/examples.md`, `relrec.xpt` 共 14 处, 本批没有动; 新结果里 6 条的 `hit_any` 都是 PC/examples.md. PP 保留的那条指针仍指向 PC 的该节.
- 同一处有先例: T4 解冻的 A5-10 把 PP 的 RELREC 速查节换成交叉引用, 19 条原子按 R3 (原文在 PC/examples.md) 登记进 `s0_classify.py`. 这 6 条当时仍命中旧指针句, 所以没有登记.

## 试过的办法 (只在沙箱 gC, 未进仓库)

照先例把 6 条登记为 R3 后重跑整链: `s0` NEW 0 / BAD 0, `direct_hit` GREEN, 范围内残留 0, G-TB1 174/174, G-TB2 157/174.
代价: 台账 **5 条标签变化** (EQUIVALENT → EXACT, 上面除 `ig34_p0283_a011` 外的 5 条), 26 条有字段变化 (多数是登记清单行号后移), md5 变为 `3be4b398…`, 与 PLAN「台账标签变化 0」冲突, 引用台账 md5 与 EXACT / EQUIVALENT 计数的文档也要跟着改.

## 下一 attempt 的输入

协调方在三种办法里定一种: (A) 保留删除, 不动台账, 6 条作为已查明的例外记录, 再重建基线, 登记留到下次改台账; (B) 保留删除, 按先例登记, 接受 5 条标签变化; (C) 撤回 O65 的删除.

## 裁定与结果 (2026-12-23 补)

协调方裁定 **C** (bot 受托代裁, 不是主人): 撤回 O65, `PP/examples.md` 这一版不改; 两个通过条件不放宽. 理由: 那只是一句重复的指针, 内容没有错; 台账标签历来由主人单独定.

attempt 2 (快照 `2b5489bf`, KB 树 `7221eadb…`): 6 条都回到命中, 回退 0, `s0_classify` 退出码 0, 台账逐字节不变. 数字见 `evidence/checkpoints/step_05_gates.md`.

之后又改了 `ROUTING.md` / `INDEX.md` 共 4 行 (PLAN D9), 在最终内容上重跑全部闸, 结果相同, T0 基线按最终内容重建.

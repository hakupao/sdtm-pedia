# 下一版知识库的准备 — 汇报

> 状态: 本地完成 (2026-12-23), 已停下. 没有推送、合并、打标签、发版.
> 补记 (2026-12-23): 这是发版前的汇报, 正文不改. 随后主人同意发版, 标签 `kb-2026.12.23`; §1 说的检索影响已由 sdtm-rag 在本机预跑: CDISC 140 题两档逐题没有下降; 另一套题集有 1 题按预登记的字面标准未过, 查明是近似检索自身的波动 (旧知识库上同一题也掉过); 预跑没有发现需要退回 K-3 改法 2 的理由, 最终以它「KB 更新」时的正式检索闸为准; §6 第 5 项主人定为不重做. 见 `.work/meta/worklog/phase16_kb_next.md`.
> 分支 `hakupao/kb-next-version-prep`, 从 main `cd9b3bd0` 起 5 个提交; 头部提交号在 `worker_done` 消息里. 知识库树 `f3c6a8690c09942b176ebadcaa94de821d689f9d`.

## 1. 结论

这一版要收的内容已改完, 审查、抽检和全部通过条件都过了, 可以等主人定发版. 原定 4 处候选小改做了 3 处, O65 按裁定撤回. 有一项要到发版时才知道: 变量索引全量重新生成对问答站检索的影响还没有测.

## 2. 改了哪些知识库文件

`git diff --shortstat kb-2026.11.28 HEAD -- knowledge_base` → `6 files changed, 648 insertions(+), 648 deletions(-)`

| 文件 | 行数 | 影响问答站的哪里 |
|---|--:|---|
| `ROUTING.md` | 11 | **系统提示词** (整份放进去) |
| `INDEX.md` | 2 | **系统提示词** (整份放进去) |
| `VARIABLE_INDEX.md` | 630 | 检索: 63 个域表块的正文和向量都会变 |
| `domains/CE/examples.md` | 2 | 检索 |
| `domains/MK/examples.md` | 2 | 检索 |
| `model/06_relationship_datasets.md` | 1 | 检索 |

- 变量索引的 630 行: 日期 1; RFSTDTC / RFENDTC 的 Type 由 DateTime 变 Char 2; 受控术语列 627 (其中 `—` 变 `*` 107). 文件与生成器输出逐字节相同.
- MK `:52`、`:57`: `76-95%` → `76–95%` (PDF p293 / p294).
- CE `:7` → `**CRF**` (p151); `:70` → `**Bone Fracture Assessment**` (p153).
- model 06 `:190`: `AP Related Subjects` → `Associated Persons Relationships` (同文件 §6.6 标题).

笔误登记表 274 → 276 行: 新增 `KB16 SUPPQUAL N-1` (K-1) 和 `KB16 CP N-1` (O71 ①), 都是照录; `B-MK T-1` 随 en dash 同步. K-1 合乎登记表的用法, 表里已有同类先例 (`T4R2 RELSPEC N-1`).

## 3. 指针

最终内容上共核 687 条 (`ROUTING.md` 145, `INDEX.md` 542), 指错 0. 改前按同一脚本是 689 条, 指错 16 条, 落在下面 13 行里.

| 行 | 原来 → 现在 | 依据 |
|---|---|---|
| ROUTING 49 | 「§三 找到 CT Code 对应的 terminology 文件」→「§三 找到引用该码的变量 → 该域 spec.md 末尾 Cross References → Controlled Terminology 有 terminology 链接」 | 索引 §三 没有文件路径. 147 个码都核过, 新路线全部走得通 |
| ROUTING 54 | 同上, 末尾是「→ 读取」 | 同上 |
| ROUTING 56 | 例子 BDI-II → BPI | 问卷目录里没有 BDI-II 的码表; BPI 在 `questionnaires_part4.md:5` |
| ROUTING 60 | 去掉「, extensible 含义」 | 所指的 ch04 §4.3 和 ch10 附录 C 都没讲 |
| ROUTING 61 | §4.2 → §4.3 | ch04 §4.3 才是 Coding and Controlled Terminology |
| ROUTING 76 | §4.1 加「、EPOCH」 | EPOCH 的规则在 §4.1.3.1 |
| ROUTING 77 | §4.2 去掉「编码」, 加「--OBJ、--CAT、result qualifiers」 | §4.2.6、§4.2.7 |
| ROUTING 78 | 「观察类特定假设 (…)」→「编码与受控术语假设 (编码)」 | ch04 §4.3 的标题 |
| ROUTING 79 | §4.4 去掉 EPOCH | 移到第 76 行 |
| ROUTING 112 | §8.5 → §8.8 | RELSPEC 在 §8.8 |
| ROUTING 116 | §8.6 → §8.7 | RELSUB 在 §8.7 |
| INDEX 167 | `other_part*` 的域清单去掉 PE、SR | SR 的码表在 `findings_about.md`; PE 没有专属码表 |
| INDEX 178 | 问卷例子去掉 BDI-II | 同第 56 行 |

## 4. 核验

| 项 | 结果 |
|---|---|
| 规则 A 抽检 | N = 40 (种子 20261223), 逐格对 `spec.md`, **0 错**; 当时 `ROUTING.md` 的 9 行全量核, 0 错; 后改的 4 行也全量核, 0 错. 判定人 `verifier` |
| 审查 | `code-reviewer`, 自己看 PDF 页. 首轮 CONDITIONAL (本批改动 0 错, 但发现原有的错误说法), 改 4 行后增量 **PASS** |
| 旧基线比新知识库 | 回退 0, 不同的节 0, 四组表格普查相同 |
| 覆盖台账 | 逐字节不变 (md5 `eef9bb14e5afab7e68a231ddd18cfa1c`), 标签变化 0 |
| T0 变异基线重建 | 13 个变异全部施加, `ALL MATCH`; 提交后在新沙箱里复跑一遍, 日志逐字节相同 |
| `check_links.py` | live docs 42, 与基线相同 |
| 网站 (没改 `web/`) | 65 条测试通过, 构建成功 (49 页) |

不是全绿的旧检查, 都不是内容问题:

- **反向溯源**改前 0 行、改后 14 行「PDF 里找不到」. 14 行都在知识库自写的导航文件里 (ROUTING 11、INDEX 2、变量索引日期 1), PDF 里本来就没有.
- `verify_p0p1p2.py`、`typo_assert --plan`、`ct_assert`: 改前就失败, 改后输出相同.
- `verify_v8_full.py`: 显示通过, 实际检查了 0 条, 不当证据.

## 5. 与任务描述不同的地方

1. **O65 撤回** (协调方裁定 C): 删掉那句重复指针会让 6 条原子回退. `PP/examples.md` 与 `cd9b3bd0` 逐字节相同.
2. **`INDEX.md` 也改了 2 行, 两处例子和一处主题词的文字有增减** (协调方裁定). 我的脚本第一版没查「那里有某样东西」这类说法, 是审查方发现的; 脚本已补上.
3. **CE `:70` 用表单标题, 没有写成 `**CRF**`**: p153 上没有 CRF 标签, 换掉会丢 PDF 的字.
4. 最后 4 行和 O65 的撤回由主控直接改, 没有再派 writer. BPI 这个替换词是审查方先提的, 所以另请抽检方也核了这 4 行.
5. MANIFEST 除了两处过期说法, 还有第三处 (「v1.5 现行」), 一并改了.
6. 「重跑索引生成器并比对」写进了 MANIFEST 的 Chain D, `HANDOFF.md` 有指向.
7. 分支开工时叫 `hakupao/finback`, 被 Orca 自动改了名.

## 6. 发版前还要做什么 (按顺序, 都要主人定)

1. 定版本日期; 改 `README.md` / `README_CN.md` 的知识库徽章和「当前 kb-…」.
2. 合并到 main 并推送 (现在可以快进).
3. 打知识库标签, 建 GitHub Release.
4. sdtm-rag 做「KB 更新」: 换到新标签, 建候选库, 跑检索闸. 若因变量索引的变化退步, 退回 K-3 改法 2 (只改 Type 两格, 受控术语列归一), 那样要再出一版.
5. 定 `releases/` 的平台包要不要重生 (v1.6 四包里仍是旧索引).

发版前如果再动知识库任何一行, T0 基线要重建, 因为它绑定现在的知识库树和台账.

## 7. 只登记、没有改的

全部在 `NEXT_CANDIDATES.md` (14 条内容项、293 与 296、工具问题). 值得先看的两条:

- **问 BDI-II 时仍可能被带偏**: 问卷目录里有同缩写的 BDI (呼吸困难指数). 说错的例子这一版已去掉, 但知识库里没有 BDI-II 的条目码表, 按缩写搜仍可能找错.
- **293 与 296**: README 的算法 (293 个内容文件 + 3 个索引) 是对的. 只有 `INDEX.md:4` 算漏了 `domains/DI/assumptions.md`、`ROUTING.md`、`VARIABLE_INDEX.md`. 写着 293 的公开位置已列在该文件里.

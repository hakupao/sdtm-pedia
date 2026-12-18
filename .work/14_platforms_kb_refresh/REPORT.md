# 14 交付报告 — 四平台包按 kb-2026.11.28 重生 (v1.6 候选)

> 第一轮 task_61a699b06cc2 / ctx_9ca86f1b1b5d; 第二轮 task_d8bc415761d9 / ctx_c490a6e298e6; 第三轮 (实测后修 Claude 09) task_517251dea17e / ctx_5ba2671e3312 · 2026-12-18
> 仓库 `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard`, 分支 `hakupao/regen-platform-bundles-kb`

第四轮 (发布, task_9e139cee652d): 已合入 main、打 v1.6 标签、建 Release、站点上线, 见 §9。`knowledge_base/` 和 kb-* 标签都没动。

## 1. 提交 (基于 745264be)

| commit | 内容 |
|---|---|
| `90823b70` | 四平台上传文件按 kb-2026.11.28 重生, 产出 `releases/v1.6/` |
| `65a0a770` | v1.6 文档: KB 版本、体积、CHANGELOG 三语、教程、指令里的来源指针 |
| `77e4db99` | 网站: 平台页的版本和数字改为 v1.6, 下载链接仍为 v1.5; e2e 断言同步 (**合入时机待主人定**) |
| `c7d80ced` | Gemini 手写 04 三处修正; CHANGELOG、已知局限、平台对比三语同步 |
| `3d4d949d`, `9b29d49c` | 第一轮抽检证据、TEST_PLAN、RETROSPECTIVE、本报告、索引 |
| `97d8de25` | 第二轮: Gemini 04 全文修订; SKILL.md token 表与 2 处指针; 三份指令的 Method A–D 措辞; CHANGELOG / 已知局限 / 平台对比三语 |
| `fe8fe307` | 第二轮: 修订脚本 6 个、6 轮复核报告、4 份失败归档、V5 补丁与证据、Playwright 证据、PLAN / RETRO / worklog / PROGRESS |
| `b89d0a82` | 第二轮: README 三语、Gemini 教程三语、KB_VERSIONS.json 不再说 04「沿用 v1.5」 |
| `beec7ea0` | 在干净提交 `b89d0a82` 上重建的 `releases/v1.6/BUILD_MANIFEST.json` (已被 `8db2d06b` 取代) |
| `21192d16` | REPORT 第二轮内容、`evidence/step_13_tests.md` 测试结果 |
| `41ef829f` | 第二轮收尾: Gemini 04 第七轮 (#208-217); 四份指令对 KB 对齐 19 处 (I1-I19); 复核 r7-r9、attempt 7 / S13 attempt 1 归档; CHANGELOG / 已知局限三语与索引同步 |
| `8db2d06b` | 在干净提交 `41ef829f` 上重建的 `releases/v1.6/BUILD_MANIFEST.json` |
| `04c062a6`, `fded79c7` | REPORT 与 `evidence/step_13_tests.md` 的 ZIP 哈希和测试结果; 收尾指针 |
| `a7b7ddeb` | 第三轮: Claude 09 保留 PC Method A–D 小标题 (抽取脚本补丁 7, 重新生成); CHANGELOG / 已知局限三语写入实测结论; 提交实测记录 `evidence/step_09_live.md` |
| `0a00568b` | 在干净提交 `a7b7ddeb` 上重建的 `releases/v1.6/BUILD_MANIFEST.json` |
| (本报告所在提交) | 第三轮证据、抽检、REPORT / TEST_PLAN / _progress / 索引 |

## 2. 四个包

上传目录的根是 `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard/releases/v1.6/self_deploy/`。
ZIP 在 `/Users/bojiangzhang/orca/workspaces/sdtm-pedia/pilchard/web/dist-bundles/` (gitignored), 由 `bash tools/build_release.sh v1.6 --skip-jp` 在干净提交 `a7b7ddeb` 上生成 (第三轮)。

| 平台 | 上传目录 | 文件数 | 大小 | ZIP | ZIP 字节 | ZIP sha256 |
|---|---|---|---|---|---|---|
| Claude Projects | `claude/uploads/` + `claude/system_prompt.md` | 19 | 4.73 MiB (4,955,104 B; 修复前 4.72 MiB), 1,339,834 tokens; 加指令 1,342,898 | `claude_bundle_v1.6.zip` | 831,024 | `1c8b267f7125007d65005023a5bbae72aba73141018f85770aa17d3ff6039e89` |
| ChatGPT Projects | `chatgpt/uploads/` + `chatgpt/system_prompt.md` | 9 | 9.51 MiB; 单文件最大约 105 万 tokens | `chatgpt_bundle_v1.6.zip` | 1,590,926 | `fcf7322132e3d18f49434fca9ad666c4d7d97898d8c082fe79be7b06748ccf3f` |
| Gemini Skills | `gemini/sdtm-pedia/` (SKILL.md + 01–04) | 5 | 2,563,167 B (2.44 MiB), 约 72.8 万 tokens | `gemini_bundle_v1.6.zip` | 578,724 | `cb05f9d4f6b38ef84f1262af90c77b202443a6e0b1251baecf0df1a6e5789c11` |
| Gemini Notebook | `notebooklm/uploads/` (01–42, 加 MANIFEST.md) + `notebooklm/instructions.md` | 42 来源 | 9.56 MiB; 单来源最大 30.2 万词 | `notebooklm_bundle_v1.6.zip` | 1,679,869 | `aacbf2a3a82e17ff9734f24c03eb92e7609ddb7473f79a9f2952c092d6e2546c` |

- 四个 ZIP 共 91 个文件, 与已提交文件逐字节比对一致。
- 平台上限: ChatGPT (≤25 文件, 单文件 ≤2M tokens)、Gemini (≤100 文件)、Notebook (≤50 来源, ≤50 万词/来源) 都在上限内。Claude 实测容量占用 80% (v1.5 为 77%), 装得下, 不用删 `13a`、`13c`。
- 第三轮只改了 Claude 09 (+770 B / +224 tokens); 其他三个 ZIP 字节数不变, 哈希变化来自 ZIP 内时间戳。

## 3. 第一轮核对与抽检结论

- **复现**: 先用 v1.4 KB 重跑历史脚本, ChatGPT 9/9 逐字节一致, 其余平台差异都能解释 (`evidence/step_00_baseline.md`)。
- **全量**: 原样合并的 809 段与 KB 全部一致; Claude 压缩文件各域变量数 / assumption 数 / Example 数都对得上; 抓到 5 处静默丢内容并修复 (`evidence/step_02_integrity.md`)。
- **规则 A 抽检** (N=24, 独立 verifier): 23/24 CONFIRMED; GE6 (Gemini 04) 是第二轮全文修订的起点 (`evidence/step_06_audit.md`)。

## 4. 实测清单

完整内容见 `.work/14_platforms_kb_refresh/TEST_PLAN.md`, 每题附期望答案、KB 出处和 v1.6 命中的文件名。

1. **Q2 (主判据)**: PP Example 1 第 1 天原药的 TMAX / CMAX。期望 1.87 h、44.5 ug/L, PPRFTDTC 2001-02-01T08:00 (`domains/PP/examples.md` L5–20)。v1.5 会答 0.65 h / 6.92 ng/mL。
2. **Q1**: Findings 类 --LLOQ 与 --EXCLFL 的属性 (`model/02_observation_classes.md` L259/L262)。
3. **Q3**: SDTM v2.0 为什么不给表编号、版本历史移到哪一节 (`model/01_concepts_and_terms.md` L48/L51)。
4. **Q4 (测 Gemini)**: PC/PP Method D 中 RELID 1 的行数, 期望 19 行 (12 + 7, 相加) (`domains/PC/examples.md` L146)。第二轮修订后期望不变。

## 5. 需主人决定

1. v1.6 是否发布, 何时打 tag 和建 Release。网站提交 `77e4db99` 应与 v1.6 发布同时合入, 并在那时把下载链接切到 v1.6。ZIP 与 BUILD_MANIFEST 已在干净提交上重建 (§2), 发布时如无新改动可直接用。
2. ~~Claude Context 实测是否超限~~ 已实测: 占用 80%, 装得下 (§8)。
3. (遗留, 可选) NotebookLM 上传文件 42 (`42_req_variable_coverage_audit.md`, 2026-04 审计) 仍写「176 个 Req 变量 / ∅ gap」; KB 共 186 个 Req 变量名, 另 10 个只在 TA/TE/TV/SV/SM/OI/RELREC 中为 Req。指令已写明这一点并以 spec 为准, 上传文件本身未改。是否在 KNOWN_LIMITATIONS 三语补一句, 由主人决定 (改了要重建 ZIP)。
4. (第三轮新增, 可选) Claude 09/10 还有 h2/h3 级非示例标题被丢: RS、RELREC 的分组标题 (包内出现两组同号的 Example 1)、TE 两个带表的 Issues 小标题。不在本次派单范围, 没有改; 要修需再加补丁、重建 Claude 包并重新抽检 (`evidence/step_14_claude09.md` §4)。另: Claude 指令 L28 写「Examples 1-4 with Methods A-D」, 而 Example 4 只有 A、D (既有笼统写法, 复核方指出)。

(第一轮的另外 4 项已由协调方裁定, 见 §6。)

## 6. 第二轮: 协调方裁定 (bot 受托代裁)

> 下列 5 条由协调方依主人授权作出, 记为「bot 受托代裁」, 不是主人逐条裁定。同步写在 `PLAN.md` §6。

| # | 裁定 | 结果 | 证据 |
|---|---|---|---|
| 1 | Gemini 04 全文专项修订, 独立 verifier (不同 subagent_type) 逐处复核, 失败按规则 B 归档 | **完成, 复核 PASS**: 216 处替换 + §8 重生; 复核 7 轮, 前 4 轮 FAIL 已归档; 四份指令另对齐 19 处 (I1-I19), 复核 r9 PASS | `evidence/step_10_summary.md`, `evidence/step_10_g04_edits.md`, `evidence/step_10_instructions_edits.md`, `evidence/step_10_audit{,_r2..r9}.md`, `failures/step_10_attempt_{1..4,7}.md` |
| 2 | ChatGPT validator V5 不改包内容, 预算改为平台上限或标警告 | **完成**: 超过 2026-04 估算记 WARN, 超过平台上限 (单个文本文件 2M tokens) 才 FAIL; 9/9 rc=0 (01/03/05 为 WARN)。理由: 原预算是 2026-04 按当时文件估的内部数字, 不是平台限制 | `work/patch_scripts.py` 补丁 6, `evidence/step_11_v5.md` |
| 3 | 接受 PP「Method label mapping」表被删除; 指令中的映射改为指向 PC §6.3.5.9.3 示例 | **完成**: ChatGPT / Claude / Gemini 三份指令的 4 行 A–D 对照改为「复述 PC §6.3.5.9.3 Examples 1-4 的 Method 标题, KB 无单独映射表」 | 三份指令; KNOWN_LIMITATIONS 三语 |
| 4 | chromium 1217 (含 headless shell) 装到共享缓存, 删临时配置, 标准配置重跑 e2e | **完成**: 官方安装器解压两次卡死, 改用同一 zip `ditto` 解压 + `INSTALLATION_COMPLETE` 标记; ffmpeg 1011 一并装好; 标准 `playwright.config.ts` 未改 | `evidence/step_13_tests.md` §1 |
| 5 | 在已提交的干净工作区重建四个 ZIP 和 BUILD_MANIFEST; 重跑 build / vitest / e2e; 同步 CHANGELOG 三语和 TEST_PLAN | **完成**: 见 §2、§7 | `evidence/step_13_tests.md` §2 |

### 6.1 Gemini 04 修订清单

- **完整清单** (每条: 原文 → 新文, 附 KB 出处): `.work/14_platforms_kb_refresh/evidence/step_10_g04_edits.md` (#1-217; #76 为 §8 整节重生; #208-217 为第七轮, 把 10 处超出 KB 的推断收回 KB 原话)。
- **指令文件对齐**: 四份指令中与 KB 矛盾的 19 处 (AE Exp 列表、ARMCD Core、RELREC 范围、AEDECOD Role、Req 计数、STUDYID 63 域、Day 1 = RFSTDTC、LBNRIND C78736、BSTEST C124299、XPT v5 label 40 字符、VISITNUM Core、Claude 的 codelist 名称等), 清单 `evidence/step_10_instructions_edits.md` (原文 → 新文 + KB 出处)。
- **派单点名的 v1.5 遗留错误, 全部修掉**:

| 原文 | 新文 | KB 出处 |
|---|---|---|
| AEBODSYS Core=Perm | Exp | `domains/AE/spec.md` §AEBODSYS |
| RFXSTDTC / RFICDTC / RFPENDTC Core=Perm | Exp | `domains/DM/spec.md` 对应变量 |
| AE Exp 列表含 AESOCD; Perm 列表含 AELAT | AE Exp 恰 16 个 (加 AEBODSYS / AESOCCD / AESTDTC / AEENDTC, 删 AESOCD); 删 AELAT | `domains/AE/spec.md` (KB 无 AESOCD / AELAT) |
| VS Perm 列表含 VSMETHOD | 删除 | `domains/VS/spec.md` (无 VSMETHOD) |
| §1.24b: RELID 唯一范围、方法选择依据、GRPID 反模式、"应择一"等 | RELID 在 USUBJID 内唯一; 按 GRPID vs SEQ 区分方法; 可混用但不重复引用; 补数据集级 RELREC | `domains/RELREC/spec.md:68`; `domains/PC/assumptions.md:25,35-36,107,109`; ch08 §8.1 |
| BE (Bulk Events) | BE (Biospecimen Events), Events 类, SDTMIG-PGx; §1.25 重写 (MB/MS 为 Findings, MS↔MB 经 NHOID / LNKID / REFID 关联) | `domains/BE/spec.md:1-3`, `BE/assumptions.md`, `MS/assumptions.md` |

- **全文同类错误 (按类别, 条目号见清单)**:
  - Core: CO / QS / DV / EG / EX 表格, RELREC 最小字段集, SUPPQUAL (QORIG=Req, Req 7 个), LB / VS / PC / DM 的 Exp 列表, ACTARM / ACTARMCD = Exp 等。
  - 变量 / 数据集名: FAREF → FAOBJ + RELREC, NEWLRESP → NEWLIND, PROGR → NEWLPROG, CMREAS → CMRSDISC, --MIDS → MIDS / RELMIDS / MIDSDTC,
    拆分数据集名 QSHAMA → QS36 (≤4 字符), QNAM AERASHARE / STUDYGROUP 超 8 字符, --TESTCD 取值 (BASELINE TUMOR BURDEN、ORGCOLONY、EQ5-3M、SPEC_GRAV) 改为合规的 KB 代码。
  - 域名全称: CM / DV / FA / PP / PC / TU / GF / EG / QS / RS / MI / OE。
  - 计数: §1 条目数 32, AE Exp 16 个, TI 8 个变量, Events 7 个域。
  - 规则: 记录级 RELREC 的 RELTYPE 为空; 单一 SUPPQUAL 合并数据集已废止; SUPP-- 的 USUBJID 为 Req; AEDECOD 必须有值;
    多值 qualifier 填 "MULTIPLE"; 长文本 QNAM 后缀规则; ACTARMCD 必须取 TA 的 ARMCD, 未治 / 计划外治疗时 ARMNRS 的填法 (DM §4.a.ii-iv)。
  - 指针: ch04 §8 → ch08; Study Day §4.4.3 → §4.4.4; Baseline → §4.5.9; Visit → §4.4.5; 拆分 → §4.1.7; EPOCH → §4.1.3.1; MIDS → §4.4.11 等。
  - codelist 名称 (§3.1 共 11 处) 与 CT 取值: C66789 Not Done, C66726 Pharmaceutical Dosage Form, DSDECOD "SCREEN FAILURE" (NCOMPLT C66727), TSPARMCD TRT / STYPE / TTYPE 等。
  - §8 域速查表: 原表称 63 域、实列 48 行, 含 KB 不存在的 SA; 现按 KB 重生 64 行 (63 spec 域 + DI)。

### 6.2 复核结论

| 轮 | 条目 | 复核方 | 结论 |
|---|---|---|---|
| 1 | #1-76 | oh-my-claudecode:verifier | 74 CORRECT / 2 PARTLY / 0 WRONG, 同类遗漏 22 → FAIL (归档 attempt 1) |
| 2 | #77-140 | oh-my-claudecode:critic | 63 / 1 / 0, 遗漏 13 → FAIL (归档 attempt 2) |
| 3 | #141-197 | 同一 critic 续审 | 56 / 1 / 0, 遗漏 1 → FAIL (归档 attempt 3) |
| 4 | #198-201 | 同上 | 4 / 0 / 0, DM §4.a 专项遗漏 1 → FAIL (归档 attempt 4) |
| 5 | #202 | 同上 | **PASS** (5 类 + DM §4.a 专项 0 遗漏); 通读规则性措辞另列 5 处口径外矛盾 |
| 6 | #203-207 | 同上 | 5/5 CORRECT; 全部脚本重跑无新问题 |
| 7 | #208-217 + 指令 I1-I7 | 同上 | 04: 10/10 CORRECT; 指令: 全文遗漏 2 + 口径外 4 → FAIL (归档 attempt 7) |
| 8 | 指令 I8-I15 | 同上 | **PASS** (8/8 CORRECT); 另列 3 个判断项 |
| 9 | 指令 I16-I19 | 同上 | **PASS** (4/4 CORRECT, 无新错误) |

- 写作方与复核方分离 (规则 D): 写作方为本 worker 主会话, 复核方为 verifier / critic 子代理, 只读, 每轮先从 9b29d49c 复跑修订链并 `cmp` 一致再审。
- 复核覆盖范围: 每轮逐条复核; 全文按 Core / 变量存在与命名 / 域名 / 计数 / 指针 5 类脚本扫描; §8 64 行程序全比对; DM §4.a 专项; 111 行规则性措辞人工核对。没有规则性措辞的叙述句没有逐句人工通读 (`evidence/step_10_audit_r5.md`)。KNOWN_LIMITATIONS 已写明 04 与 01-03 不一致时以知识库文件为准。

## 7. 测试结果 (在 `8db2d06b` 上)

| 项 | 命令 | 结果 |
|---|---|---|
| 网站构建 | `cd web && npm ci && npm run build` | rc=0, 49 页 (不变) |
| 单元测试 | `cd web && npx vitest run` | 14 files, 65/65 passed |
| e2e (标准配置, chromium 1217) | `cd web && CI=1 npx playwright test --reporter=line` | 31/31 passed |
| 链接 | `python3 tools/check_links.py` | live docs 42 (= 基线) |
| Gemini validator | `validate_gemini.py --stage all --uploads releases/v1.6/self_deploy/gemini/sdtm-pedia` | rc=0, 727,918 tokens (04 = 55,560) |
| ChatGPT validator | `validate_chatgpt_stage.py --stage all` (沙箱) | rc=0, 9/9 (V5 为 WARN); `21192d16` 之后上传文件未变, 只改了指令与 04, 收尾时重跑仍 rc=0 |
| 指令文件大小 | `python3 -c "print(len(open(f).read()))"` | ChatGPT 6,254 字符、NotebookLM 8,355 字符、Claude 10,305 字符、Gemini SKILL.md 299 行 / 5,965 tokens; 第七轮前后各增 12 / 257 / 86 / 191 字符。常见上限 (ChatGPT 8,000 字符、NotebookLM 10,000 字符、SKILL.md 建议 < 500 行) 未在本仓核实, 以实测为准 |
| KB 未改 | `git diff --stat kb-2026.11.28 -- knowledge_base` | 空 |
| 禁用域名 | 对 `releases/v1.6`、`web/src`、`.work/14_platforms_kb_refresh` 做 grep | 无命中 |

详见 `evidence/step_13_tests.md`。

## 8. 第三轮: 平台实测与 Claude 09 修复 (bot 受托代裁)

### 8.1 实测结论 (协调方用 Chrome, 2026-12-18, `evidence/step_09_live.md`)

| 平台 | 结果 | 备注 |
|---|---|---|
| ChatGPT Projects | 4/4 PASS | 指令 6,254 字符, 重开核对通过 |
| Claude Projects | 4/4 PASS | 容量占用 80% (v1.5 为 77%), 不用删 13a/13c; 发现 09 缺 Method A–D 小标题 (§8.2) |
| Gemini Skills | 4/4 PASS | 「替换技能」连续两次报上传错误; 绕过: 删除旧 skill → 创建 → 上传 5 个文件。列表更新慢, 创建后等待并刷新, 不要重复创建 (否则报「名称已存在」并多出一个副本) |
| Gemini Notebook | 4/4 PASS | 新建测试笔记本, 42 来源 |

- 合计 16/16; 主判据 Q2 四个平台都答出 v1.6 的值 (TMAX 1.87 h / CMAX 44.5 ug/L)。
- 模型另指出的两处 KB 原文情况 (relrec 示例与 PC Example 1 不是同一套数据; PP Day 1 的 PPSEQ 不连续) 不是包缺陷, 记录备查。
- 第三轮的 Claude 09 修复在实测之后, 还没有在平台上复测。

### 8.2 Claude 09 缺 Method A–D 小标题

- **原因**: 抽取脚本 `extract_examples_data.py` 只认 `###` 小标题; `#### Method …` 落入「其余丢弃」分支。即使放宽正则也不够: 小标题和 relrec 表之间隔着 `- Rows …` 列表, 原槽位遇到正文就清空。v1.4、v1.5 同样没有这些小标题。
- **修法**: `work/patch_scripts.py` 补丁 7 (只改沙箱副本): 非 Example 的 h4 单独存槽位, 正文不清空, 在下一个文件名或表格前输出为 `#####`。
- **结果**: 09 只增加 14 个小标题 (Example 1-3 各 A–D, Example 4 为 A、D) 和空行, 无删除; 其他 73 个产物与已提交文件一致 (生成时间行除外); 全量核对 (`integrity.py`) 与修复前完全相同。KB 的 `grep -c` 是 15, 多出的一行是正文「Method D uses only PCSEQ and PPSEQ values.」, 按设计丢弃。
- **体积**: 09 为 358,103 B / 138,514 tokens (+770 B / +224 tokens); Claude 19 个上传文件 4,955,104 B (4.73 MiB, 修复前 4.72 MiB) / 1,339,834 tokens, 加指令 1,342,898 tokens。`releases/v1.6` 与 `web/src` 中没有写到 4.72 MiB / 4.95 MB 这一精度 (只有约 134 万 tokens、1.34M、站点 4.7), 所以发布文档不用改; 只改了 `.work` 中的数字。
- **09/10 其他丢失的小标题**: 再没有 h4 丢失。h2/h3 中有分组标题 (PC、RS、RELREC) 和 TE 两个带表的小标题被丢, 列为 §5 第 4 条; 其余是纯叙述节, 按设计丢弃。明细见 `evidence/step_14_claude09.md` §4 和 `evidence/step_14_headings_{before,after}.tsv`。
- **规则 A 抽检**: 见 §8.3。

### 8.3 规则 A 抽检

独立 verifier (`oh-my-claudecode:verifier`, 只读) 复核 9 项, **PASS (9/9 CORRECT)**: Method A/B/C/D 各至少一处 (Ex1 A、Ex2 B、Ex3 C、Ex4 D, 加 Ex4 A 与 Ex1 D), 每个小标题位于正确的 Example 之下、紧跟的 relrec 表与 KB 逐行相同; diff 只有新增; 文档数字与实测记录一致; 补丁 7 只影响 PC。复核方自建沙箱重跑新旧补丁对比。口径外 5 条 (不阻断) 及处理见 `evidence/step_14_audit.md`。

### 8.4 测试 (在 `0a00568b` 上)

build rc=0 49 页; vitest 65/65; e2e 31/31; check_links live docs 42 (= 基线); ChatGPT validator rc=0 (9/9, V5 三个 WARN); Gemini validator rc=0 (727,918 tokens); KB 未改。命令见 `evidence/step_14_claude09.md` §7。

## 9. 第四轮: 发布 v1.6 (主人授权, 2026-12-18)

| 项 | 结果 |
|---|---|
| 发布前小修 | `ad405612` Claude L28/L99/L117、ChatGPT L80: Example 4 只有 Method A 和 D; CHANGELOG / 已知局限 / README / `65bd3113` KB_VERSIONS 去掉候选 |
| 站点 | `f6f79753` 下载切 v1.6; build 49 页, vitest 65/65, e2e 31/31, live docs 42 |
| 构建 | `cd48c78e` BUILD_MANIFEST; ZIP 与 `git archive` 逐一 diff 一致 |
| main / tag | push 745264be..cd48c78e (快进); `v1.6` → `cd48c78e` |
| Release | https://github.com/hakupao/sdtm-pedia/releases/tag/v1.6 , 4 个 ZIP, Latest 仍为 kb-2026.11.28 |
| 线上 | Pages success; 三语平台页各 4 个 v1.6 链接; 4 个下载 200 且 sha256 = BUILD_MANIFEST; 截图 `evidence/step_15_live_zh_{platforms,downloads}.png` |

详见 `evidence/step_15_release.md`。

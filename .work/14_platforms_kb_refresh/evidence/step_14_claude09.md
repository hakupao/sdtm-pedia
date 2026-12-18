# S14 Claude 09 保留 PC Method A–D 小标题 (第三轮, 2026-12-18)

> 起因: 协调方平台实测 (`evidence/step_09_live.md`) 发现 Claude 包 `09_examples_data_high.md` 里 PC §6.3.5.9.3 没有 Method A–D 小标题,
> 而 v1.6 Claude 指令要求「restate the Method A–D headings of the PC worked examples」。bot 受托代裁, 只做本地提交。

## 1. 原因

- 抽取脚本 `archive/ai_platforms/claude_projects/dev/scripts/extract_examples_data.py` 只认 `## Example`、`## §N.N` 和 `^###\s+` 小标题。
  `#### Method A …` 的第四个 `#` 不是空白, 不匹配 `SUB_HDR_RE`, 落入「其余丢弃」分支。
- 即使把正则放宽到 `####`, 也不够: KB 中每个 Method 小标题和它的 `**relrec.xpt**` 表之间隔着 `- Rows 1-2: …` 列表,
  而 `###` 的待输出槽位遇到任何非空正文行就清空, 小标题仍会丢。
- 补丁 4 (H3 Example 回退) 只把 `###/#### Example N` 升级为示例标题, 不涉及 Method 小标题。
- 这不是 v1.6 新引入的问题: v1.4、v1.5 的 Claude 09 也没有 Method 小标题 (`grep -c 'Method [ABCD]'` 均为 1, 是 PP 段中 KB 当时自加的说明句
  「…for all 4 Methods (A/B/C/D) appear in `PC/examples.md`」, 该句随 KB 补修删除, 所以修复前的 v1.6 为 0)。

## 2. 修法 (补丁 7, 只打在沙箱副本上, `archive/` 原件不动)

`work/patch_scripts.py` 补丁 7: 新增 `H4_HDR_RE = ^####\s+(?!Example\b)` 和单独的待输出槽位 `pending_h4`:
- 遇到非 Example 的 h4: 存入槽位 (清掉 `###` 槽位), 不输出。
- 正文、列表行不清空该槽位; 遇到 `###`、Example、§ 小节标题时清空。
- 下一个文件名标记或表格前输出为 `#####` (嵌在 `#### Example N (§6.3.5.9.3 …)` 之下), 然后清空。

## 3. 重新生成与核对 (命令在仓库根运行)

```bash
export PY=$TMPDIR/sdtm14venv/bin/python W=.work/14_platforms_kb_refresh/work
bash $W/sandbox.sh kb-2026.11.28 $TMPDIR/sdtm14/new3 && bash $W/regen.sh $TMPDIR/sdtm14/new3 && bash $W/assemble_v16.sh $TMPDIR/sdtm14/new3
git checkout -- releases/v1.6/self_deploy/claude/uploads/02_chapters.md releases/v1.6/self_deploy/gemini/sdtm-pedia/   # 只有生成时间行不同
python3 $W/integrity.py $TMPDIR/sdtm14/old $TMPDIR/sdtm14/new3 .
python3 $W/scan_claude_headings.py releases/v1.6/self_deploy/claude/uploads
```

- 四平台全部 74 个产物与 `releases/v1.6` 逐文件比对 (忽略生成时间行): 只有 Claude 09 不同。
  02_chapters 与 Gemini 01-03 只有生成时间行不同, 已恢复原件。
- 09 diff: 只有新增行 (14 个 `##### Method …` + 14 个空行), 无删除、无改动。10 号文件不变 (去首行后相同)。
- 注意: 带补丁 7 后, 用 v1.4 KB 重跑的 Claude 09 不再「只有首行不同」(PLAN §1 / `step_00_baseline.md` 的基线说法), 还会多出这 14 个小标题。基线复现结论只对补丁 7 之前的脚本成立。
- `grep -c 'Method [ABCD]' 09` = 14 = KB 中 `#### Method` 小标题数 (Example 1-3 各 A–D, Example 4 只有 A、D)。
  KB 的 `grep -c` 是 15, 多出的一行是 L434 正文「Method D uses only PCSEQ and PPSEQ values.」, 属按设计丢弃的叙述。
  ChatGPT 06、Gemini 03 是原样合并, 所以也是 15。
- `integrity.py` 输出与修复前 (`$TMPDIR/sdtm14/new`) 完全相同:
  原样合并段 chatgpt 296/296、gemini 205/205、notebooklm 296/296、claude 12/12 EXACT; 来源集合一致;
  Claude 逐域计数 05_vars 1917/1917、06_top 423/423、07_ex 192/189、09/10_ex 189/189 (PP 4/3→3/3 为第一轮已解释的 KB 去重)、04_vars 1499/1917, 与第一轮相同。

## 4. 09/10 其他被丢的小标题 (`step_14_headings_{before,after}.tsv`)

235 个 KB 小标题 (## 及以下)。修复后 h4 已无丢失 (修复前 14 个 DROPPED_TABLE → 修复后 KEPT)。其余未保留的:

| 类别 | 条目 | 影响 |
|---|---|---|
| FOLDED (作为示例标题后缀保留) | MB §6.3.5.7.3、PC §6.3.5.9.3 | 无 |
| DROPPED_GROUP (分组标题丢了, 其下 Example 标题保留) | PC「PC – Examples」; RS「Disease Response」「Clinical Classifications」; RELREC「Peer Record Examples」「Dataset Relationship Example」 | RS、RELREC 包内出现两组同号的 `#### Example 1`, 看不出属于哪一组 |
| DROPPED_TABLE (标题丢了, 表格挂到前一标题下) | TE「Trial Elements Issues」、TE「Transitions Between Elements」(10 号) | 该表看起来属于前一个 Example |
| DROPPED_PROSE (纯叙述节, 按设计丢弃) | TA/TE/TV 的 Issues 小节 (13 个)、RS「References」、PP「…Dataset for All Examples」(只有 KB 注释) | 无 (脚本设计就是丢叙述) |

h4 只有 PC 这 14 个, 已全部修好。分组标题与 TE 两处属于同一类「非示例标题丢失」, 但都是 h2/h3, 不在本次派单范围内, 列为待决项 (修了要重建 Claude 包并重新抽检)。

## 5. 体积 (cl100k_base)

| 文件 | 修复前 | 修复后 | 差 |
|---|---|---|---|
| `09_examples_data_high.md` | 357,333 B / 138,290 tokens | 358,103 B / 138,514 tokens | +770 B / +224 tokens |
| Claude 19 个上传文件 | 4,954,334 B / 1,339,610 tokens | 4,955,104 B / 1,339,834 tokens | 同上 |
| 加 `system_prompt.md` | 4,964,777 B / 1,342,674 tokens | 4,965,547 B (4.74 MiB) / 1,342,898 tokens | 同上 |

19 个上传文件由 4.72 MiB (4.95 MB) 变为 4.73 MiB (4.96 MB)。`grep -rnE '4\.72|4\.95' releases/v1.6 web/src` 无命中, 发布文档和站点只写约 134 万 tokens、1.34M、4.7, 都不变;
.work 中的 REPORT / TEST_PLAN / RETROSPECTIVE 已改为 4.73 MiB。`grep -rn '09_examples' releases/v1.6 | grep -E '13[89]'` 无命中 (没有按文件写的 138K 一类数字)。

## 6. ZIP 与 BUILD_MANIFEST (干净提交 `a7b7ddeb` 上)

`bash tools/build_release.sh v1.6 --skip-jp` rc=0; `BUILD_MANIFEST.json` 记 `git_commit: a7b7ddeb…`, 单独提交 `0a00568b`。
构建时工作区只有一个未跟踪的 `.work/.../subagent_prompts/step_14_verifier.md`, 不在 `releases/` 内, 不影响包内容。

| ZIP | 字节 | sha256 |
|---|---|---|
| `chatgpt_bundle_v1.6.zip` | 1,590,926 | `fcf7322132e3d18f49434fca9ad666c4d7d97898d8c082fe79be7b06748ccf3f` |
| `claude_bundle_v1.6.zip` | 831,024 | `1c8b267f7125007d65005023a5bbae72aba73141018f85770aa17d3ff6039e89` |
| `gemini_bundle_v1.6.zip` | 578,724 | `cb05f9d4f6b38ef84f1262af90c77b202443a6e0b1251baecf0df1a6e5789c11` |
| `notebooklm_bundle_v1.6.zip` | 1,679,869 | `aacbf2a3a82e17ff9734f24c03eb92e7609ddb7473f79a9f2952c092d6e2546c` |

- 四个 ZIP 解压共 91 个文件, 与 `releases/v1.6/self_deploy/` 逐字节 `cmp` 一致 (0 不同)。
- 除 Claude 外三个 ZIP 字节数不变, sha256 变化来自 ZIP 内时间戳。

## 7. 测试 (在 `0a00568b` 上)

| 项 | 命令 | 结果 |
|---|---|---|
| 网站构建 | `cd web && npm ci && npm run build` | rc=0, 49 页 (不变) |
| 单元测试 | `cd web && npx vitest run` | 14 files, 65/65 passed |
| e2e | `cd web && CI=1 npx playwright test --reporter=line` | 31/31 passed |
| 链接 | `python3 tools/check_links.py` | live docs 42 (= 基线) |
| ChatGPT validator | `cd $TMPDIR/sdtm14/new3 && $PY ai_platforms/chatgpt_gpt/dev/scripts/validate_chatgpt_stage.py --stage all` | rc=0, 9/9 PASS (01/03/05 的 V5 为 WARN); 01 md5 与 `releases/v1.6` 一致 |
| Gemini validator | `$PY archive/ai_platforms/gemini_gems/dev/scripts/validate_gemini.py --stage all --uploads releases/v1.6/self_deploy/gemini/sdtm-pedia` | rc=0, 727,918 tokens (不变); 它改写的 `archive/…/validate_single_batch.md` 已恢复 |
| KB 未改 | `git diff --stat kb-2026.11.28 -- knowledge_base` | 空 |

## 8. 规则 A 抽检

见 `evidence/step_14_audit.md`。

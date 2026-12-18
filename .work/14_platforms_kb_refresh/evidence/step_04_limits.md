# S4 平台上限与历史校验脚本

> 命令: `$PY .work/14_platforms_kb_refresh/work/limits.py` (仓库根); 校验脚本在新沙箱 `$TMPDIR/sdtm14/new/ai_platforms/` 下运行 (命令见各节)

## 上限

| 平台 | 版本 | 上传文件数 | 合计 MB | 最大单文件 MB | 合计 tokens | 最大单文件 tokens | 最大单文件词数 | 上限 |
|---|---|---|---|---|---|---|---|---|
| claude | v1.5 | 19 | 4.81 | 1.01 | 1,295,510 | 256,336 | 166,412 |  |
| claude | v1.6 | 19 | 4.95 | 1.01 | 1,339,610 | 256,336 | 166,412 | 30 MB/文件; 须装进 Project Context (付费档 RAG) |
| chatgpt | v1.5 | 9 | 9.75 | 4.15 | 2,558,589 | 1,047,119 | 669,924 |  |
| chatgpt | v1.6 | 9 | 9.97 | 4.15 | 2,618,046 | 1,047,119 | 669,924 | Go/Plus 25 文件 (Pro/Business 40); 2M tokens/文本文件 |
| gemini | v1.5 | 5 | 2.34 | 0.99 | 671,761 | 259,002 | 149,861 |  |
| gemini | v1.6 | 5 | 2.55 | 1.06 | 731,381 | 274,888 | 160,004 | skill ≤100 文件, 合计 ≤100 MB, SKILL.md ≤10 MB |
| notebooklm | v1.5 | 42 | 9.80 | 1.94 | 2,576,711 | 482,732 | 302,140 |  |
| notebooklm | v1.6 | 42 | 10.02 | 1.94 | 2,636,117 | 482,732 | 302,140 | 免费 50 来源; 500K 词或 200 MB/来源 |

结论: 四平台均在上限内, 文件数与 v1.5 相同 (19 / 9 / 5 / 42)。
- ChatGPT 最大单文件 1,047,119 tokens (08, terminology 未变) < 2M; 9 文件 ≤ Go/Plus 25。Free 档 5 文件不够, 与 v1.5 相同 (教程已写明)。
- Gemini skill 5 文件 2.55 MB; 最大文件由 0.99 MB 增到 1.06 MB, 远低于上限。
- Notebook 最大来源 302,140 词 (38 号 questionnaires, 未变) < 500K; 42 来源 ≤ 免费 50。
- **Claude**: 合计 1,295,510 → 1,339,610 tokens (+44,100, +3.4%)。v1.4 时期实测 Project 容量占用约 77% (1.29M), 按比例估约 80%; 2026-12 的 Context 面板未给百分比, 本地无法测, **交协调方上传后看是否提示超出**。若超出, 方案: 去掉 13a/13c (尾部码表, 合计约 0.18M tokens, 查询仍可回落到 08 码表映射)。

## 历史校验脚本 (在新 KB 产物上)

- ChatGPT `validate_chatgpt_stage.py --stage all`: V1-V4 / V7 全 PASS; **V5 (2026-04 设的每文件 token 预算) 3 个 FAIL**: 01 47,238 > 47,000; 03 26,627 > 21,000; 05 82,252 > 69,000。
  这是当时按「源大小 ×1.15」估的内部预算, 不是平台上限 (2M/文件); KB 补修使 model / assumptions 变长所致, 不改脚本, 记录在此。
- Gemini `validate_gemini.py --stage all --uploads gemini_gems/current/uploads` (含手写 04): rc=0 PASS, 合计 725,545 tokens。
- NotebookLM `validate_bucket_coverage.py`: 所有 bucket 引用文件都存在; WARN 1 条 (03 号名称不含 SC, v1.4 起即有, 外观问题)。
- NotebookLM `cluster_req_variables.py`: Req 变量覆盖 176/176 (见 regen 日志)。

> 补记 (S6 后): Gemini 04 三处修正 (L954 / L989 / L997, 见 `failures/step_06_attempt_{1,2}.md`)。
> 04 从 53,187 增至 53,247 tokens (+60), Gemini 合计约 731,441 tokens, 仍远低于上限。复跑: `$TMPDIR/sdtm14venv/bin/python -c "import tiktoken;…"` (cl100k_base 计数 04 文件)。

> 补记 (第二轮 S10 后): Gemini 04 全文修订 (含第七轮) 后为 55,560 tokens (cl100k), Gemini 合计约 72.8 万 tokens (`validate_gemini.py` rc=0), 仍远低于上限。实数见 `evidence/step_13_tests.md` §2。

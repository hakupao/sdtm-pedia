# S2 防静默丢失检查 (kb-2026.11.28 产物)

> 命令: `python3 .work/14_platforms_kb_refresh/work/integrity.py $TMPDIR/sdtm14/old $TMPDIR/sdtm14/new .` (沙箱由 sandbox.sh + regen.sh 生成, 见 step_00)

## A. 原样合并段 vs kb-2026.11.28 (全量)

| 平台 | 文件数 | 段数 | EXACT | NORM | DIFF | 无对应 KB 文件 |
|---|---|---|---|---|---|---|
| chatgpt | 9 | 296 | 296 | 0 | 0 | 0 |
| gemini | 3 | 205 | 205 | 0 | 0 | 0 |
| notebooklm | 40 | 296 | 296 | 0 | 0 | 0 |
| claude | 3 | 12 | 12 | 0 | 0 | 0 |

## B. 来源集合 (新旧产物引用的 KB 路径)

- chatgpt: 旧 296 / 新 296; 仅旧 无; 仅新 无
- gemini: 旧 205 / 新 205; 仅旧 无; 仅新 无
- notebooklm: 旧 296 / 新 296; 仅旧 无; 仅新 无
- claude: 旧 291 / 新 291; 仅旧 无; 仅新 无

## C. Claude 压缩/抽取文件逐域条目数 (产物/KB)

覆盖率 = 产物条目数 / KB 条目数. 只列「新覆盖率 < 旧覆盖率」或「新产物为 0 而 KB > 0」的域.

| 指标 | 旧合计 产物/KB | 新合计 产物/KB | 覆盖下降的域 |
|---|---|---|---|
| 05_vars | 1917/1917 | 1917/1917 | 无 |
| 06_top | 412/412 | 423/423 | 无 |
| 07_ex | 196/195 | 192/189 | 无 |
| 09/10_ex | 195/195 | 189/189 | PP (4/3→3/3) |
| 04_vars | 1499/1917 | 1499/1917 | 无 |

说明: PP 09/10 的「4/3→3/3」是旧产物多数了一个 (旧 PP 有 §6.3.5.9.3 自写小节), 新产物 3/3 完整。07 新合计 192/189 > 100%: PC 的「Example 1」在 KB 里出现两次 (PC 自身例子 + §6.3.5.9.3 例子 1), 目录各列一条。

## 本步发现并已修的静默丢失 (首次在新 KB 上跑时)

| # | 现象 | 原因 | 处置 |
|---|---|---|---|
| 1 | NotebookLM 3 个脚本报错退出 (`cannot find '## 一'`) | VARIABLE_INDEX 骨架 2026-08-04 (8fd647ba) 由中文改英文 | 补丁 2: 中英文骨架都认 |
| 2 | Claude 04 第 1/2/3 节**静默为空** (退出码 0) | 同上, `compress_var_index` 按 `## 一、` 切节 | 补丁 2 |
| 3 | Claude 05 整列删除 Notes | 新 KB Notes 精简版 66,079 tokens 超 v1 时期阈值 66,000, 自动退到 L4 | 补丁 3: 阈值 70,000, 保持 v1.4 格式 |
| 4 | Claude 07 MB 变成「(no ## Example headings found)」, 09 的 MB 例子无标题 | Tier B 去掉 MB 重复的 `## Example 1-3`, 只剩 `### Example 1-4` | 补丁 4: 无 `## Example` 时认 `###/####`, 并附 §小节名 |
| 5 | Claude 04 CT 小节标题写「135 CT codes」, 实际 147 行 | 标题条数写死 | 补丁 5 |

另: KB 自身在 Tier B 删除了 KB 自写的 PP「Method label mapping (anti-drift anchor)」表 (PDF 无此表), 故四平台包里都不再有该表; ChatGPT / Claude 指令里的 Method A-D 对照仍在。属 KB 决定, 不在本任务改。

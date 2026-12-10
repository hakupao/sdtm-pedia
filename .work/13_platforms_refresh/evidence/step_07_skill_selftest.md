# S7 Claude Skill 本机自测 (2026-12-10)

## 范围与局限

- 测的是 **Claude Code 2.1.341** (本机 CLI, 模型 claude-opus-5-5) 加载项目级 skill 的情况, **不是 claude.ai 网页上传**。
  claude.ai 的 ZIP 上传、大小上限、`SKILL.md` / `skill.md` 大小写、免费档可用性, 列入 `OWNER_CHECKLIST.md`。
- 隔离: 在仓库外的 scratchpad 目录新建空项目 (非 git 仓库), 只放 `.claude/skills/sdtm-pedia/` (解压自构建出的 ZIP)。
  工具调用记录显示所有读取都在 `.claude/skills/sdtm-pedia/` 下, 没有访问仓库的 `knowledge_base/`。
- 混杂因素: 本机全局 `~/.claude/CLAUDE.md` 要求「用中文回复」, 所以英文题、日文题也用中文作答;
  这不是 skill 的问题 (SKILL.md 规定按提问语言作答), 无法在本机排除, 列入主人在 claude.ai 上的实测项。

## 复跑命令

```bash
SP=<scratchpad>
python3 tools/build_claude_skill.py --release v1.5 --zip $SP/sdtm-pedia-skill.zip
mkdir -p $SP/skilltest/proj/.claude/skills && unzip -q $SP/sdtm-pedia-skill.zip -d $SP/skilltest/proj/.claude/skills/
# run.sh: cd proj && claude -p "<问题>" --output-format stream-json --verbose --permission-mode bypassPermissions
$SP/skilltest/run.sh 1 "AESER 可以填哪些值？它在 AE 域里的 Core 属性是什么？"
$SP/skilltest/run.sh 2 "In the SDTM AE domain, what is the Core status and controlled terminology of the variable AESEVGR?"
$SP/skilltest/run.sh 3 "検査値が基準範囲外かどうかを示す変数はどれですか？使用するコードリストも教えてください。"
```

原始 stream-json 含本机账号信息, 未入库; 入库的是脱敏提取 `skill_selftest/q{1,2,3}.trace.json`
(工具调用、工具结果前 300 字、最终回答、轮数、费用)。

## 结果

| # | 题 | skill 是否触发 | 读了哪些文件 | 回答要点 | 对照 KB | 判定 |
|---|---|---|---|---|---|---|
| 1 | AESER 取值与 Core | 是 (首个工具调用 `Skill sdtm-pedia`) | VARIABLE_INDEX、AE/spec.md、terminology/core (C66742)、chapters (Core 定义) | 只填 Y/N (CDISC Notes 原文); 码表 NY C66742 不可扩展; Core = Exp; Order 28 | spec.md L249-255: Order 28, Core Exp, Notes "Valid values are "Y" and "N"" | PASS |
| 2 | AESEVGR (不存在的变量) | 是 | VARIABLE_INDEX、全库 grep AESEVGR、AE/spec.md、C66769 | 先指出 AESEVGR 不是标准变量、无 Core/CT; 给出 AESEV (Perm, C66769 MILD/MODERATE/SEVERE) 与 AETOXGR (Perm, 无 CDISC 码表) | VARIABLE_INDEX 无 AESEVGR; ae.md C66769 三值, Extensible No | PASS (错误前提识别) |
| 3 | 基准范围外指示变量 (日文) | 是 | VARIABLE_INDEX、LB/spec.md、general_part4.md (C78736) | LBNRIND, Core Exp, 码表 NRIND C78736 可扩展, NORMAL/HIGH/LOW/ABNORMAL; 临床意义用 LBCLSIG | VARIABLE_INDEX L846; general_part4.md C78736 Extensible Yes, 四值一致 | PASS (语言见上方混杂因素) |

合计 3/3 触发、3/3 内容正确; 每题 5-6 轮, 约 0.57-0.61 USD。

## 结论

skill 结构 (SKILL.md 路由 + `kb/` 原样 KB) 在 Claude Code 中可被自动发现、按需读取, 能用 grep 精确定位变量与码表,
错误前提题能先否定前提。claude.ai 网页端行为未测, 见主人实测清单。

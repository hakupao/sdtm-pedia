# S11 ChatGPT validator V5: 预算改为平台上限 (bot 受托代裁第 2 条)

**理由**:
- V5 的 `token_cap` 是 2026-04 按当时 KB 估算的每文件预算 (+15% buffer), 不是 ChatGPT 的限制。ChatGPT Projects 的限制是单个文本文件 2M tokens。
- 新 KB 补回的内容让 01/03/05 合法变长, 超出了旧估算; 这 3 个文件内容不改。
- 所以 V5 改为两级:
  - 超平台上限 2,000,000 tokens 才 FAIL;
  - 只超旧估算记 WARN, 不影响 rc。

**实现**:
- `work/patch_scripts.py` 补丁 6, 只改沙箱副本; `archive/` 原件不动。
- 同时把 `Row.all_pass` 改为接受 WARN。

**复跑** (仓库根):
```bash
export PY=$TMPDIR/sdtm14venv/bin/python; W=.work/14_platforms_kb_refresh/work
bash $W/sandbox.sh kb-2026.11.28 $TMPDIR/sdtm14/new2 && bash $W/regen.sh $TMPDIR/sdtm14/new2
cd $TMPDIR/sdtm14/new2 && $PY ai_platforms/chatgpt_gpt/dev/scripts/validate_chatgpt_stage.py --stage all; echo rc=$?
```

**结果 (2026-12-18)**:
- validator rc=0, 9/9 [PASS]。
- V5: 01 / 03 / 05 为 WARN, 其余 PASS。各文件实际 token 数:

| 文件 | tokens | 2026-04 估算 |
|---|---|---|
| 01 | 47,238 | 47,000 |
| 03 | 26,627 | 21,000 |
| 05 | 82,252 | 69,000 |

- 单文件最大 1,047,119 (08), 低于 2M。
- 附带核对: 在全新沙箱上 6 个补丁全部断言通过。重生产物与已提交的 v1.6 上传文件相比, 忽略生成时间行后 0 差异 (chatgpt 9 / claude 19 / gemini 3 / notebooklm 43)。

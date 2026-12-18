#!/usr/bin/env bash
# 在 sandbox.sh 建好的沙箱里按 v1.4 参数重跑四平台合并脚本, 产物收集到 <sandbox>/out/<platform>/.
# 用法: PY=<带 tiktoken 的 python> bash .work/14_platforms_kb_refresh/work/regen.sh <sandbox-dir>
# 需 tiktoken (cl100k_base); 本次用 `uv venv $TMPDIR/sdtm14venv --python 3.11 && uv pip install tiktoken` (0.14.0).
set -euo pipefail
SB="$1"; PY="${PY:-python3}"
REPO="$(git rev-parse --show-toplevel)"
E="$REPO/archive/ai_platforms/claude_projects/dev/evidence"   # 冻结的分层清单 (D1/F1/G1/V6.1)
cd "$SB"
P=ai_platforms
# 补丁 (DI 段 + VARIABLE_INDEX 英文骨架), 见 patch_scripts.py
python3 "$REPO/.work/14_platforms_kb_refresh/work/patch_scripts.py" "$SB"

echo "== ChatGPT"; $PY $P/chatgpt_gpt/dev/scripts/merge_for_chatgpt.py --stage all | grep -E "tokens|FAIL" || true
echo "== Gemini";  $PY $P/gemini_gems/dev/scripts/merge_for_gemini.py --stage c_refactor | grep -E "tokens" || true
echo "== NotebookLM"; N=$P/notebooklm
$PY $N/dev/scripts/extract_req_vars.py --index knowledge_base/VARIABLE_INDEX.md --out $N/dev/evidence/req_vars_full_set.md
$PY $N/dev/scripts/cluster_req_variables.py --config $N/dev/scripts/bucket_config.json --index knowledge_base/VARIABLE_INDEX.md \
  --knowledge-base knowledge_base --out-mapping $N/dev/evidence/source_mapping.md --out-manifest $N/current/uploads/MANIFEST.md \
  --out-audit $N/dev/evidence/req_vars_coverage_audit.md
$PY $N/dev/scripts/merge_sources.py --config $N/dev/scripts/bucket_config.json --knowledge-base knowledge_base \
  --variable-index knowledge_base/VARIABLE_INDEX.md --evidence-dir $N/dev/evidence --out-dir $N/current/uploads \
  --out-manifest $N/current/uploads/MANIFEST.md
echo "== Claude"; C=$P/claude_projects
for s in compress_index merge_model compress_var_index merge_specs compress_assumptions catalog_examples catalog_terminology; do
  $PY $C/scripts/$s.py > /dev/null
done
$PY $C/scripts_v2/rebuild_chapters_full.py > /dev/null
# rc=1 = 超过 v2 当时设的 50K 软硬上限提示, 历史上即接受 (build_v2_stage: "接受 rc=1 cap-warning"); 其他非 0 照样失败
for t in "high --domain-list" "others --exclude-list"; do
  rc=0; $PY $C/dev/scripts/extract_examples_data.py --tier $t "$E/D1_domain_list.md" || rc=$?
  [ $rc -le 1 ] || exit $rc
done
$PY $C/scripts_v2/extract_terminology_terms.py --tier high --list "$E/F1_codelist_high.txt" > /dev/null
$PY $C/scripts_v2/extract_terminology_terms.py --tier mid  --list "$E/G1_codelist_mid.txt" > /dev/null
$PY $C/scripts_v2/extract_terminology_terms.py --tier tail --list "$E/V6.1_codelist_tail.txt" > /dev/null

# 收集
rm -rf out; mkdir -p out/chatgpt out/gemini out/notebooklm out/claude
cp $P/chatgpt_gpt/current/uploads/*.md out/chatgpt/
cp $P/gemini_gems/current/uploads/0[123]_*.md out/gemini/
cp $N/current/uploads/*.md out/notebooklm/
cp $C/output/*.md $C/output_v2/*.md out/claude/
cp knowledge_base/ROUTING.md out/claude/00_routing.md      # v1.4 的 00 = ROUTING.md 原样
rm -f out/claude/upload_manifest*.md out/claude/system_prompt*.md
for d in out/*; do echo "$d: $(ls $d | wc -l | tr -d ' ') files"; done

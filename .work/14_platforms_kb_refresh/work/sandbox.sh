#!/usr/bin/env bash
# 建沙箱: 指定 git ref 的 knowledge_base/ + 历史合并脚本按原目录层级摆放 (脚本不改).
# 用法: bash .work/14_platforms_kb_refresh/work/sandbox.sh <git-ref> <sandbox-dir>
# 必须在仓库根执行. 沙箱放仓库外 (默认 $TMPDIR).
set -euo pipefail
REF="$1"; SB="$2"
REPO="$(git rev-parse --show-toplevel)"
A="$REPO/archive/ai_platforms"
rm -rf "$SB"; mkdir -p "$SB"
git -C "$REPO" archive "$REF" knowledge_base | tar -x -C "$SB"
P="$SB/ai_platforms"
# ChatGPT / Gemini: SCRIPT_DIR.parent.parent = <platform>/, 再上两级 = root
mkdir -p "$P/chatgpt_gpt/dev/scripts" "$P/chatgpt_gpt/current/uploads" "$P/gemini_gems/dev/scripts" "$P/gemini_gems/current/uploads"
cp "$A"/chatgpt_gpt/dev/scripts/*.py "$P/chatgpt_gpt/dev/scripts/"
cp "$A"/gemini_gems/dev/scripts/*.py "$P/gemini_gems/dev/scripts/"
# NotebookLM: 参数驱动
mkdir -p "$P/notebooklm/dev/scripts" "$P/notebooklm/dev/evidence" "$P/notebooklm/current/uploads"
cp "$A"/notebooklm/dev/scripts/* "$P/notebooklm/dev/scripts/"
# Claude v1 脚本 parents[3] = root → ai_platforms/claude_projects/scripts/
mkdir -p "$P/claude_projects/scripts" "$P/claude_projects/scripts_v2" "$P/claude_projects/dev/scripts" "$P/claude_projects/output" "$P/claude_projects/output_v2"
cp "$A"/claude_projects/archive/v1/scripts/*.py "$P/claude_projects/scripts/"
# Claude v2: extract_examples_data parents[4] → dev/scripts/; 其余 parents[3] → scripts_v2/
cp "$A"/claude_projects/dev/scripts/*.py "$P/claude_projects/scripts_v2/"
cp "$A"/claude_projects/dev/scripts/extract_examples_data.py "$P/claude_projects/dev/scripts/"
echo "sandbox ready: $SB ($(find "$SB/knowledge_base" -name '*.md' | wc -l | tr -d ' ') KB md @ $REF)"

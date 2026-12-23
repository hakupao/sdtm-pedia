#!/usr/bin/env bash
# 在仓库外的沙箱里跑 Tier B 的脚本 (T0 变异基线 / 台账整链).
# 为什么要沙箱: .work/10_tier_b_repair/scripts/ 里的仓库根写死成主检出的绝对路径, 在别的 worktree 里直接跑会读写主检出.
# 做法: 本地 clone 当前仓库 → 检出指定 ref → 从主检出只读拷入 gitignored 输入 (PDF 文本层等) → 只在沙箱副本里把写死的路径换成沙箱路径.
# 仓库里的脚本不改, 主检出只读.
# 用法 (仓库根): bash .work/16_kb_next/scripts/tierb_sandbox.sh <ref> <sandbox-dir> <main-checkout>
set -euo pipefail
REF=$(git rev-parse "$1^{commit}"); SB=$2; MAIN=$3
[ ! -e "$SB" ] || { echo "sandbox exists: $SB"; exit 1; }
git clone -q --shared --no-checkout "$(git rev-parse --show-toplevel)" "$SB"
git -C "$SB" remote remove origin
git -C "$SB" config core.abbrev 7   # 台账证据里的短哈希是 7 位; 新版 git 默认 8 位会让台账字节不同
git -C "$SB" checkout -q "$REF"
SB=$(cd "$SB" && pwd -P); W=.work/10_tier_b_repair/work
for x in pdf_pages pdf_bbox pdf_atoms.jsonl md_atoms.jsonl coverage_ledger.wc.pre_t3.jsonl t3_attempt1 t3_attempt2 t3_attempt3; do
  cp -R "$MAIN/$W/$x" "$SB/$W/"
done
OLD=/Volumes/DevSSD/Project/sdtm-pedia
grep -rlF "$OLD" "$SB/.work/10_tier_b_repair/scripts" | while read -r f; do OLD="$OLD" NEW="$SB" perl -pi -e 's/\Q$ENV{OLD}\E(?![\w-])/$ENV{NEW}/g' "$f"; done
if grep -rnE "$OLD(/|\"|'|\$)" "$SB/.work/10_tier_b_repair/scripts"; then echo "leftover main-checkout path"; exit 1; fi
mkdir -p "$SB/.work/10_tier_b_repair/work/scratch/t3"   # 缺这个目录 t3_mutation.sh 会全部假红
echo "sandbox ready: $SB @ $(git -C "$SB" rev-parse --short HEAD); KB tree $(git -C "$SB" rev-parse HEAD:knowledge_base)"

#!/usr/bin/env bash
# web/scripts/build-bundles.sh — produces the platform zip bundles in web/dist-bundles/
# claude_skill (v1.5) is NOT a release asset: claude.ai caps a skill ZIP at 200 files and ours has 297
# (tested 2026-12-10). Set INCLUDE_CLAUDE_SKILL=1 to build it anyway (claude_skill bundle + importable
# sdtm-pedia-skill_$VERSION.zip) for local testing; do not upload those to the GitHub Release.
set -euo pipefail

VERSION="${1:-v1.0}"
SRC_ROOT="$(cd "$(dirname "$0")/../.." && pwd)/releases/${VERSION}/self_deploy"
OUT_DIR="$(cd "$(dirname "$0")/.." && pwd)/dist-bundles"

mkdir -p "$OUT_DIR"
rm -f "$OUT_DIR"/*.zip

PLATFORMS="claude chatgpt gemini notebooklm"
INCLUDE_CLAUDE_SKILL="${INCLUDE_CLAUDE_SKILL:-0}"
[[ "$INCLUDE_CLAUDE_SKILL" == 1 && -d "$SRC_ROOT/claude_skill" ]] && PLATFORMS="$PLATFORMS claude_skill"

for PLATFORM in $PLATFORMS; do
  SRC="$SRC_ROOT/$PLATFORM"
  if [[ ! -d "$SRC" ]]; then
    echo "ERROR: $SRC not found" >&2
    exit 1
  fi
  OUT="$OUT_DIR/${PLATFORM}_bundle_${VERSION}.zip"
  ( cd "$SRC_ROOT" && zip -rqX "$OUT" "$PLATFORM/" -x "*.DS_Store" -x "*/.omc/*" )
  echo "✓ $OUT  ($(du -h "$OUT" | cut -f1))"
done

# Importable Claude skill: the skill folder must be the ZIP root.
if [[ "$INCLUDE_CLAUDE_SKILL" == 1 && -d "$SRC_ROOT/claude_skill/sdtm-pedia" ]]; then
  OUT="$OUT_DIR/sdtm-pedia-skill_${VERSION}.zip"
  ( cd "$SRC_ROOT/claude_skill" && zip -rqX "$OUT" "sdtm-pedia/" -x "*.DS_Store" -x "*/.omc/*" )
  echo "✓ $OUT  ($(du -h "$OUT" | cut -f1))"
fi

echo ""
echo "Done. Upload to GH Release: gh release create $VERSION $OUT_DIR/*.zip"

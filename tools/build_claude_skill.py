#!/usr/bin/env python3
"""Build the SDTM Pedia Claude skill folder (and optionally its upload ZIP).

The skill = tools/claude_skill/SKILL.md + the knowledge base at a KB tag, copied unchanged under kb/.
The KB is read from the git tag (not the working tree), so a release stays pinned to one KB version.

Usage:
  python3 tools/build_claude_skill.py --release v1.5 [--kb-tag kb-2026.11.28] [--zip OUT.zip]
"""
import argparse
import io
import re
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path
from typing import NoReturn

ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "sdtm-pedia"
LINK_RE = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")


def fail(msg) -> NoReturn:
    sys.exit(f"ERROR: {msg}")


def check_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail("SKILL.md has no YAML frontmatter")
    fields = dict(re.findall(r"^(\w+): (.*)$", m.group(1), re.M))
    name, desc = fields.get("name", ""), fields.get("description", "").strip('"')
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name) or re.search(r"claude|anthropic", name):
        fail(f"bad skill name {name!r}")
    if name != SKILL_NAME:
        fail(f"skill name {name!r} must equal folder name {SKILL_NAME!r}")
    # claude.ai help centre: 200 chars; platform docs: 1,024. Keep to the stricter one.
    if not desc or len(desc) > 200:
        fail(f"description length {len(desc)} not in 1..200")
    body_lines = text[m.end():].count("\n")
    if body_lines >= 500:
        fail(f"SKILL.md body has {body_lines} lines (keep under 500)")
    return name, len(desc), body_lines


def extract_kb(tag, dest):
    data = subprocess.run(["git", "-C", str(ROOT), "archive", "--format=tar", tag, "knowledge_base"],
                          check=True, capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        for member in tar.getmembers():
            if not member.isfile():
                continue
            rel = Path(member.name).relative_to("knowledge_base")
            out = dest / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            fh = tar.extractfile(member)
            assert fh is not None
            out.write_bytes(fh.read())


def check_links(kb):
    broken = []
    for md in kb.rglob("*.md"):
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if "://" in target:
                continue
            if not (md.parent / target).resolve().is_file():
                broken.append(f"{md.relative_to(kb)} -> {target}")
    return broken


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--release", required=True)
    ap.add_argument("--kb-tag", default="kb-2026.11.28")
    ap.add_argument("--zip")
    args = ap.parse_args()

    src_skill = ROOT / "tools" / "claude_skill" / "SKILL.md"
    text = src_skill.read_text(encoding="utf-8")
    if args.kb_tag not in text:
        fail(f"SKILL.md does not mention KB tag {args.kb_tag}")
    name, desc_len, body_lines = check_frontmatter(text)

    out = ROOT / "releases" / args.release / "self_deploy" / "claude_skill" / SKILL_NAME
    if out.exists():
        shutil.rmtree(out)
    (out / "kb").mkdir(parents=True)
    shutil.copyfile(src_skill, out / "SKILL.md")
    extract_kb(args.kb_tag, out / "kb")

    broken = check_links(out / "kb")
    files = sorted(p for p in out.rglob("*") if p.is_file())
    size = sum(p.stat().st_size for p in files)
    print(f"skill {name}: {len(files)} files, {size / 1e6:.2f} MB, description {desc_len} chars, "
          f"SKILL.md body {body_lines} lines, KB {args.kb_tag}")
    print(f"relative .md links in kb/: {len(broken)} broken")
    for b in broken[:20]:
        print("  ", b)

    if args.zip:
        zpath = Path(args.zip).resolve()
        zpath.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
            for p in files:
                zf.write(p, Path(SKILL_NAME) / p.relative_to(out))
        print(f"zip {zpath} ({zpath.stat().st_size / 1e6:.2f} MB, root folder {SKILL_NAME}/)")


if __name__ == "__main__":
    main()

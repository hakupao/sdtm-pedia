#!/usr/bin/env python3
"""S6 规则 A 抽样: 从 v1.4 → kb-2026.11.28 的 KB diff 块中, 用固定种子为每平台抽 6 条.
Claude: 至少 3 条落在有损/抽取文件 (04 变量索引 / 05 spec / 06 assumptions / 07 目录); Gemini: 5 条 + 1 条手写 04 事实核对.
用法 (仓库根): python3 sample_audit.py --seed 20261218 > evidence/step_06_samples.md
"""
import argparse
import random
import re
import subprocess
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, default=20261218)
args = ap.parse_args()
rng = random.Random(args.seed)
V = Path("releases/v1.6/self_deploy")

diff = subprocess.run(["git", "diff", "-U0", "v1.4", "kb-2026.11.28", "--", "knowledge_base"],
                      capture_output=True, text=True, check=True).stdout
hunks = []
cur = None
for ln in diff.splitlines():
    if ln.startswith("+++ b/"):
        cur = ln[6:]
    elif ln.startswith("@@"):
        hunks.append({"file": cur, "hdr": ln, "old": [], "new": []})
    elif hunks and ln.startswith("-") and not ln.startswith("---"):
        hunks[-1]["old"].append(ln[1:])
    elif hunks and ln.startswith("+") and not ln.startswith("+++"):
        hunks[-1]["new"].append(ln[1:])


def substantive(h):
    new = " ".join(h["new"])
    words = re.findall(r"[A-Za-z]{3,}", new)
    return len(words) >= 6 and h["old"] != h["new"]


hunks = [h for h in hunks if h["file"] and substantive(h)]


def files_with_source(plat_dir, kbfile):
    rel = kbfile
    alt = "`" + kbfile.removeprefix("knowledge_base/") + "`"
    out = []
    for f in sorted(plat_dir.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        if f"<!-- source: {rel} -->" in t or f"## Source: {alt}" in t:
            out.append(f)
    return out


def claude_target(kbfile):
    if kbfile.startswith("knowledge_base/chapters/"): return ["02_chapters.md"]
    if kbfile.startswith("knowledge_base/model/"): return ["03_model.md"]
    if kbfile.endswith("VARIABLE_INDEX.md"): return ["04_variable_index.md"]
    if kbfile.endswith("/spec.md"): return ["05_mega_spec.md"]
    if kbfile.endswith("/assumptions.md"): return ["06_assumptions.md"]
    if kbfile.endswith("/examples.md"):
        tgt = [f.name for f in files_with_source(V / "claude/uploads", kbfile) if f.name.startswith(("09", "10"))]
        return tgt + ["07_examples_catalog.md"]
    return []


PLAT = {"chatgpt": V / "chatgpt/uploads", "gemini": V / "gemini/sdtm-pedia", "notebooklm": V / "notebooklm/uploads"}
samples = []
for plat, d in PLAT.items():
    pool = hunks[:]
    rng.shuffle(pool)
    picked, seen_files = [], set()
    want = 5 if plat == "gemini" else 6
    for h in pool:
        if h["file"] in seen_files:
            continue
        tgt = files_with_source(d, h["file"])
        if not tgt:
            continue
        picked.append((plat, [t.name for t in tgt], h)); seen_files.add(h["file"])
        if len(picked) == want:
            break
    samples += picked
# Claude: 3 lossy (distinct targets among 04/05/06/07) + 3 any
pool = hunks[:]
rng.shuffle(pool)
lossy_targets, seen_files, cl = set(), set(), []
for h in pool:
    t = claude_target(h["file"])
    lossy = [x for x in t if x[:2] in ("04", "05", "06", "07")]
    pick = None
    if lossy and len([c for c in cl if c[3]]) < 3:
        cand = [x for x in lossy if x not in lossy_targets]
        if cand:
            pick = ([cand[0]], True); lossy_targets.add(cand[0])
    elif t and len([c for c in cl if not c[3]]) < 3:
        nonlossy = [x for x in t if x[:2] not in ("04", "05", "06", "07")]
        if nonlossy:
            pick = (nonlossy, False)
    if pick and h["file"] not in seen_files:
        cl.append(("claude", pick[0], h, pick[1])); seen_files.add(h["file"])
    if len(cl) == 6:
        break
samples += [(p, t, h) for p, t, h, _ in cl]


def clip(lines, n=700):
    s = "\n".join(lines).strip()
    return s if len(s) <= n else s[:n] + " …(截断, 全文见 git diff)"


print(f"# S6 规则 A 抽样清单 (seed={args.seed})\n")
print("> 生成: `python3 .work/14_platforms_kb_refresh/work/sample_audit.py --seed 20261218` (仓库根)。")
print("> 总体: `git diff -U0 v1.4 kb-2026.11.28 -- knowledge_base` 中实质性 diff 块 (新文本 ≥6 个英文词) "
      f"共 {len(hunks)} 块; 每平台 6 条, 同一 KB 文件只抽 1 次。Gemini 第 6 条为手写 04 的事实核对 (GE6)。\n")
for i, (plat, tgt, h) in enumerate(samples, 1):
    sid = f"{plat[:2].upper()}{sum(1 for s in samples[:i] if s[0] == plat)}"
    print(f"## {sid} — {plat}\n")
    print(f"- KB 文件: `{h['file']}`  diff 块: `{h['hdr']}`")
    print(f"- 平台文件: {', '.join('`' + t + '`' for t in tgt)}")
    print(f"- 旧文本 (v1.4):\n\n```text\n{clip(h['old']) or '(无, 纯新增)'}\n```\n")
    print(f"- 新文本 (kb-2026.11.28):\n\n```text\n{clip(h['new'])}\n```\n")
print("## GE6 — gemini (手写 04 事实核对)\n")
print("- 平台文件: `04_business_scenarios_and_cross_domain.md` §1.24b「PC 浓度与 PP 参数的 RELREC 关联 (§6.3.5.9.3)」")
print("- 核对: 该节关于 Method A–D 与 IDVAR 的表述, 是否与当前 KB `knowledge_base/domains/PC/examples.md` §6.3.5.9.3 一致。\n")

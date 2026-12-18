"""Find KB lines added v1.4->kb-2026.11.28 that appear in all 4 v1.6 bundles and in none of the v1.5 bundles."""
import subprocess, pathlib, re, collections
P = ["chatgpt", "claude", "gemini", "notebooklm"]
def corpus(v):
    out = {}
    for p in P:
        d = pathlib.Path(f"releases/{v}/self_deploy/{p}")
        out[p] = "\n".join(f.read_text(errors="ignore") for f in d.rglob("*.md"))
    return out
new, old = corpus("v1.6"), corpus("v1.5")
diff = subprocess.run(["git", "diff", "-U0", "v1.4", "kb-2026.11.28", "--", "knowledge_base"], capture_output=True, text=True).stdout
cur, hits = None, collections.defaultdict(list)
for ln in diff.splitlines():
    if ln.startswith("+++ b/"): cur = ln[6:]; continue
    if not ln.startswith("+") or ln.startswith("+++"): continue
    s = ln[1:].strip()
    if len(s) < 40 or s.startswith("|---") or "Controlled Terms" in s: continue
    if all(s in new[p] for p in P) and not any(s in old[p] for p in P):
        hits[cur].append(s)
for f, ls in sorted(hits.items(), key=lambda x: -len(x[1])):
    print(f"## {f} ({len(ls)})")
    for s in ls[:400]: print("   ", s[:220])

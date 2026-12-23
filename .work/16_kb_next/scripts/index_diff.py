#!/usr/bin/env python3
"""VARIABLE_INDEX.md 旧版 vs 新版逐行逐格分类, 并 (另写一个解析器, 不 import 生成器) 把新版第 2 节每一格对回 domains/*/spec.md.
用法 (仓库根): python3 -I .work/16_kb_next/scripts/index_diff.py <old.md> <new.md> [--sample SEED N OUT.md]"""
import collections, random, re, sys
old, new = (open(p, encoding="utf-8").read().split("\n") for p in sys.argv[1:3])
assert len(old) == len(new), (len(old), len(new))
sec = {}; cur = 0; dom = None; doms = {}
for n, l in enumerate(new):
    if l.startswith("## "): cur = int(l[3]) if l[3].isdigit() else 0
    m = re.match(r"### (\w+) — ", l); dom = m.group(1) if m and cur == 2 else dom if cur == 2 else None
    sec[n] = cur; doms[n] = dom
COL = ["Variable", "Label", "Type", "Role", "Core", "CT"]; C = collections.Counter(); rows = []
cells = lambda l: [x.strip() for x in l.strip().strip("|").split(" | ")]
for n, (a, b) in enumerate(zip(old, new)):
    if a == b: continue
    if "Generated:" in a: C["文件头 Generated 日期"] += 1; continue
    assert sec[n] == 2, (n + 1, a, b); x, y = cells(a), cells(b); assert len(x) == len(y) == 6, (n + 1, a, b)
    d = [COL[i] for i in range(6) if x[i] != y[i]]; assert len(d) == 1, (n + 1, d); i = COL.index(d[0]); u, v = x[i], y[i]
    if d == ["CT"]:
        strip = re.sub(r"\([^()]*\) ?(?=C\d)", "", v)
        k = "CT — → *" if (u, v) == ("—", "*") else f"CT 加短名 ({len(re.findall(r'C[0-9]+', v))} 码)" if re.sub(r"[;,\s]", "", strip) == re.sub(r"[;,\s]", "", u) else "CT 其他"
    else: k = f"{d[0]} {u} → {v}"
    C[k] += 1; rows.append((n + 1, doms[n], x[0], d[0], u, v, k))
print("不同的行:", sum(C.values())); [print("  ", k, v) for k, v in sorted(C.items(), key=lambda t: -t[1])]
for s in (0, 1, 3): print(f"第 {s} 节 (0 = 文件头) 不同的行:", sum(1 for n in sec if sec[n] == s and old[n] != new[n]))
# 全量: 新版第 2 节每行 6 格 vs spec.md
bad = 0; nrow = 0
for n, l in enumerate(new):
    if sec[n] != 2 or not l.startswith("| ") or l.startswith("| Variable |"): continue
    y = cells(l); sp = open(f"knowledge_base/domains/{doms[n]}/spec.md", encoding="utf-8").read()
    blk = re.split(r"\n#{2,3} ", sp.split(f"\n### {y[0]}\n", 1)[1], maxsplit=1)[0]; nrow += 1
    g = lambda k: (re.search(rf"^- \*\*{k}:\*\*[ \t]*(.*)$", blk, re.M) or [None, "?"])[1].strip()
    want = [y[0], g("Label"), g("Type"), g("Role"), g("Core"), g("Controlled Terms") or "—"]
    if want != y: bad += 1; print("与 spec 不符", n + 1, want, y)
print(f"第 2 节全量对 spec.md: {nrow} 行 x 6 格, 不符 {bad}")
if "--sample" in sys.argv:
    i = sys.argv.index("--sample"); seed, N, out = int(sys.argv[i + 1]), int(sys.argv[i + 2]), sys.argv[i + 3]
    ty = [r for r in rows if r[3] == "Type"]; st = [r for r in rows if r[6] == "CT — → *"]; mu = [r for r in rows if re.search(r"\([2-9] 码\)", r[6])]
    one = [r for r in rows if r[6] == "CT 加短名 (1 码)"]; R = random.Random(seed)
    pick = ty + R.sample(st, 8) + R.sample(mu, 4) + R.sample(one, N - len(ty) - 12); R.shuffle(pick)
    with open(out, "w", encoding="utf-8") as f:   # 只给位置和新值, 不给分类和 spec 的值
        f.write("| # | VARIABLE_INDEX.md 行 | 域 | 变量 | 索引整行 |\n|---|---|---|---|---|\n")
        for k, r in enumerate(pick, 1): f.write(f"| {k} | {r[0]} | {r[1]} | {r[2]} | `{new[r[0] - 1]}` |\n".replace(" | `| ", " | `").replace(" |` |", "` |"))
    print("sample:", len(pick), dict(collections.Counter(r[6] for r in pick)))
sys.exit(1 if bad or C["CT 其他"] else 0)

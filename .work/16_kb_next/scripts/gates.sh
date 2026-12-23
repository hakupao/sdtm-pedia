#!/usr/bin/env bash
# 闸 (step 05). 在 tierb_sandbox.sh 建好的沙箱里跑, 不碰仓库. 用法: bash gates.sh <sandbox> old|rebuild|chain <run_chain.sh 的沙箱版, 仅 chain 用>
#   old     : 拿改动前提交的 T0 基线直接比新知识库 (先证明没有回退, 再重建; 顺序反了会把回退吸收进新基线)
#   rebuild : 重建 6 个基线 → 跑 13 个变异 (t0_mutation_head.sh)
#   chain   : 重跑台账整链, 逐条比改前改后的标签
set -u; SB=$1; cd "$SB"; T=.work/10_tier_b_repair; B=$T/work/t4/t0_head; O=$T/work/scratch/gates; mkdir -p "$O" $T/work/scratch/t3; PY="python3 -I"
D=knowledge_base/domains
case $2 in
old)
  $PY $T/scripts/fp_match.py --sections $T/work/section_coverage.wc.baseline.jsonl --out $O/fp.jsonl --baseline $B/fp_baseline.head.jsonl --regress-out $O/reg.jsonl | grep -E "^(atoms|BASELINE|  REGRESS|RESULT)"; echo "fp exit=${PIPESTATUS[0]}"
  $PY $T/scripts/t3_recompute.py --downgrade $O/reg.jsonl --out $O/sc.jsonl --baseline $B/section_coverage.wc.head.jsonl | grep -E "^(TB:|BASELINE|  DIFF|RESULT)"; echo "t3 exit=${PIPESTATUS[0]}"
  c() { $PY $T/scripts/table_census.py --pages "$2" --kb "${@:4}" --out $O/c_$1.json --baseline $B/$3 | grep -E "^(PDF tables|BASELINE|  CHANGED|RESULT)"; echo "census $1 exit=${PIPESTATUS[0]}"; }
  c BPCPP ig34:275-284 census_BPCPP.v2.head.json $D/PC/examples.md $D/PP/examples.md $D/PC/assumptions.md
  c MB ig34:248-264 census_mut_MB.v2.head.json $D/MB/assumptions.md $D/MB/examples.md
  c EG ig34:185-193 census_mut_EG.v2.head.json $D/EG/assumptions.md $D/EG/examples.md
  c REL ig34:427-431 census_mut_REL.v2.head.json knowledge_base/chapters/ch08_relationships.md $D/RELREC/examples.md ;;
rebuild)
  bash $T/scripts/t4/t0_mutation_head.sh --make-baseline
  bash $T/scripts/t4/t0_mutation_head.sh > $O/t0_mutation_head.log 2>&1; echo "mutation exit=$?"; sed -n '/^==== MUTATIONS APPLIED/,$p' $O/t0_mutation_head.log ;;
chain)
  bash "$3" $O/chain; cat $O/chain/md5.txt
  $PY - "$T/work/" <<'PY'
import json, subprocess, sys, collections
W = sys.argv[1]; L = lambda t: {json.loads(l)["pdf_atom_id"]: json.loads(l) for l in t.splitlines() if l.strip()}
a = L(subprocess.check_output(["git", "show", "HEAD:" + W + "coverage_ledger.wc.jsonl"]).decode()); b = L(open(W + "coverage_ledger.wc.jsonl", encoding="utf-8").read())
assert a.keys() == b.keys(); dv = [i for i in a if a[i]["verdict"] != b[i]["verdict"]]; dl = [i for i in a if a[i] != b[i]]
print("台账", len(a), "条; 标签变化", len(dv), dv, "; 任何字段变化", len(dl))
for i in dl[:20]:
    x, y = a[i]["matched_by"].get("evidence"), b[i]["matched_by"].get("evidence")
    print("  ", i, a[i]["verdict"], {k: (str(x.get(k))[:140], str(y.get(k))[:140]) for k in set(x) | set(y) if x.get(k) != y.get(k)} if isinstance(x, dict) and isinstance(y, dict) else "")
PY
  ;;
esac

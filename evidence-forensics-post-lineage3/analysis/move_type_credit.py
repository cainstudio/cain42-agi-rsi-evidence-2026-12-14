#!/usr/bin/env python3
"""Per-move-type outcome of every S_INHERIT dev proposal (replayed exactly), vs the final theta.

Question: does the LINEAGE-3 strategy update credit the move types that carry capability
(e.g. T2.kind SINGLE->PAIR->FULL), or does the ops ceiling turn those into "worse" moves so the
context-free theta learns to prefer cheap reorderings?  Dev only; no test split is read.
Run: python3 -I -B move_type_credit.py <lineage3 repo> <out.json>
"""
import json
import random
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(sys.argv[1]).resolve(); OUT = Path(sys.argv[2]).resolve()
sys.argv = [sys.argv[0]]
sys.path.insert(0, str(REPO / "CAIN42_RSI_LINEAGE3_2026-12-15"))
import run_lineage3 as R  # noqa: E402

P, B, V = R.P, R.B, R.V
pol, pats = B.setup()
dev = R.build_table(V.specs_for_split(B.SPLITS["dev"]), pol, pats)
res = json.loads((REPO / "CAIN42_RSI_LINEAGE3_2026-12-15" / "LINEAGE3_RESULTS.json").read_text())
name = lambda mt: f"T{P.TIERS[R.MOVE_TYPES[mt][0]]}.{P.SCHEMA[P.TIERS[R.MOVE_TYPES[mt][0]]][R.MOVE_TYPES[mt][1]][0]}"
stat = defaultdict(lambda: {"n": 0, "improve": 0, "worse": 0, "neutral": 0,
                            "to_infeasible": 0, "succ_up_but_infeasible": 0, "dsucc": []})
orig = R.generation


def gen(parent, theta, tab, rng):
    cands = R.propose(parent, theta, rng)
    ps = R.eval_genome(parent, tab); pk = R.key_of(ps)
    for mt, g in cands:
        if mt is None:
            continue
        s = R.eval_genome(g, tab); k = R.key_of(s); d = stat[name(mt)]
        d["n"] += 1; d["dsucc"].append(s["succ"] - ps["succ"])
        d["improve" if k > pk else "worse" if k < pk else "neutral"] += 1
        if not s["feasible"]:
            d["to_infeasible"] += 1
            if s["succ"] > ps["succ"]:
                d["succ_up_but_infeasible"] += 1


# Collect stats on the exact proposals, then restore the RNG so the frozen generation draws them again:
def gen_exact(parent, theta, tab, rng):
    state = rng.getstate()
    gen(parent, theta, tab, rng)          # consumes rng to compute stats on the exact proposals
    rng.setstate(state)                    # restore so the real generation draws the same proposals
    return orig(parent, theta, tab, rng)


R.generation = gen_exact
mism = 0
for rep in range(R.REPS):
    rng0 = random.Random(f"lineage3|G0|{rep}")
    g0 = R.best_of([R.random_genome(rng0) for _ in range(R.BUDGET)], dev)
    gs, _, _ = R.lineage(g0, dev, random.Random(f"lineage3|S_INHERIT|{rep}"), "INHERIT")
    if [list(g) for g in gs] != [res["raw"][rep]["genomes"][f"S_INHERIT_G{n}"] for n in (1, 2, 3)]:
        mism += 1
finals = [r["theta"]["S_INHERIT"]["final"] for r in res["raw"]]
out = {"replay_mismatches": mism, "move_types": {}}
for mt in range(len(R.MOVE_TYPES)):
    d = stat[name(mt)]
    n = max(d["n"], 1)
    out["move_types"][name(mt)] = {
        "proposals": d["n"], "improve_rate": round(d["improve"] / n, 3),
        "worse_rate": round(d["worse"] / n, 3), "neutral_rate": round(d["neutral"] / n, 3),
        "to_infeasible_rate": round(d["to_infeasible"] / n, 3),
        "success_up_but_infeasible": d["succ_up_but_infeasible"],
        "mean_dsucc": round(st.fmean(d["dsucc"]), 4) if d["dsucc"] else None,
        "max_dsucc": round(max(d["dsucc"]), 4) if d["dsucc"] else None,
        "theta_final_mean": round(st.fmean(f[mt] for f in finals), 3)}
OUT.write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))

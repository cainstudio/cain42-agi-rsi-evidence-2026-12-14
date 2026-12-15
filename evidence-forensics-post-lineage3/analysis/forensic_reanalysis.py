#!/usr/bin/env python3
"""Post-LINEAGE-3 forensic reanalysis (read-only on all evidence).

Imports the frozen, hash-pinned LINEAGE-2/3 code from the published LINEAGE-3 repository by path,
rebuilds the dev / dev2 / val outcome tables, replays the S_INHERIT selection trace (dev-only,
deterministic RNG strings identical to the frozen run) and reads LINEAGE3_RESULTS.json.

Test splits: test_D seeds were revealed in the published results. Any statistic computed on
test_D here is POST-HOC and EXPLORATORY and is labelled as such in the output.

Run:  python3 -I -B forensic_reanalysis.py <path-to-cain42-rsi-lineage3 repo> <out.json>
(-B: no __pycache__ is written into the evidence repository.)
"""
from __future__ import annotations

import itertools
import json
import math
import random
import statistics as st
import sys
import time
from pathlib import Path

REPO = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
L3 = REPO / "CAIN42_RSI_LINEAGE3_2026-12-15"
sys.argv = [sys.argv[0]]                      # run_lineage3 reads --smoke from argv
sys.path.insert(0, str(L3))
import run_lineage3 as R  # noqa: E402  (asserts frozen code hashes on import)

P, B, V = R.P, R.B, R.V
T0 = time.time()
out = {"schema": "cain42.forensics.post_lineage3.v1",
       "status_line": B.STATUS,
       "note": "Read-only reanalysis. test_D statistics are POST-HOC / EXPLORATORY."}


def log(m):
    print(f"[{time.time() - T0:6.1f}s] {m}", flush=True)


pol, pats = B.setup()
specs = {"dev": V.specs_for_split(B.SPLITS["dev"]), "dev2": V.specs_for_split(R.DEV2),
         "val": V.specs_for_split(B.SPLITS["val"])}
res = json.loads((L3 / "LINEAGE3_RESULTS.json").read_text())
specs["test_D"] = V.specs_for_split(res["test_seeds_revealed"]["test_D"])
log("building tables")
tabs = {k: R.build_table(v, pol, pats) for k, v in specs.items()}
log("tables built")

# ------------------------------------------------------------ 1. effective space (behavioural equivalence)
def tier_keys(tab, t):
    return sorted(k for k in tab if k[0] == t)


def sig(tab, t, o):
    ks = tier_keys(tab, t)
    return tuple((bool(tab[k][o]["ok"]), tab[k][o]["ops"]) for k in ks)


def okvec(tab, t, o):
    return tuple(bool(tab[k][o]["ok"]) for k in tier_keys(tab, t))


eff = {}
for t in P.TIERS:
    opts = P.OPTIONS[t]
    ok_classes = {okvec(tabs["dev"], t, o) for o in opts}
    full_classes = {sig(tabs["dev"], t, o) for o in opts}
    ok_classes_all = {tuple(okvec(tabs[s], t, o) for s in ("dev", "dev2", "val")) for o in opts}
    n = len(tier_keys(tabs["dev"], t))
    succ = {o: sum(okvec(tabs["dev"], t, o)) / n for o in opts}
    eff[t] = {"options": len(opts), "distinct_success_vectors_dev": len(ok_classes),
              "distinct_success_vectors_dev_dev2_val": len(ok_classes_all),
              "distinct_success_and_ops_vectors_dev": len(full_classes),
              "tier_success_dev_min": round(min(succ.values()), 4),
              "tier_success_dev_max": round(max(succ.values()), 4),
              "n_tasks_dev": n}
out["1_effective_space"] = {
    "per_tier": eff,
    "nominal_genomes": math.prod(e["options"] for e in eff.values()),
    "behaviourally_distinct_genomes_by_success_dev": math.prod(
        e["distinct_success_vectors_dev"] for e in eff.values()),
    "behaviourally_distinct_genomes_by_success_and_ops_dev": math.prod(
        e["distinct_success_and_ops_vectors_dev"] for e in eff.values())}
log("effective space done")

# ------------------------------------------------------------ 2. separability + exact oracle under ceiling
def tier_stats(tab, t, o):
    ks = tier_keys(tab, t)
    return (sum(tab[k][o]["ok"] for k in ks), st.fmean(tab[k][o]["ops"] for k in ks))


def oracle(tab, ceiling=R.CEILING):
    """Exact best feasible genome: fitness is additive over tiers, ops additive -> enumerate per-tier
    Pareto fronts (max success count, min mean ops) and combine exhaustively."""
    fronts = []
    for t in P.TIERS:
        pts = {}
        for o in P.OPTIONS[t]:
            s, c = tier_stats(tab, t, o)
            if s not in pts or c < pts[s][0]:
                pts[s] = (c, o)
        fr = []
        for s in sorted(pts, reverse=True):
            c, o = pts[s]
            if not fr or c < fr[-1][1]:
                fr.append((s, c, o))
        fronts.append(fr)
    best = None
    for combo in itertools.product(*fronts):
        c = sum(x[1] for x in combo)
        if c > ceiling:
            continue
        s = sum(x[0] for x in combo)
        if best is None or (s, -c) > (best[0], -best[1]):
            best = (s, c, tuple(x[2] for x in combo))
    unconstrained = sum(fr[0][0] for fr in fronts)
    return {"success": round(best[0] / len(tab), 6), "ops": round(best[1], 3), "genome": best[2],
            "unconstrained_success": round(unconstrained / len(tab), 6),
            "front_sizes": [len(f) for f in fronts]}


orc = {s: oracle(tabs[s]) for s in ("dev", "dev2", "val", "test_D")}
dev_orc_g = orc["dev"]["genome"]
out["2_oracle"] = {
    "per_split_oracle": {s: {k: v for k, v in o.items() if k != "genome"} for s, o in orc.items()},
    "dev_oracle_genome": dev_orc_g,
    "dev_oracle_genome_scored": {s: R.eval_genome(dev_orc_g, tabs[s]) for s in tabs},
    "HUMAN_genome": R.HUMAN,
    "HUMAN_scored": {s: R.eval_genome(R.HUMAN, tabs[s]) for s in tabs},
    "note": "fitness = sum of per-tier success counts / N, feasible iff sum of per-tier mean ops <= "
            "280. The objective is additively separable across tiers; the ceiling is the only "
            "coupling. test_D oracle is POST-HOC."}
log("oracle done")

# ------------------------------------------------------------ 3. random-search landscape (exact quantiles by sampling)
rng = random.Random("forensics|landscape")
sample = [R.random_genome(rng) for _ in range(20000)]
fits = sorted((R.eval_genome(g, tabs["dev"])["fit"] for g in sample), reverse=True)
feas = sum(1 for f in fits if f >= 0) / len(fits)
dev_best = orc["dev"]["success"]


def p_within(eps):
    return sum(1 for f in fits if f >= dev_best - eps) / len(fits)


def p_best_of(n, eps):
    p = p_within(eps)
    return 1 - (1 - p) ** n


out["3_random_landscape_dev"] = {
    "samples": len(fits), "feasible_fraction": round(feas, 4),
    "dev_oracle": dev_best,
    "fraction_within": {str(e): round(p_within(e), 5) for e in (0.0, 0.005, 0.01, 0.02, 0.03)},
    "P(best_of_N within 0.01 of oracle)": {str(n): round(p_best_of(n, 0.01), 4)
                                           for n in (12, 36, 48, 96, 192)},
    "P(best_of_N within 0.02 of oracle)": {str(n): round(p_best_of(n, 0.02), 4)
                                           for n in (12, 36, 48, 96, 192)}}
log("landscape done")

# ------------------------------------------------------------ 4. variance decomposition by tier (random genomes, dev)
contrib = {}
for i, t in enumerate(P.TIERS):
    ks = tier_keys(tabs["dev"], t)
    vals = [sum(tabs["dev"][k][g[i]]["ok"] for k in ks) / len(tabs["dev"]) for g in sample[:5000]]
    contrib[t] = {"var": st.pvariance(vals), "mean": st.fmean(vals),
                  "max_possible": max(sum(tabs["dev"][k][o]["ok"] for k in ks) / len(tabs["dev"])
                                      for o in P.OPTIONS[t])}
tot = sum(c["var"] for c in contrib.values())
out["4_tier_variance_share_dev"] = {
    str(t): {"share_of_success_variance": round(c["var"] / tot, 4),
             "mean_contribution": round(c["mean"], 4), "max_contribution": round(c["max_possible"], 4),
             "headroom_from_random_mean": round(c["max_possible"] - c["mean"], 4)}
    for t, c in contrib.items()}
log("variance done")

# ------------------------------------------------------------ 5. dev -> test_D selection validity per option (POST-HOC)
def corr(a, b):
    ma, mb = st.fmean(a), st.fmean(b)
    va = sum((x - ma) ** 2 for x in a); vb = sum((y - mb) ** 2 for y in b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb) if va and vb else float("nan")


sel = {}
for t in P.TIERS:
    d = [tier_stats(tabs["dev"], t, o)[0] / len(tier_keys(tabs["dev"], t)) for o in P.OPTIONS[t]]
    v = [tier_stats(tabs["val"], t, o)[0] / len(tier_keys(tabs["val"], t)) for o in P.OPTIONS[t]]
    x = [tier_stats(tabs["test_D"], t, o)[0] / len(tier_keys(tabs["test_D"], t)) for o in P.OPTIONS[t]]
    sel[str(t)] = {"pearson_dev_val": round(corr(d, v), 3), "pearson_dev_testD_POSTHOC": round(corr(d, x), 3)}
out["5_option_rank_stability"] = sel
log("stability done")

# ------------------------------------------------------------ 6. tier-5 transfer test power
t5 = {}
for s in ("dev", "val", "test_D"):
    ks = tier_keys(tabs[s], 5)
    vals = [sum(tabs[s][k][o]["ok"] for k in ks) / len(ks) for o in P.OPTIONS[5]]
    t5[s] = {"min": round(min(vals), 4), "max": round(max(vals), 4),
             "distinct_values": len(set(round(v, 6) for v in vals))}
out["6_tier5_transfer_power"] = {
    "budget": V.BUDGETS[5], "candidates_per_option": len(P._t5_cands("edges", "G")),
    "tier5_success_range_over_all_14_options": t5,
    "note": "Every tier-5 option enumerates the same 7 statistics within a 12-op budget; options "
            "differ only in first-match tie-breaking. LINEAGE-3 H6 SESOI is 0.02 tier-5 success."}
log("tier5 done")

# ------------------------------------------------------------ 7. replay S_INHERIT trace on dev: plateau + signal in theta updates
trace_stats = {"proposals": 0, "equal_fitness_to_parent": 0, "improving": 0, "worse": 0,
               "duplicate_success_vector_of_parent": 0}
orig_generation = R.generation


def instrumented(parent, theta, tab, rng_):
    best, trace, pkey = orig_generation(parent, theta, tab, rng_)
    if tab is tabs["dev"]:
        for mt, k in trace:
            if mt is None:
                continue
            trace_stats["proposals"] += 1
            if k > pkey:
                trace_stats["improving"] += 1
            elif k == pkey:
                trace_stats["equal_fitness_to_parent"] += 1
            else:
                trace_stats["worse"] += 1
    return best, trace, pkey


R.generation = instrumented
replay_mismatch = 0
for rep in range(R.REPS):
    rng0 = random.Random(f"lineage3|G0|{rep}")
    g0 = R.best_of([R.random_genome(rng0) for _ in range(R.BUDGET)], tabs["dev"])
    gs, _, _ = R.lineage(g0, tabs["dev"], random.Random(f"lineage3|S_INHERIT|{rep}"), "INHERIT")
    rec = res["raw"][rep]["genomes"]
    if list(g0) != rec["G0"] or [list(g) for g in gs] != [rec[f"S_INHERIT_G{n}"] for n in (1, 2, 3)]:
        replay_mismatch += 1
R.generation = orig_generation
p = trace_stats["proposals"]
out["7_strategy_signal"] = {
    "replay_mismatches_vs_published_S_INHERIT": replay_mismatch,
    "proposal_outcomes": trace_stats,
    "fraction_improving": round(trace_stats["improving"] / p, 4),
    "fraction_neutral": round(trace_stats["equal_fitness_to_parent"] / p, 4),
    "fraction_worse": round(trace_stats["worse"] / p, 4)}

# theta consistency across replicates and alignment with headroom
finals = [r["theta"]["S_INHERIT"]["final"] for r in res["raw"]]
mt_tier = [P.TIERS[i] for i, _ in R.MOVE_TYPES]


def spearman(a, b):
    ra = {i: r for r, i in enumerate(sorted(range(len(a)), key=lambda i: a[i]))}
    rb = {i: r for r, i in enumerate(sorted(range(len(b)), key=lambda i: b[i]))}
    return corr([ra[i] for i in range(len(a))], [rb[i] for i in range(len(b))])


nt5 = [i for i, t in enumerate(mt_tier) if t != 5]
pairs = [spearman([finals[a][i] for i in nt5], [finals[b][i] for i in nt5])
         for a in range(len(finals)) for b in range(a + 1, len(finals))]
# null: same statistic for theta vectors whose entries are permuted at random
rngn = random.Random("forensics|null")
null = []
for _ in range(2000):
    a, b = rngn.sample(range(len(finals)), 2)
    x = [finals[a][i] for i in nt5]; y = [finals[b][i] for i in nt5]; rngn.shuffle(y)
    null.append(spearman(x, y))
out["7_strategy_signal"]["theta_final_mean_by_move_type"] = {
    f"T{mt_tier[i]}.{R.P.SCHEMA[mt_tier[i]][j][0]}": round(st.fmean(f[i] for f in finals), 3)
    for i, (_, j) in enumerate(R.MOVE_TYPES)}
out["7_strategy_signal"]["theta_between_replicate_spearman_mean"] = round(st.fmean(pairs), 4)
out["7_strategy_signal"]["theta_between_replicate_spearman_null_mean"] = round(st.fmean(null), 4)
log("trace done")

# ------------------------------------------------------------ 8. matched-compute comparisons from published raw (test_D; these arms were
#                                                                  preregistered, the pairings below are POST-HOC)
def boot(xs, n=10000, seed=7):
    r = random.Random(seed)
    ms = sorted(st.fmean(r.choice(xs) for _ in xs) for _ in range(n))
    return [round(ms[int(0.025 * n)], 4), round(ms[int(0.975 * n) - 1], 4)]


def paired(a, b, split="test_D"):
    d = [r["scores"][split][a]["succ"] - r["scores"][split][b]["succ"] for r in res["raw"]]
    return {"mean": round(st.fmean(d), 4), "ci95": boot(d), "wins": sum(x > 0 for x in d),
            "ties": sum(x == 0 for x in d), "n": len(d)}


cmp = {}
for a, b, why in [("S_INHERIT_G3", "RANDOM_48", "matched 48 evaluations"),
                  ("S_HUMAN_G3", "RANDOM_48", "matched 48 evaluations"),
                  ("NO_INHERIT_G1", "S_INHERIT_G3", "12 evals from HUMAN vs 48 evals inherited"),
                  ("NO_INHERIT_G3", "S_INHERIT_G3", "inheritance ablation (prereg H2 arm pair)"),
                  ("S_INHERIT_G3", "G0", "total lineage gain")]:
    cmp[f"{a} - {b}"] = {"why": why, "test_D_POSTHOC": paired(a, b), "dev": paired(a, b, "dev")}
out["8_matched_compute_POSTHOC"] = cmp
hum = R.eval_genome(R.HUMAN, tabs["dev"])
g0dev = [r["scores"]["dev"]["G0"]["succ"] for r in res["raw"]]
out["8_matched_compute_POSTHOC"]["HUMAN_start_vs_random12_G0_dev"] = {
    "HUMAN_dev": hum, "G0_dev_mean": round(st.fmean(g0dev), 4),
    "G0_dev_below_HUMAN": sum(x < hum["succ"] for x in g0dev), "n": len(g0dev)}

# dev -> test generalisation gap of the selected genomes (winner's curse)
gap = {}
for a in ("G0", "S_INHERIT_G3", "S_HUMAN_G3", "NO_INHERIT_G3", "RANDOM_48", "RANDOM_96", "RANDOM_192"):
    dv = st.fmean(r["scores"]["dev"][a]["succ"] for r in res["raw"])
    vv = st.fmean(r["scores"]["val"][a]["succ"] for r in res["raw"])
    tv = st.fmean(r["scores"]["test_D"][a]["succ"] for r in res["raw"])
    gap[a] = {"dev": round(dv, 4), "val": round(vv, 4), "test_D": round(tv, 4),
              "dev_minus_test_D": round(dv - tv, 4)}
gap["DEV_ORACLE"] = {"dev": orc["dev"]["success"],
                     "val": R.eval_genome(dev_orc_g, tabs["val"])["succ"],
                     "test_D": R.eval_genome(dev_orc_g, tabs["test_D"])["succ"]}
out["9_selection_generalisation"] = gap
out["runtime_seconds"] = round(time.time() - T0, 1)
OUT.write_text(json.dumps(out, indent=1, default=list) + "\n")
log(f"wrote {OUT}")

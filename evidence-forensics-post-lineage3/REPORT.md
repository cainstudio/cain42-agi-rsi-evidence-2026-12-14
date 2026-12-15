# CAIN-42 · Post-LINEAGE-3 forensic failure analysis and next-study design

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0**
Organization: FIRME AI CORPORATION · Execution node: Miami · Report created 2026-12-15T01:46:09Z
Status: **for review. No new experiment was run, and none may start until Miami has ≥ 20 GB verified free space.**

Everything here comes from read-only analysis of the published repositories, the local records and
two small reanalysis scripts (`analysis/`). Those scripts ran in 74 s and 43 MB RAM, wrote ~40 KB, and left the evidence
repositories byte-identical (`git status` clean before and after; `python3 -I -B`, so no bytecode was written).
Statistics marked **POST-HOC** use the already-revealed test_D seeds. They are exploratory and must not be
read as confirmatory.

Every claim below is labelled as one of: **[FACT]** directly observed or computed from frozen code and data · **[STAT]**
a statistical interpretation · **[MECH]** a mechanistic explanation supported by evidence · **[SPEC]** speculation ·
**[OPEN]** an unresolved question.

---

## 0. Executive summary

1. **The bottleneck is the substrate, not the inheritance operator.** [FACT] Every heritable object in
   LINEAGE-1/2/3 chooses an *enumeration order or truncation depth over a fixed, closed candidate list*,
   and every target function in tiers 2, 3 and 5 is already in every candidate list (verified in code).
   The 907,200-genome space has only **4,914 behaviourally distinct genomes** on dev, about 12.3 bits.
   The objective is **additively separable across tiers**, and the op ceiling is the only coupling. Nothing
   in this benchmark can be *discovered* that G0 could not already express. The only things inheritance
   can transmit are a warm start and a saving in evaluations, and that is exactly what LINEAGE-1 measured: about 85% fewer
   evaluations, with no causal quality gain.
2. **Three of the controls could not have detected an effect.** [FACT]
   (a) Tier 5 scores **1.000 for all 14 options on every split**, so the tier-5 transfer endpoints
   (L1-BENCH H7, L2 H7, L3 H6) were identically 0 by construction. The original LINEAGE-1's "withheld family 1.000"
   was also at ceiling.
   (b) The LINEAGE-1-BENCH "ablation" runs the same operator from the same G0. It is the treatment with
   different random draws, so H5 could not fail in the informative direction.
   (c) The LINEAGE-2/3 inheritance ablation restarts from HUMAN_BEST, whose dev success (0.869) is
   higher than the random-12 G0 in **47/48** replicates. "No-inheritance ≥ inheritance" therefore
   partly measures a better starting point, not the value of inheritance.
   None of these defects reverses a verdict, because no arm showed an inheritance effect. But
   **transfer was never actually tested** in any of the three studies.
3. **The LINEAGE-3 strategy learned the wrong lesson, and its representation could not learn the right one.** [MECH]
   Capability-changing moves (T2.kind, T3.kind) succeed only 8–11% of the time, because 13–41% of them break
   the op ceiling. In 32 T2.kind proposals success went up but the genome became infeasible. The θ update therefore **down-weights the moves that carry the most
   headroom** (final θ: T2.kind 0.77, T3.kind 0.70) and up-weights cheap reorderings. Tier 5 has zero
   success variance but absorbed **32% of all proposals** because its categorical parameters have many
   neighbours. A context-free weight per move type cannot express the conditional
   trade ("raise T2.kind only when another tier frees ops"), which is the structure of the problem.
4. **"Random search beats inheritance" needs a correction.** [STAT, POST-HOC] At *matched* compute (48
   evaluations), generational local search beats random-48 by **+1.6 pp [0.4, 2.8]**, and it does so with or
   without the inherited strategy (S_HUMAN +1.5 pp). It loses only to 2×/4× random. The L3 report's
   wording "local generational search is not the efficient way to spend compute" overstates this. The
   correct statement: *hill-climbing helps a little; inheriting the strategy adds nothing.*
5. **The strong baseline was missing.** [FACT/derived] Because fitness is additive, 88 one-tier-at-a-time
   evaluations recover every per-tier table exactly, and an exact knapsack over them gives the dev oracle
   **0.904**. Every lineage arm sits at about 0.845 and random-192 at 0.856. A non-inheriting, structure-aware
   procedure would beat all arms in all three studies. Any future inheritance claim must beat that
   class of baseline, not only random search.
6. **Overfitting and leakage are *not* the explanation.** [FACT] The dev→test_D gap of selected genomes is
   0.4–0.7 pp. Option ranks correlate r ≥ 0.92 between dev and val. The shuffled-label and coincident controls pass.
7. **Highest-value next target: inheritance of *invented, validated library primitives*.** CAIN already
   contains this machinery (OOS-1/4/10, HO-16, PRIM-28…30), but it has never been run under lineage-grade
   controls. The proposed study (working title **LIB-1**, deliberately *not* yet named LINEAGE-4) tests
   whether an inherited invented library beats a compute-matched no-library search, a size-matched random
   library and a memorised-fragment cache. Most importantly, it tests whether inheriting the library raises the
   **next generation's own discovery yield**, which is the endpoint that separates RSI from search
   optimisation. It can fail, and its failure modes are named in advance.

---

## 1. Evidence integrity and provenance (Phase 1)

| check | result |
|---|---|
| L3 repo `MANIFEST.sha256`, `SHA256SUMS.txt` | PASS |
| L2 `SHA256SUMS.txt` | PASS |
| local HEAD = GitHub HEAD, lineage2 | `58d103db…` = `58d103db…` ✅ |
| local HEAD = GitHub HEAD, lineage3 | `4e82a534…` = `4e82a534…` ✅ |
| frozen code identical across local src, L2 repo and L3 repo (`bench_core`, `bench_v1`, `params_v2`, `LINEAGE2_RESULTS.json`) | identical ✅ |
| exact replay of all 48 S_INHERIT dev lineages from frozen code | **0 mismatches** ✅ |

**Provenance findings that need correction:**

- **[FACT] Two different studies both carry the ID "RSI-LINEAGE-1".**
  (i) `CAIN42_RSI_LINEAGE1_2026-12-14`: 96-config space, one bench seed, 23 protected tasks, prereg `069c074f…`,
  outcome **B**. (ii) `CAIN42_RSI_LINEAGE1_BENCH_2026-12-14`: 243-genome space, prereg `5036c1bd…`,
  outcome **C_COMPUTE**. LINEAGE-2 builds on (ii). The study register should rename them unambiguously,
  for example LINEAGE-1a and LINEAGE-1b, without altering any file.
- **[FACT] LINEAGE-1 has no public repository** (the three plausible `cainstudio/*lineage1*` names were not found).
  Its bench *code* is published, hash-identical, inside the L2 and L3 repos. Its *results, report and
  verifier* exist only locally (`/root/cain-work/lineage2/src/CAIN42_RSI_LINEAGE1*`).
- **[FACT] LINEAGE-1a's shuffled-label control scored 0.913, the same as the discovered config.** The report discloses this.
  The leakage control did not discriminate.
- **[FACT]** No Ed25519 signatures exist for L2/L3 (the signing key is on Atlanta). Integrity rests on SHA-256 + RFC-3161.

### 1.1 Unified evidence table

| | LINEAGE-1a (orig.) | LINEAGE-1b (BENCH) | LINEAGE-2 | LINEAGE-3 |
|---|---|---|---|---|
| Question | does a discovered mechanism improve the next discovery? | same, on bench v1 | can a larger parametric space make inheritance causal? | can the *search strategy* be inherited? |
| Hypotheses | H1 cap, H1 cost, H2 ablation, H3 efficiency, H4 successor, H5 withheld | H1–H9 | H1–H9 (2 splits) | H1–H6, H_reg, leakage |
| Design | exhaustive G0 on 96 configs; Hamming-1 G1/G2 from STATIC / HUMAN | 3⁵=243 genomes, G0 random-12, G1/G2 local-12 | 907,200 genomes, same operator, 12 evals/gen | same space; θ over 11 move types, G0–G3 |
| Replicates | 1 (seed 12; seeds 7/11 exploratory) | 12 × 2 lineages | 12 × 2 lineages | 48 |
| Protected sets | 23 protected tasks | test seeds (12) committed | test_L1 + fresh test_C | fresh test_D (24 seeds) + L1 + C |
| Compute | 27,876 ops G0 discovery | 1,584 genome evals, 30 s | 1,872 evals, 66 s | ~110 s, 48 reps |
| Inheritance mechanism | config | genome | genome (parametric) | genome + θ |
| Controls | static, human, random, oracle, ablation, shuffled | G0 stack, RANDOM_36, ablation-from-G0 | ablation-from-HUMAN, knockout, RANDOM_36 | S_HUMAN, S_SHUFFLED, S_ONLY, NO_INHERIT, RANDOM_48/96/192, cold start |
| Main effect | +0.565 vs static | G2−G0 +0.057 [0.029, 0.087] | G2−G0 +0.037 [0.018, 0.057] | S_INHERIT − S_HUMAN **+0.001 [−0.008, 0.010]** |
| Failed hypotheses | H1 cost (2.66×), H4 successor | H1, H2, H5, H7, H8 | H5, H7, H8 | H1–H6 all |
| Successful controls | ablation (−0.174) | H3, H4, H6, H9 | H1–H4, H6, H9 | H_reg, leakage |
| Transfer | "tier 5 = 1.000" (ceiling) | H7 −0.003 (untestable, see §2.6) | H7 ~0 (untestable) | H5 cold −0.003; H6 0.000 (untestable) |
| Verifier | REPRO_COMPARISON 0 errors | 24 rows, 0 mismatches | VERIFY PASS | VERIFY PASS; exact replay re-confirmed here |
| Verdict | B | C_COMPUTE | C_COMPUTE | NO_EFFECT |
| Known limitations | n=1, shuffled control non-discriminating | ablation ≡ treatment | ablation start confounded | θ context-free; credit assignment confounded by ceiling |

**Replicated across studies [FACT]:** (1) a positive *search* gain over G0 (1b, 2; and L3 G3−G0 +4.1 pp [3.2, 4.9]);
(2) no causal effect of inheritance (1b, 2, 3); (3) no compounding beyond what restarting achieves (1a, 1b, 2, 3);
(4) inheritance saves evaluations (1a, 1b); (5) the leakage controls pass (1b, 2, 3).
**Single-study only:** compounding G2>G1 in 10/12 (L2, explained by the larger space); the cost failure (1a).

---

## 2. Forensic findings by candidate failure mechanism (Phase 2)

Numbers come from `analysis/forensic_reanalysis_results.json` and `analysis/move_type_credit_results.json` (dev unless marked).

### 2.A Representation failure: **supported, primary**
- [FACT] Each heritable object (mechanism ID, parametric genome, θ) only reorders or truncates frozen candidate lists.
  T2 FULL contains every T2 target, T3 D2 contains every T3 target, and every T5 option enumerates all 7 statistics inside its 12-op budget.
- [FACT] Effective space: tier-wise distinct success vectors 13 / 6 / 7 / 9 / **1** → **4,914** genomes (nominal 907,200).
  Unconstrained dev ceiling 0.947. Op-constrained oracle 0.904.
- [MECH] The representation cannot express a capability G0 lacks. A later generation can only re-find
  a point in the same small table. Inheritance can therefore transmit *location*, never *capability*.

### 2.B Causal inheritance failure: **supported; partly confounded**
- [FACT] L1b ablation ≡ treatment (`run_lineage1.py:139–141`). [FACT] L2/L3 ablation starts from HUMAN
  (dev success 0.869, infeasible at 323.6 ops), which beats random-12 G0 in 47/48 replicates.
- [STAT, POST-HOC] NO_INHERIT_G1 (12 evaluations from HUMAN) ≥ S_INHERIT_G3 (48 evaluations): +0.4 pp [−0.6, 1.4].
  The inherited information is *redundant with the human prior*, not shown to be harmful.
- [OPEN] A correct ablation (restart from a fresh random-12 G0 of matched quality) was never run. On this
  substrate it would test only the warm-start value, which L1b H3 already measured.

### 2.C Search-space failure: **supported**
- [FACT] Expanding 243 → 907,200 (L2) multiplied the nominal space by 3,733 but left it closed. It produced compounding
  (G2>G1 10/12) without causality. This is direct evidence that *widening* a closed space does not create inheritance value.
- [FACT] Tier variance shares (random genomes): T1 33%, T2 35%, T3 27%, T4 5%, **T5 0%**.
  Five of the 11 move types (T4 ×3, T5 ×2) act on tiers carrying ≤ 5% of the signal; T4.refuse is 91% neutral.
- [MECH] The system has no operator that adds a primitive, and no signal that its space is insufficient.
  "Search-space insufficiency" cannot be represented internally.

### 2.D Random-search competition: **reinterpreted**
- [STAT, POST-HOC] At matched 48 evaluations: S_INHERIT_G3 − RANDOM_48 **+1.62 pp [0.44, 2.75]** (33/48 wins);
  S_HUMAN_G3 − RANDOM_48 +1.51 pp. Local search is more sample-efficient than random. Inheriting θ adds nothing.
- [FACT] H4 required beating **2×** random by **2 pp**. A matched-compute advantage of about 1.6 pp could not reach that bar.
  This is a design choice, not a defect, but it means H4 asked "is it 2× more efficient?", not "is it more efficient?".
- [FACT] Near-optimal genomes are rare: only 0.03% of random genomes are within 2 pp of the dev oracle, and P(best-of-192
  within 2 pp) = 5.6%. The remaining headroom (≈5 pp) needs *coordinated cross-tier op trades*, which neither
  random sampling nor single-step moves deliver.
- [FACT/derived] An 88-evaluation separability-exploiting procedure reaches the exact dev oracle (0.904;
  test_D 0.894 POST-HOC, though at 287 ops > 280 on that split, so feasibility is not stable across splits).
  This was the strongest baseline, and it was absent.

### 2.E Benchmark and objective limitations: **supported**
- [FACT] No task family requires a primitive outside the base vocabulary. No compositional depth > 2. No
  opportunity for invention. The tier-5 ceiling is saturated.
- [FACT] Ceiling and feasibility couple all tiers through one scalar budget. As a result, capability-adding moves are scored as
  failures (2.6 below).
- [MECH] A mechanism can improve this benchmark without any gain in problem-solving ability. Re-ordering
  enumerations to save ops is exactly that.
- [FACT] Overfitting is *not* present: dev−test_D gap 0.4–0.7 pp; dev–val option-rank r = 0.92–0.99.

### 2.F Generational transfer failure: **mostly untested**
- [FACT] Tier-5 transfer: all 14 options = 1.000 on dev, val and test_D. The minimum detectable effect is > the maximum possible
  effect (0). **H7 (L1b, L2) and H6 (L3) carried no information.**
- [FACT] Cold-start (L3 H5) is the only real transfer test: −0.34 pp [−1.1, 0.4]. θ carries weak cross-replicate
  structure (mean Spearman 0.096 vs null 0.005), consistent with a small, context-dependent and non-portable signal.
- [MECH] What θ learns depends on the parent's op slack (a context variable that θ does not observe). The learned weights are
  therefore tied to the specific initial conditions and do not transfer.

### 2.6 Strategy credit assignment (LINEAGE-3), per move type, replayed exactly (0 mismatches)

| move type | proposals | improve | → infeasible | success↑ but infeasible | final θ |
|---|---:|---:|---:|---:|---:|
| T1.order | 134 | 0.43 | 0.10 | 2 | 1.33 |
| T1.depth | 114 | 0.16 | 0.33 | 36 | 0.86 |
| **T2.kind** | 84 | **0.08** | **0.41** | **32** | **0.77** |
| T2.perm | 151 | 0.32 | 0.23 | 0 | 1.12 |
| **T3.kind** | 128 | **0.11** | 0.13 | 16 | **0.70** |
| T3.perm | 161 | 0.33 | 0.05 | 7 | 1.20 |
| T4.order | 139 | 0.45 | 0.07 | 2 | 1.42 |
| T4.depth | 98 | 0.16 | 0.42 | 17 | 0.84 |
| T4.refuse | 63 | 0.00 | 0.03 | 1 | 0.73 |
| T5.first | **439** | 0.49* | 0.01 | 1 | 1.02 (frozen) |
| T5.tail | 73 | 0.45* | 0.01 | 1 | 1.02 (frozen) |

\*Tier-5 "improvements" are op reductions only (tier-5 success is constant at 1.000).

---

## 3. Ranked causal explanations (Phase 3)

| rank | hypothesis | supporting evidence | contradicting evidence | would be falsified by | smallest distinguishing experiment |
|---|---|---|---|---|---|
| 1 | **Closed substrate:** heritable objects cannot carry new capability | closure verified in code; 4,914 classes; inheritance = evaluations saved (L1 H3); widening the space (L2) gave no causality | L2 compounding (but explained by space size) | any inherited genome or θ reaching a score unattainable by G0-level exhaustive search | none needed on v1; it is a property of the code. Test the converse in LIB-1 (an open substrate) |
| 2 | **Separable knapsack:** the problem is solved better by structure-aware search than by any lineage | additivity; 88-evaluation exact oracle 0.904 > all arms | none found | a lineage arm ≥ the structure-aware baseline at matched evaluations | run the 88-evaluation baseline on dev2 → val (≈1 min, dev-only) |
| 3 | **Ceiling-confounded credit:** θ punishes capability moves | §2.6: kind moves 8–11% improve, up to 41% infeasible; θ down-weights them | T1.order and T4.order are also up-weighted, and those carry real headroom | a context-conditioned θ (on op slack) showing no gain either | dev-only replay with θ conditioned on slack bins vs flat θ; 48 replicates, ~2 min |
| 4 | **Uninformative transfer controls** | tier-5 = 1.000 for all options; L1b ablation ≡ treatment; HUMAN start dominates | — | (a factual defect, not falsifiable) | the preflight power check (§6, item 1) |
| 5 | **Non-adaptive strategy representation** | θ consistency weak (ρ 0.096); S_SHUFFLED ≈ S_INHERIT (+0.6 pp, n.s.) | θ is non-random (ρ > null) | — | subsumed by 3 |
| — | Overfitting / leakage (rejected) | — | dev−test gap < 1 pp; rank r ≥ 0.92; controls pass | — | — |
| — | Global ceiling effect (rejected as the main cause) | tier-5 ceiling | ≈5 pp headroom to the dev oracle remained | — | — |

**Interactions [MECH]:** genome × strategy: θ's value is conditional on the genome's op slack, so inheriting θ
without context destroys its meaning. Strategy × compute: at 12 evaluations per generation the update sees about 1 proposal per move type,
so the noise is about the size of the signal. Primitive library × depth: depth is capped at 2 by the bench, so library value is 0 by
construction. Discovery × evaluation: evaluation is exact and leak-free, so the evaluation method is not the problem.
Space size × generalisation: larger closed spaces add compounding but not transfer. Inheritance × cold start:
the only true transfer test was null, and with a context-free θ it would be expected to be null.

**[OPEN]** Whether a *context-conditioned* strategy would show an effect on v1 (rank 3). Low priority: even a positive
result would be bounded by the 0.904 oracle that 88 evaluations already reach.

---

## 4. What CAIN should inherit next (Phase 4)

Scores are 1–5 (5 = best). Ranked by scientific value for the RSI question, not by name.

| rank | target | importance | feasibility | architecture change | compute | storage | bench needs | main risk | falsifiable prediction |
|---|---|---|---|---|---|---|---|---|---|
| **1** | **Invented primitives + compositional library (dirs 1+2)** | 5 | 4: OOS-1/4/10 code exists | library record + promotion + validation gate as a lineage harness | ≤ 2 CPU-h | < 50 MB | latent-reuse families, depth ≥ 3, unseen motifs | the bench is built so libraries win by construction | inherited library beats a matched random library and compute-matched no-library by ≥ 5 pp |
| **2** | **Discovery capability (dir 3)**: does an inherited library raise *next-generation* invention yield? | 5 | 3: depends on rank 1 | measure validated promotions per op, per generation | included in LIB-1 | — | as above | yield rises only because tasks get easier | G(n+1) yield with an inherited library ≥ 1.25× a fresh lineage's yield |
| 3 | Negative knowledge (dir 7) | 3 | 5 | rejected-candidate record | small | KB | same | is efficiency only, not capability | ≥ 30% fewer evaluations to reach the same dev solve rate |
| 4 | Evaluation capability (dir 4) | 4 | 3 | an inheritable validation gate (false-promotion filter) | small | KB | needs adversarial false motifs | false discoveries are rare at present | the false-promotion rate falls with no loss in true promotions |
| 5 | Causal knowledge (dir 6) | 4 | 2 | knockout-annotated library entries | medium | KB | needs rank 1 first | the annotations are unused | entries with causal annotations get chosen first |
| 6 | Resource-aware discovery (dir 8) | 2 | 4 | (essentially what L1–L3 did) | small | — | — | already falsified on v1 | — |
| 7 | Representation invention (dir 5) | 5 | 1 | new type system / DSL growth | high | — | open-ended | unbounded scope; no clean control | defer |
| 8 | Search strategy (L3 form) | 1 | 5 | — | — | — | — | falsified on v1 | context-conditioned variant only, secondary |

**Selected:** ranks 1+2 in a single study, with rank 3 as a cheap secondary arm.

---

## 5. Proposed next study: **LIB-1** (draft protocol, not frozen) (Phase 5)

**Question.** When a generation invents library primitives by compressing its own solved programs and
passes them on, does the successor (a) solve tasks it otherwise could not at matched compute, *because of
those specific inventions*, and (b) invent useful new primitives faster than a lineage without that inheritance?

**Substrate.** Reuse, hash-pinned and imported by path without editing: the OOS-1 typed DSL `list[int] → int` and its sound
enumerator (`oos1_open_synth.py`), and the promotion logic of `oos4_primitive_promotion.py` and
`oos10_iterated_promotion.py`. That line produced library results, but *without* lineage-grade controls: OOS-4/10 have
no random-library or compute-matched arm, few seeds, and hand-chosen motifs.

**New benchmark (justified independently of any result, frozen before any evaluation).**
- Latent motifs are **sampled** from a declared grammar of 2–3-stage unary chains by a committed seed. They are not
  hand-picked, which removes the "motif chosen because promotion finds it" bias.
- Families are stratified by depth (2, 3, 4, 6). Deeper families compose motifs that appear as sub-programs of shallower ones.
- Splits: dev (generations' working tasks), dev2 (validation gate only), dev3 (cold start), and test seeds
  **committed by SHA-256 before the run**. In addition: an **unseen-motif** family and a **structurally distinct** family
  (e.g. pairwise/windowed list programs) that are never used for development.
- Manipulation checks (preregistered, dev only): M1, the no-library enumerator at budget *B* solves ≤ 20% of depth ≥ 4
  dev tasks; M2, with 50× budget it solves ≥ 95% (the tasks are solvable, so there is no impossible ceiling);
  M3, every transfer endpoint has non-zero between-arm variance on dev. M3 is the gate that would have caught the tier-5 defect.

**Arms** (each lineage replicate: G0 … G3; each generation gets a fresh dev batch of increasing depth)

| code | arm | purpose |
|---|---|---|
| A | BASE: OOS-1 sound enumerator, no library, budget *B* | human-designed baseline |
| A′ | BASE_STRONG: bottom-up enumerator with observational-equivalence pruning, budget *B* | strongest non-inheriting search (the lesson of §2.D) |
| G | BASE_MATCHED: A′ with budget *B* + the per-task share of all invention compute | compute-matched |
| E | **LIB_INHERIT**: library promoted from G(n)'s solved dev programs, validated on dev2, inherited cumulatively; failures recorded | treatment |
| G″ | LIB_RANDOM: same size and same definition-length distribution, random well-typed sub-programs | specificity |
| F | FRAGMENT_CACHE: inherits whole solved programs as templates (no abstraction) | abstraction vs memorisation |
| H1 | INVENT_OFF: inherits the G1 library, invention disabled in G2/G3 | artifact vs ongoing discovery |
| H2 | FRESH_LINEAGE: same generations, empty inheritance at every generation (invention on) | discovery-yield ablation |
| N | NEG_ONLY (secondary): inherits only the rejected-candidate list | negative-knowledge efficiency |

Excluded with reasons: **B** (bench-v1 CAIN mechanisms do not apply to the new task types; A/A′ take its role),
**C** and **D** (mechanism-selection and strategy inheritance were already falsified on v1. Porting them adds hyper-parameters, not information).

**Preregistered hypotheses (draft; thresholds to be fixed from dev-only pilot SD before freezing)**

| id | statement | test |
|---|---|---|
| H1 | test solve, depth ≥ 3: E_G3 − G_G3 ≥ 0.05 | paired sign-flip permutation, Holm, α = 0.01 |
| H2 | E_G3 − LIB_RANDOM_G3 ≥ 0.05 | same family |
| H3 | E_G3 − FRAGMENT_G3 ≥ 0.03 on held-out *recombinations* | same family |
| H4 | **second order:** validated promotions per 10⁶ ops in G2–G3: E ≥ 1.25 × FRESH_LINEAGE | same family |
| H5 | knockout of the most-used inherited primitive removes ≥ 50% of its users' gain and moves the other tasks by ≤ 1 pp | permutation |
| H6 | cold start: library frozen from dev lineages, used on dev3 → test: ≥ 0.03 over G | permutation |
| H7 | unseen-motif family: E ≥ G − 0.01 (non-inferiority / no regression) | one-sided CI |
| H8 | structurally distinct family: reported; **predicted null** | descriptive |
| H_reg | val solve drops > 1 pp between generations in ≤ 25% of replicates | count |
| leak | shuffled-label promotion yields no validated primitive; test seeds unread before freezing | audit |

**Decision order:** NO_EFFECT (¬H1) → COMPUTE_OR_NONSPECIFIC (¬H2) → MEMORISATION (¬H3) →
FIRST_ORDER_LIBRARY (H1–H3, H5; ¬H4) → SECOND_ORDER_DISCOVERY (H1–H6, H_reg, leak).
**Central prediction:** H1–H3 pass. **Genuinely uncertain:** H4. **Risk stated in advance [SPEC]:** latent-reuse
task distributions favour library learning. A pass therefore supports "inheritance helps where structure recurs",
not general RSI. A FIRST_ORDER_LIBRARY result is entirely possible and would be reported as such.

**Statistics.** Unit = lineage replicate. 48 replicates, with n confirmed from the dev-only pilot SD to give power ≥ 0.9 at
the SESOI with α = 0.01 after Holm. Bootstrap 95% CIs, 10,000 resamples. Single run; no interim looks; RFC-3161 timestamp of the
prereg and code hashes before any test seed is read. The pilot runs on dev and dev2 only, and its numbers are disclosed in the prereg.

---

## 6. Engineering plan: minimum necessary changes (Phase 6)

All of these are **new files**. Nothing frozen is edited. Work happens on a separate working copy, created only once storage allows.

| # | file (new) | current limitation → change | expected behaviour | regression tests | cost | rollback | independent verification |
|---|---|---|---|---|---|---|---|
| 1 | `harness/preflight_power.py` | transfer endpoints could be structurally null → refuse to freeze if any endpoint's between-arm range on dev is < its SESOI; refuse an ablation whose start differs in quality from the treatment start | blocks the tier-5 / L1b-ablation / HUMAN-start defects | reproduces "FAIL" on the frozen L1b/L2/L3 configs; PASS on a synthetic positive control | seconds, KB | delete the file | run against L3 frozen code; expected to flag H6 |
| 2 | `harness/baselines.py` | strongest baseline missing → structure-aware baseline (separable coordinate + exact combine on v1; obs-equivalence enumerator on LIB-1) | always present in the arm table | v1: reproduces dev oracle 0.904 exactly | ~1 min | delete | compare with `forensic_reanalysis.py` oracle |
| 3 | `lib1/library_record.py` | inheritance passes only a genome → typed record (§7) with validation, provenance, failures | serialisable, hash-addressed, < 100 KB per generation | round-trip; hash stability; rejects ill-typed entries | KB | delete | schema check in the verifier |
| 4 | `lib1/promote.py` (wraps `oos4`/`oos10` logic by import) | promotion untested under controls → compression promotion + dev2 validation gate + rejection log | promotes only entries that raise dev2 solve | re-derives OOS-4 published promotions on its own dev tasks | ≤ 10 min | delete | replay in the verifier |
| 5 | `lib1/taskgen.py` | hand-picked motifs → seeded motif sampler, depth strata, unseen and distinct families | deterministic from (seed, family) | hash of the frozen task specs; M1–M3 checks | seconds | delete | spec hashes in the prereg |
| 6 | `lib1/run_lib1.py`, `prereg_lib1.py`, `verify_lib1_offline.py` | — | single run, stdlib only, < 300 MB RAM | `--smoke` (dev only) equals the replay | ≤ 2 CPU-h | delete | offline verifier; external replay kit |

Previous versions stay intact: frozen modules are imported by path with hash assertions, the same pattern `run_lineage3.py` already uses.

---

## 7. Generational research record (Phase 7)

Each generation writes `GEN_RECORD.json` (≤ 100 KB), and the successor must *test* it before using it:

```
primitives[]        {id, definition (DSL expr), type, parents[], provenance {gen, replicate, source task hashes},
                     validation {dev2 Δsolve, n, CI}, usage, cost_ops, status: active|rejected|deprecated, reason}
failed_primitives[] {candidate, reason, evidence}                 # negative knowledge
composition_rules[] {pattern, observed support, validation}
discovery_procedure {promotion params, code sha256}
evaluation_procedure{gate params, false-promotion audit}
causal_notes[]      {claim, knockout evidence, status: verified|unverified}
limitations[], transfer_conditions[], resources {ops, wall, RSS, bytes}, reproducibility {seed commitments, code hashes}
```

Successor protocol: re-validate every inherited entry on its own dev2 → keep, reject or deprecate → invent →
attempt combinations of the surviving entries → record. Rejections are inherited as negative knowledge.

---

## 8. Storage and compute budget (Phase 8)

| item | now | requirement |
|---|---|---|
| Miami free (verified `df -h /`) | **5.5 GB** (75 GB disk, 93% used) | ≥ 20 GB absolute, 25 GB target |
| **additional verified storage needed** | | **≥ 14.5 GB (minimum) · ≥ 19.5 GB (target)** |
| LIB-1 projected footprint | | working copy ~5 MB code + results ≤ 200 MB + logs; **< 0.5 GB total** |
| LIB-1 compute | | ≤ 2 CPU-h on 2 cores, < 300 MB RAM, 0 model calls, 0 network |
| this forensic pass | used | ~40 KB written; ~2.5 min CPU total; 43 MB peak RAM |

The experiment's own footprint is small. **The blocker is the standing 20 GB rule, not LIB-1's own size.** Large items visible on
the root filesystem that are *evidence or backups and were not touched*: `/root/node3-divergent-2026-11-15.tar.gz` (2.6 GB),
`/root/cain-work` (1.3 GB). Freeing space by deleting them is prohibited. Space should come from added verified volume capacity.
Los Angeles was not accessed.

---

## 9. Reproducibility and verification plan
1. Re-run this forensic analysis: `python3 -I -B analysis/forensic_reanalysis.py <L3 repo> out.json` and
   `python3 -I -B analysis/move_type_credit.py <L3 repo> out.json` (stdlib only, ~2 min). Both assert the frozen code hashes on import.
2. LIB-1: prereg + code hashes are RFC-3161 timestamped before any test seed is read. The offline verifier rebuilds every table, re-scores every
   arm and recomputes all statistics and the outcome. A replay kit is published. An external replication counts only from unaffiliated parties.
3. Register correction: disambiguate the two LINEAGE-1 studies and publish LINEAGE-1a/1b results (currently local only).

## 10. Roadmap
1. **Now (no storage needed):** review this report; correct the study register; optionally publish a short erratum note on
   the L3 matched-compute wording and the untestable tier-5 endpoints. *Publishing is outward-facing and needs explicit approval.*
2. **After ≥ 20 GB is verified:** build harness items 1–2 and check them against the frozen L1b/L2/L3 code (dev only). Then build LIB-1, run
   the dev-only pilot, set n, freeze and timestamp, and present for review before the single confirmatory run.
3. **If LIB-1 = FIRST_ORDER_LIBRARY:** study evaluation-capability inheritance (gates that reject false promotions) as the route to H4.
   **If SECOND_ORDER_DISCOVERY:** seek external replication *before* any further claims, then causal-knowledge inheritance.
   **If NO_EFFECT / NONSPECIFIC:** the open-substrate hypothesis (rank 1) is weakened. Report it, and examine representation invention.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. Independent external replications: 0.**

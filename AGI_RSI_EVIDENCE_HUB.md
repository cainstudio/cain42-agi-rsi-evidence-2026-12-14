# CAIN-42 AGI–RSI Superorganism Evidence Hub

**Mandatory status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0

This is the central GitHub entry point for CAIN-42 AGI–RSI superorganism evidence. It links the consolidated research record, the audit snapshot, verification/replication kits, negative results, and the current qualification package. The word “superorganism” names the research program and goal; it is not a demonstrated AGI classification.

<!-- PINNED-EVIDENCE:BEGIN -->
## 📌 Pinned: newest CAIN-42 AGI–RSI superorganism evidence (16 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0**

| Study | What it found | Commit |
|---|---|---|
| **[MERT-2: working backwards through two-input operations](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi)** | Reports 7 of 10 planned tests supported. Its new step beat V13 on logic circuits (+12.8 points) and on a new arithmetic domain (+9.3), with fewer operations. **Caution:** the text and grid gains over "equal-ledger" search (+37.0, +15.0) use a baseline with duplicate removal switched off, the weakness found in the V13 audit. Reported by its own authors; not yet audited. | [`c05eb42`](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi/tree/c05eb42c913139d547ba1d00f4b3af91d236cee2) |
| **[HIERCOMP-1: layered composition](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study)** | Reports 2 of 10 planned tests supported: +22.0 points on Boolean circuits over a baseline that does remove duplicates. **Extra improvement rounds added nothing**, and transfer to two other domains got worse (-9.0, -4.4). Reported by its own authors; not yet audited. | [`6a0481f`](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study/tree/6a0481f832084af1dd938244137eeb03c1c16698) |
| **[Learning on the job (development log)](https://github.com/cainstudio/cain42-learning-on-the-job-devlog)** | **Not confirmed: one or two seeds per setting.** Learning which operations to try first, from its own finished work, solved more tasks in all six settings. The recursive loop did not clearly help. Evolving the learning rule itself (META-1) showed no useful room above the human-set rule. | [`1f51e2c`](https://github.com/cainstudio/cain42-learning-on-the-job-devlog/tree/1f51e2ca66b2fb42e5b235533bafd74c1084a21a) |
| **[V14: can it judge its own answers?](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment)** | **Early development result: no improvement.** Voting among programs that fit the examples did no better than taking the cheapest one. | [`d02165b`](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment/tree/d02165b85cc81738b2757a9e1d03871fc408a185) |
| **[V13: discovery and transfer](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer)** | 6 of 10 planned tests supported, including transfer to a new grid domain (+12.5 points over its equal-budget baseline). **Caution:** on text tasks, the starting engine with only duplicate removal switched on scored 71.3%, level with the "improved discovery" version (71.1%). A second round of improvement added nothing (-0.4 points). | [`eee366c`](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer/tree/eee366c47666021ece27d2cb41dc7fd4a20f13c2) |
| **[V13 audit: fair baselines](https://github.com/cainstudio/cain42-v13-fair-baseline-audit)** | Rerun on fresh seeds against a baseline that also removes duplicates. **Text gains not supported.** The grid gain held under V13's budget rule (+8.8 points) but **not at equal total operations** (-6.9, interval -14.8 to +1.0; exploratory). Learning did make each search cheaper, but did not repay its own cost on these tests. Internal check, not an external replication. | [`95d75af`](https://github.com/cainstudio/cain42-v13-fair-baseline-audit/tree/95d75af94bf165b31ccba802376c7f435ff6c865) |
| **[V12: do self-improvements compound?](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study)** | **Running, no results yet.** The plan, code and 15,000 sealed test tasks were published and timestamped before any result. | [`3da4cc8`](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study/tree/3da4cc8759fb7ead092d5fd03e460ffa213e140e) |
| **[SEQREC-1: does repeated self-training compound?](https://github.com/cainstudio/cain42-seqrec-1-self-training)** | **Running, no results yet.** Tests this at fixed compute on OEIS number sequences. Plan, code and data were published before the sealed runs. | [`b848414`](https://github.com/cainstudio/cain42-seqrec-1-self-training/tree/b84841400e75325fd41f061808047a95de86e760) |
| **[V11 unseen test and CAIN-42 MAX](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test)** | Solved 195 of 217 outsider-written tasks; the previous engine solved 188. **Gain not supported** (0 of 3 planned tests), at about 1/34 of the CPU time. | [`060fc78`](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test/tree/060fc78ea425c68473a560d32f2604beb3844036) |
| **[ASCENT-1: does discovery compound?](https://github.com/cainstudio/cain42-ascent-1-frozen-study)** | **No meaningful gain** from extra feedback rounds. What the guide learned did help (+3.8 points at the larger budget). | [`3b09b10`](https://github.com/cainstudio/cain42-ascent-1-frozen-study/tree/3b09b1064665883a15033edda5622bf4aedb9437) |
| **[V10: equal-time test](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study)** | Search clues made the engine **worse** once their time was counted. | [`b37c0b7`](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study/tree/b37c0b73eda359b5b8b89ee6157f4aadc26c00f7) |
| **[V9: clue selection](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution)** | Beat its predecessor by 9.0 points, but the [control study](https://github.com/cainstudio/cain42-v9-control-study) showed **random clues did about as well**. | [`4eed6bf`](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution/tree/4eed6bf6c15febcd7add775a7b6d315e548e7d00) |
| **[V8: self-taught search guide](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution)** | +4.2 points on our own synthetic tasks. **No transfer** to outsider tasks, and improving the improver did not help. | [`8b45913`](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution/tree/8b45913edc0bbac47f8aa931ae94c5808173cc4a) |

All of these are internal studies. Compounding self-improvement has not been established; V12 and SEQREC-1 are the current tests of it.
<!-- PINNED-EVIDENCE:END -->

## Start here

| Surface | What it is | Link |
|---|---|---|
| **CAIN-42 MERT-2 — Binary-Inverse Meet-in-the-Middle & 4-Domain Transfer (16 Dec 2026)** | Frozen 20-seed 4-domain study (`30,600` evals, seeds `201..220`, commit `c05eb42`, advancing from V13 `eee366c`). **7/10 preregistered primary hypotheses SUPPORTED**: conquered V13 H1 CPU cap on `StrEditDSL` (`+36.97pp` vs equal-ledger plain at `0.984×` ops / `1.002×` CPU, `20+/0-`, Holm `p=0.00002`; `+11.33pp` vs `HAND`); autonomous binary cancellative inverses (`XOR↔XOR`, `add↔sub`) beat frozen V13 by **`+12.84pp`** on `LogicCircDSL` (`20.5%` vs `7.6%`, `20+/0-`, `0.473×` ops, `0.515×` CPU; `+14.77pp` vs `HAND` at `0.433×` ops) and **`+9.32pp`** on brand-new blind `ModArithDSL` (`54.2%` vs `44.9%`, `17+/2-`, `0.853×` ops, `0.697×` CPU; `+17.50pp` vs `HAND` at `0.985×` ops); blind `Grid2DDSL` `+15.01pp` vs equal-ledger (`20+/0-`). **3/10 NOT SUPPORTED**: H5 Meta-Evaluator overfitting transfer null (`−0.23pp`), H6 G5 meta-scheduler null on `LogicCircDSL` (`+0.34pp`; regressed on `StrEditDSL`/`ModArithDSL`), H8 `Grid2DDSL` vs V13 null (`−0.11pp`, non-cancellative `xor_nz` rightly rejected). `8/8` offline verify, `28/28` adversarial, `8/8` tamper. Internal (`0` external replications) | [cain42-mert2-targetpool-meta-rsi](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi) |
| **Superorganism V13 — Algebraic Discovery, Improved Search & Zero-Shot Transfer (16 Dec 2026, latest)** | Frozen 20-seed 3-domain G0→G6 study (`27,004` evals, commit `eee366c`). **6/10 preregistered primary hypotheses SUPPORTED**: improved discovery beat naive flat libraries (`+15.77pp`, Holm `p=0.00008`, `0.893×` ops, `0.879×` CPU), frozen human baseline (`+9.65pp`, `p=0.00031`), and equal-ledger plain search (`+19.77pp`, `20+/0-`); zero-shot transfer to unseen 2D spatial grids (`Grid2DDSL`) autonomously rediscovered Dihedral D4 inverses and beat equal-ledger plain (`+12.50pp`, `20+/0-`) & random (`+15.00pp`, `20+/0-`). **4/10 NOT SUPPORTED**: H1 missed `1.05×` CPU cap (`1.080×` at `0.998×` ops), H6 Round-2 compounding null (`−0.37pp`), H9 `LogicCircDSL` below 5pp bar (`+3.75pp`, `p=0.00146`), H10 Meta-Evaluator transfer null (`+0.00pp`). `8/8` offline verify, `26/26` adversarial, `8/8` tamper. Internal (`0` external replications) | [cain42-superorganism-v13-meta-eval-transfer](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer) |
| **V11 unseen test and CAIN-42 MAX (15 Dec 2026)** | New engine solved 195 of 217 outsider-written tasks it was not built on; the previous engine solved 188. The planned gain was **not supported** (+3.2 points, interval -1.4 to +9.8), though V11 used about 1/34 of the CPU time. Designed by an AI agent, not evolved by CAIN-42. Includes CAIN-42 MAX: 148 of 250 practice tasks at full compute, and more feedback rounds did not help. Internal | [cain42-superorganism-v11-unseen-test](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test) |
| **Superorganism V10 (15 Dec 2026)** | With clue scoring counted as time, **search clues made the engine worse**: at about 60 ms per task, best-first search with no clues solved 83.1% and V9's selected clues 74.0% (fresh synthetic tasks). More search beats clues here. Internal development evidence | [cain42-superorganism-v10-equal-time-study](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study) |
| **Superorganism V9 (15 Dec 2026)** | V9 beat G3, the engine it builds on, by 9.0 points (14,080 evaluations, 4 small synthetic languages), and the gain replicated on fresh seeds. **Clue selection does not explain it**: random clues did about as well, and G3 with 2.5x the budget solved far more (69.1% against 54.8%). The two-stage gate did not help. Builds on the [V8 best-first branch](https://github.com/cainstudio/cain42-superorganism-v8-rep-bestfirst-evolution). Internal development evidence | [cain42-superorganism-v9-clue-invention-evolution](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution) |
| **V9 control study (15 Dec 2026)** | Frozen controls for V9 on 20 fresh seed batches: random clues, no clues, V8's human clues and a larger budget. Internal, not an external replication | [cain42-v9-control-study](https://github.com/cainstudio/cain42-v9-control-study) |
| **Superorganism V8, release 2 (15 Dec 2026)** | Self-taught search guide beat the strongest handwritten baseline by +0.042 [0.030, 0.055] at an equal operation budget on 3 synthetic domains (4 of 4 preregistered tests). One long self-improvement run gave no significant gain (+0.009). Final results: improving the improver did not help (−0.002), and the gain did not carry over to tasks written outside the project. Internal development evidence | [cain42-superorganism-v8-autonomous-scientific-evolution](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution) |
| **Audit of V6 and V7 (15 Dec 2026)** | Correction: V7 passed 4 of 18 primary tests, not 9 ([notice](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution/blob/main/CORRECTION_2026-12-15.md)). V6 reproduces. Census of 911 repositories | [cain42-superorganism-v6-v7-audit-2026-12-15](https://github.com/cainstudio/cain42-superorganism-v6-v7-audit-2026-12-15) |
| **ASCENT-1 frozen study (15 Dec 2026)** | Frozen plan, code and outside timestamp, published before the results. Does discovery gain from its own discoveries when compute is fixed? Result: further feedback rounds gave no meaningful gain; invented operators and a learned guide beat plain search | [cain42-ascent-1-frozen-study](https://github.com/cainstudio/cain42-ascent-1-frozen-study) |
| **Fast synthesis engine** | C search engine; 0 differences from the Python original in 1,876 searches | [cain42-fast-synthesis-engine](https://github.com/cainstudio/cain42-fast-synthesis-engine) |
| **Governance attack suite** | Default-deny research runner with 31 tests. Not the production MCPGate | [cain42-governance-attack-suite](https://github.com/cainstudio/cain42-governance-attack-suite) |
| **Exact statistics** | Exact paired tests, and the rounding bug behind the V7 correction | [cain42-exact-statistics](https://github.com/cainstudio/cain42-exact-statistics) |
| **Superorganism V7 — Maximum Recursive Evolution (NEWEST, 15 Dec 2026)** | Verified V6 reproduction (`24/26` bit-exact; `PYTHONHASHSEED` fixed), 9-role governed organism, 12-seed 14-arm 3-domain G0→G5 study (18,144 held-out dev evals incl. unseen `GraphStateDSL`; fixes V6 bitvector regression `5/6` primary PASS (**corrected to `1/6`**, [notice](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution/blob/main/CORRECTION_2026-12-15.md)); G2/G3 causal gains + honest G4/G5 plateau & null planner preserved), 20/20 adversarial, 8/8 verifier & 7/7 tamper | [cain42-superorganism-v7-recursive-evolution](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution) |
| **Superorganism V6 — Maximum Bounded Evolution (NEWEST, 15 Dec 2026)** | Complete 911-repo census, Darla Brown forensic scope, fail-closed resource governor, 7-role governed organism, 16-seed 13-arm 2-domain G0→G3 study (9,984 evals, positives + G3 bitvector regression preserved), DISCOP-2 bridge (`+0.0417` vs `B_HAND`, `0` losses), 17/17 adversarial suite, 8/8 offline verifier & 7/7 tamper suite | [cain42-superorganism-v6-maximum-evolution-2026-12-15](https://github.com/cainstudio/cain42-superorganism-v6-maximum-evolution-2026-12-15) |
| **DISCOP-2 Successor Qualification (NEWEST, 15 Dec 2026)** | DISCOP-1 forensic reconciliation, 12-seed 14-arm frozen Phase-II validation (24,864 evals), recursive R2 synthesis (`p=0.0002`), actual spent-ops parity (`0.923×` plain, `0.997×` hand), pre-launch RFC-3161 TSA, 7/7 tamper suite & Phase-III preregistration draft | [cain42-discop2-successor-qualification](https://github.com/cainstudio/cain42-discop2-successor-qualification) |
| **DISCOP-1 Autonomous Discovery Qualification (15 Dec 2026, Historical)** | Frozen 24-seed pilot (28,080 evals), 20-arm causal matrix, library-learning failure diagnosis, operator provenance, Gate A–H ledger & offline verifier (`verify_offline.py`) | [cain42-discop1-qualification](https://github.com/cainstudio/cain42-discop1-qualification) |
| Public Research HQ | 249 sealed study packages, frontier audit, invention registry, RSI lab, negative results, verifiers | [cain42-agi-rsi-superorganism-evidence-2026-12-14](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14) |
| Evidence audit snapshot | Conservative artifact audit with cutoff 2026-12-14 and audit date 2026-12-15 | [cain42-agi-rsi-evidence-2026-12-14](https://github.com/cainstudio/cain42-agi-rsi-evidence-2026-12-14) |
| Qualification package | Eight-gate matrix, DISCOP-1 preregistration draft, reproduction architecture, task-family rubric, lab outreach, ledger schema, verifier diagnosis | [qualification-2026-12-15/](qualification-2026-12-15/README.md) |
| Live evidence portal | Interactive evidence feed and charts | [cain42-rsi-evidence](https://github.com/cainstudio/cain42-rsi-evidence) · [live site](https://cainstudio.github.io/cain42-rsi-evidence/) |
| Independent reproduction | KSR-81R standalone hash-pinned reproduction kit (**1 signed Class-D live-engine attestation verified 11/11**: Darla Brown, 15 Dec 2026, [Zenodo `25246277`](https://zenodo.org/records/25246277), raw bundle upload pending; + 1 unsigned reported 2026-12-11 re-run; `0` Class-E scientific replications) | [cain-43-independent-reproduction](https://github.com/cainstudio/cain-43-independent-reproduction) · [verification record](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown) |
| Master evidence index | CAIN-42 verified master evidence index | [cain-42-master-evidence](https://github.com/cainstudio/cain-42-master-evidence) |
| RSI laboratory | External benchmarks, claims matrix, eval cards, compute ledger, negatives | [cain-42-rsi-lab](https://github.com/cainstudio/cain-42-rsi-lab) |

## Decisive study families

- [DISCOP-2 Successor Qualification (15 Dec 2026)](https://github.com/cainstudio/cain42-discop2-successor-qualification): forensic DISCOP-1 reconciliation + 12-seed 14-arm frozen Phase-II validation (24,864 evals, pre-launch RFC-3161 TSA, 7/7 tamper suite). Recursive Round-2 synthesis causally improves exact-inverse discovery (`8.00` vs `6.08` `K_NO_REGS` $p_1=0.0002$; `6.58` `M_NONREC` $p_1=0.0010$; `24/26` R2 inverses directly used R1 regressions at lower ops/inv) and achieves actual full-ledger spent-ops parity (`0.923×` vs `A_PLAIN` with `+0.0962` Holm $p=0.0004$; `0.997×` vs `B_HAND` with `+0.0053`, `< 0.05` SESOI). Gates: A/C `PASSED`, B/D/F/H `PARTIAL`, E/G `NOT STARTED`. Protected Phase-III stopped pending authorization.
- [DISCOP-1 Autonomous Discovery Qualification (15 Dec 2026)](https://github.com/cainstudio/cain42-discop1-qualification): frozen 24-seed development pilot + 10-seed 20-arm causal matrix + 4-seed library-learning diagnosis. Autonomous exact inverses beat operator-free (`+0.0476`, exact-screened `+0.0813`), random operators (`+0.0699`), and library learning (`+0.0514`), but **fail** against frozen handwritten operators (`-0.0116`, `1.095×` spent ops), show **zero second-order RSI** (`G2−G0R2 = −0.0094`), and fail on `1D-ARC` (`+0.0046`). Gates: A/B/C/H `PARTIAL`, D/F `FAILED`, E/G `NOT STARTED`. LIB-2 remains on hold.
- [RSI-LINEAGE-1](https://github.com/cainstudio/cain42-rsi-lineage1-2026-12-14): first-order mechanism gain on a constructed benchmark; cost failed and no successor improvement.
- [RSI-LINEAGE-2](https://github.com/cainstudio/cain42-rsi-lineage2-2026-12-15): compounding appearance explained by compute/search, not causal inheritance.
- [RSI-LINEAGE-3](https://github.com/cainstudio/cain42-rsi-lineage3-2026-12-15): inherited search strategy gave no measurable benefit.
- [Meta-evolution](https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12): partially supported second-order mechanism acquisition; no third-order qualification.
- [HO-7 / V6](https://github.com/cainstudio/cain42-rsi-ho7-predictive-meta-v6): partially supported predictive meta-controller result.
- [KSR-81R lineage archive](https://github.com/cainstudio/cain-42-ksr-lineage-71-to-81r): longitudinal KSR evidence and negative-results ledger.
- [Corrections, 15 December 2026](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/README.md): KSR-81R equal-compute correction, EXTBENCH H2 inconclusive result, and explained bundle checks.

## Evidence-bound reading

- A first-order gain exists on a constructed benchmark: protected solve rate `0.3478 → 0.9130`, but at `2.66×` compute with no successor improvement.
- Inheritance/compounding claims remain confounded or null after stronger controls (LINEAGE-2 `C_COMPUTE`, LINEAGE-3 `NO_EFFECT`).
- EXTBENCH-RSI-1: H1 `NOT_SUPPORTED`, H2 `SUPPORTED`, H3 `META_NOT_SUPPORTED`; governance probes passed with `941` receipts.
- KSR-81R frozen artifacts verify internally, and one external signed live frozen-engine reproduction attestation passes `11/11` ([Darla Brown, 2026-12-15, Zenodo `10.5281/zenodo.25246277`](https://zenodo.org/records/25246277), `REPRODUCED` 14/14 primary, 2/2 structural, 0 determinism mismatches, 6 disclosed secondary null-control deviations; raw seed bundle & logs pending Zenodo upload; plus an earlier unsigned 2026-12-11 reported Termux re-run). This covers frozen KSR-81R only (which remains subject to the 2026-12-15 KSR-143R equal-compute correction); **Class-E independent external scientific replications remain `0`**.
- The eight qualification gates remain unpassed: qualification is **NOT ACHIEVED**.

## What is not established

- No AGI certification, Level E classification, or unrestricted RSI capability.
- No causal higher-order RSI result sufficient for global leadership qualification.
- No transfer to two protected real-world unseen task families under the qualification rubric.
- No full-ledger compute/cost ratio at or below `1.0`.
- No two unaffiliated independent laboratory replications.

## Verify locally

From this repository root:

```bash
python3 -m json.tool qualification-2026-12-15/GATE_ACCEPTANCE_MATRIX.json
python3 -m json.tool qualification-2026-12-15/LEDGER_SCHEMA.json
sha256sum -c qualification-2026-12-15/CHECKSUMS.sha256
```

From the public research HQ:

```bash
python3 verifier/verify_showcase.py
python3 verifier/tamper_test.py
```

A hash check proves file integrity since publication. It does not prove a scientific claim.

## Governance

`AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES → SYSTEM EXECUTES → EVIDENCE REMEMBERS`

`NO AUTHORIZATION → NO EXECUTION. NO EVIDENCE → NO CLAIM.`

All promotional surfaces must preserve the mandatory status line and keep negatives beside positives.

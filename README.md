# CAIN-42 Public Research Headquarters (evidence snapshot)

<!-- PINNED-EVIDENCE:BEGIN -->
## 📌 Pinned: newest CAIN-42 AGI–RSI superorganism evidence (16 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed, paid offline review: 165 checks across 100 repositories) and [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; raw output not public yet)**

| Study | What it found | Commit |
|---|---|---|
| **[HIERCOMP-2: inverse-guided bidirectional discovery & causal library ablation](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi)** | **3 of 10 planned tests supported** on 20 fresh seeds (`201..220`, 74,880 evals; 45,682 programs clean-room re-executed, 0 mismatches). On `BOOL4`, `G4_INV_HIER` beat unconfounded OE-ON `OE_EQ_LEDGER` by **+23.91pp** (52.6% vs 28.6%, 20/20 seeds, Holm p=0.00001) at **0.846× ops and 0.927× CPU**, beat `G1_INV_EQ_LEDGER` (inverse search without library) by **+23.39pp** at **0.985× ops and 0.999× CPU**, beat `RANDOM_LIB` (+25.47pp) and `HAND_BASELINE` (+4.79pp). Autonomous G1 unary-inverse expansion (`G1_INV`) beat `G0_OE` on **19/20 `REG8` seeds** (+4.69pp, 0.835× ops) and **20/20 `SEQ1D` seeds** (+4.11pp, 0.909× ops, 0.927× CPU; below +5pp bar), recovering `G6` by +9.3pp (`REG8`) and +4.4pp (`SEQ1D`) vs HIERCOMP-1, with transferred `w*` beating negated `w*` on unseen `REG8` (+1.35pp, 15+/2-, p=0.0012). **Honest failures:** 14-op library discovery still trailed `G1_INV_EQ_LEDGER` (`SEQ1D` -5.89pp) and Round-2 compounding remained flat (-0.21pp). **Separate check:** scores reproduce and 16,855 Boolean programs reran with 0 mismatches, but counting task families instead of seeds (stricter, unplanned), none of the ten tests passes after correction. Transfer did not beat the fair baseline, and a second round added nothing. | [`33013f0`](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi/tree/33013f09d90c8bfe539893e081b22204faf7045a) |
| **[External reproduction by Darla Brown](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown)** | **An outside person ran a CAIN engine and reports the same result.** On 15 December 2026 Darla Brown published a signed statement that they ran the frozen KSR-81R engine on their own Android device: 14 of 14 main checks reproduced, with 6 secondary differences disclosed. The signature is valid. The run logs and raw output are not public yet, so others cannot check the run itself. It covers KSR-81R only, not V6-V14, AGI or RSI. | [Zenodo 25246277](https://zenodo.org/records/25246277) |
| **[External review by Amanda](https://github.com/cainstudio/cain-42-external-review-ledger)** | **An outside reviewer ran the public checks and signed a PASS.** On 8 December 2026 Amanda (`1amanda-ctrl`) reported 165 offline checks passing across 100 public CAIN-42 repositories. The signature is valid. This was a paid review ($500), and independence is not established. It covers file integrity and published statistics, not whether the scientific claims are true. | [Signed report](https://github.com/cainstudio/cain-42-external-review-ledger/blob/main/ATTESTATION_1AMANDA_2026-12-08.json) |
| **[ONJOB-1: learning on the job works; the recursive loop does not add to it](https://github.com/cainstudio/cain42-onjob-1-learning-study)** | **3 of 4 planned tests supported; recursion reversed.** On 20 fresh seeds, learning from its own finished work which operations to try first solved more tasks with fewer operations: text +13.8 points, grids +12.7, number sequences (a new domain) +8.8. **The recursive loop gave no benefit:** -1.3 points [-2.4, -0.2] against the same learner taught by a solver that never improves. Learning can hurt when tasks share nothing (-5.0 on sequences). Synthetic tasks; first-order learning, not evidence of RSI. The plan was published first; all 270,000 results replayed with 0 mismatches. | [`41aee07`](https://github.com/cainstudio/cain42-onjob-1-learning-study/tree/41aee07f6873789cd6ab8fbb39165c4961b9e423) |
| **[Audit of MERT-2 and HIERCOMP-1: fair baselines](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit)** | **1 of 8 planned tests supported.** On 20 fresh seeds, MERT-2 beat a fair baseline on logic circuits (19.4% vs 0.0%). Text showed no gain. Six other gains of 10 to 23 points missed the strict test, which counts task families. In MERT-2 the discovered algebra did the work: without the learned library it scored about the same, and better on arithmetic (67.5% vs 56.7%). Internal audit; the plan was published first. | [`f1c12b6`](https://github.com/cainstudio/cain42-mert2-hiercomp-fair-baseline-audit/tree/f1c12b6d1867b57b057078e0c44f5d31841ebdc7) |
| **[MERT-3: feedback needs plenty of practice](https://github.com/cainstudio/cain42-mert-3-feedback-study)** | **All 5 planned tests supported, but learning was not worth its cost.** On 100 new artificial worlds, learning from its own finds each round did not help with 80 practice tasks and did with 4,000 (+2.0 points), even at equal total practice work. Spending the practice work directly on the test beat it at every size, by 12 to 41 points. **Limits:** the gain over learning once was small (+0.63) and reversed in one of four search settings; the learner uses the same kind of table that generates the worlds. 130,665 saved answers were rerun blind by a second Claude session: 0 mismatches. | [`a659ba2`](https://github.com/cainstudio/cain42-mert-3-feedback-study/tree/a659ba261b917ee8dd82a37e8a5b4b5b9c7fd144) |
| **[MERT-3: two dropped ideas (development log)](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog)** | **Neither recursive loop showed a clear gain, so both were dropped.** Building on its own finds did not clearly help CAIN-42 find more ways to undo operations (for example 179 without and 175 with feedback, and 162 and 164, over 40 worlds each), and it used more computing. Reusing discovered laws made finding laws cheaper but barely helped solve tasks. Unplanned development screens, not a confirmed result. | [`5a2a4a2`](https://github.com/cainstudio/cain42-mert3-dropped-ideas-devlog/tree/5a2a4a28e494dae243e027406c82e6c90b4cc9a8) |
| **[MERT-2: working backwards through two-input operations](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi)** | Reports 7 of 10 planned tests supported. Its new step beat V13 on logic circuits (+12.8 points) and on a new arithmetic domain (+9.3), with fewer operations. **Caution:** the text and grid gains over "equal-ledger" search (+37.0, +15.0) use a baseline with duplicate removal switched off, the weakness found in the V13 audit. Reported by its own authors. **Fresh-seed audit:** only the logic gain over a fair baseline passed; its leads over V13 (+13.5 on logic, +13.5 on arithmetic) did not pass. | [`c05eb42`](https://github.com/cainstudio/cain42-mert2-targetpool-meta-rsi/tree/c05eb42c913139d547ba1d00f4b3af91d236cee2) |
| **[HIERCOMP-1: layered composition](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study)** | Reports 2 of 10 planned tests supported: +22.0 points on Boolean circuits over a baseline that does remove duplicates. **Extra improvement rounds added nothing**, and transfer to two other domains got worse (-9.0, -4.4). Reported by its own authors. First audit checks: two of its seeds reran exactly, and one round of learning gave the same gain as the full system (51.9% vs 52.0%). **Fresh-seed audit:** the gain repeated in size (+22.1; one round alone +22.8) but missed the stricter planned test (corrected p 0.074). | [`6a0481f`](https://github.com/cainstudio/cain42-hiercomp-1-rsi-study/tree/6a0481f832084af1dd938244137eeb03c1c16698) |
| **[Learning on the job (development log)](https://github.com/cainstudio/cain42-learning-on-the-job-devlog)** | **Development only, not confirmed.** Learning which operations to try first, from its own finished work, beat never learning in all 8 final pilot worlds with shared structure (51.8% vs 35.7%). Fixes meant to make the recursive loop pay off did not help. Evolving the learning rule itself (META-1) showed no useful room above the human-set rule. | [`08f0b87`](https://github.com/cainstudio/cain42-learning-on-the-job-devlog/tree/08f0b87b51d1fa4317eb1e9935fef6e548a98afa) |
| **[V14: can it judge its own answers?](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment)** | **1 of 2 planned tests supported.** Combining program cost with agreement among its own programs tells right from wrong answers better than cost alone (0.721 vs 0.660, where 0.5 is guessing; 2,390 fresh answers). Answering only its most confident 80% raised accuracy from 83.5% to 88.2%. Agreement alone was no better than cost, and voting did not pick better answers. It solves no extra tasks and is not evidence of RSI. Small development test; the plan was published first. | [`7eedf33`](https://github.com/cainstudio/cain42-superorganism-v14-answer-judgment/tree/7eedf33f617e23ba99cdad27ab6e7866afda8f6c) |
| **[V13: discovery and transfer](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer)** | 6 of 10 planned tests supported, including transfer to a new grid domain (+12.5 points over its equal-budget baseline). **Caution:** on text tasks, the starting engine with only duplicate removal switched on scored 71.3%, level with the "improved discovery" version (71.1%). A second round of improvement added nothing (-0.4 points). | [`1aa2002`](https://github.com/cainstudio/cain42-superorganism-v13-meta-eval-transfer/tree/1aa20020859846853877c0c32f222f510cc51fc7) |
| **[V13 audit: fair baselines](https://github.com/cainstudio/cain42-v13-fair-baseline-audit)** | Rerun on fresh seeds against a baseline that also removes duplicates. **Text gains not supported.** The grid gain held under V13's budget rule (+8.8 points) but **not at equal total operations** (-6.9, interval -14.8 to +1.0; exploratory). Learning did make each search cheaper, but did not repay its own cost on these tests. Internal check, not an external replication. | [`95d75af`](https://github.com/cainstudio/cain42-v13-fair-baseline-audit/tree/95d75af94bf165b31ccba802376c7f435ff6c865) |
| **[V12: recursion helps, then levels off](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study)** | **2 of 3 planned tests supported.** On 15,000 sealed list tasks, letting each new version teach the next beat improving once by 1.06 tasks per 100 (10 of 10 lineages). Going on past generation 3 added nothing measurable (+0.07, not supported). **Limits:** the starting engine, given the same practice compute directly, solved more (43.3% against 41.8%) with about twice as many wrong answers, and a handwritten library also did better. All 124,470 answers were rerun by a second Claude session: 0 mismatches. | [`76043cc`](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study/tree/76043cc1d42374fe90bf3925e10769ecaa94a9fb) |
| **[SEQREC-1: repeated self-training beat training once](https://github.com/cainstudio/cain42-seqrec-1-self-training)** | **Main claim supported; 8 of 9 planned tests.** On 73,324 sealed OEIS number sequences, seven self-training updates scored 43% higher than one at equal steps, and 28% higher than one given 1.4 times the steps (10 of 10 seeds in both). Seven against three was only +6.8%: not supported. **Limits:** the single update came early, and a better-timed one was not tested. This is repeated self-training with a fixed learning rule, not an improver improving itself. The best version still solved only 2.8% of the sequences. All 240,609 answers were rerun blind by a second Claude session: 0 mismatches. | [`0e8417b`](https://github.com/cainstudio/cain42-seqrec-1-self-training/tree/0e8417b7bbc600c47eed68a15fb863c5b93e0cb4) |
| **[V11 unseen test and CAIN-42 MAX](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test)** | Solved 195 of 217 outsider-written tasks; the previous engine solved 188. **Gain not supported** (0 of 3 planned tests), at about 1/34 of the CPU time. | [`060fc78`](https://github.com/cainstudio/cain42-superorganism-v11-unseen-test/tree/060fc78ea425c68473a560d32f2604beb3844036) |
| **[ASCENT-1: does discovery compound?](https://github.com/cainstudio/cain42-ascent-1-frozen-study)** | **No meaningful gain** from extra feedback rounds. What the guide learned did help (+3.8 points at the larger budget). | [`3b09b10`](https://github.com/cainstudio/cain42-ascent-1-frozen-study/tree/3b09b1064665883a15033edda5622bf4aedb9437) |
| **[V10: equal-time test](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study)** | Search clues made the engine **worse** once their time was counted. | [`b37c0b7`](https://github.com/cainstudio/cain42-superorganism-v10-equal-time-study/tree/b37c0b73eda359b5b8b89ee6157f4aadc26c00f7) |
| **[V9: clue selection](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution)** | Beat its predecessor by 9.0 points, but the [control study](https://github.com/cainstudio/cain42-v9-control-study) showed **random clues did about as well**. | [`4eed6bf`](https://github.com/cainstudio/cain42-superorganism-v9-clue-invention-evolution/tree/4eed6bf6c15febcd7add775a7b6d315e548e7d00) |
| **[V8: self-taught search guide](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution)** | +4.2 points on our own synthetic tasks. **No transfer** to outsider tasks, and improving the improver did not help. | [`8b45913`](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution/tree/8b45913edc0bbac47f8aa931ae94c5808173cc4a) |

All of these are internal studies. Compounding self-improvement has not been established. Repeated self-training beat a single early update in SEQREC-1, but ONJOB-1, HIERCOMP-1 and HIERCOMP-2 found no benefit from feedback or extra rounds. V12 found a small gain that levelled off after generation 3. In MERT-3 feedback helped only with plenty of practice tasks, and lost to spending the same work directly on the test.
<!-- PINNED-EVIDENCE:END -->

**Snapshot generated (UTC):** 2026-12-15T02:42:49Z  
**Evidence cutoff requested:** 2026-12-14  
**Package scope:** local evidence accessible on this audit host + preserved publish packages (lineage1/2/3) + post-cutoff lineage2/3/forensics artifacts clearly labeled.

## Mandatory scientific status
- **AGI:** NOT ESTABLISHED
- **RSI:** EXPERIMENTAL
- **LEVEL E:** NOT ESTABLISHED
- **External reproductions:** 1 signed and published (Darla Brown, frozen KSR-81R engine, [Zenodo 25246277](https://zenodo.org/records/25246277); run output not public yet)
- **External review:** 1 signed, paid offline review ([Amanda](https://github.com/cainstudio/cain-42-external-review-ledger), 165 checks across 100 repositories)

> "AGI–RSI superorganism" is used here as CAIN-42's research-program identity/goal, **not** a demonstrated AGI certification.

> ## AGI–RSI evidence hub
> **Start here:** [AGI_RSI_EVIDENCE_HUB.md](AGI_RSI_EVIDENCE_HUB.md) — the central GitHub entry point for the public research HQ, audit snapshot, decisive study families, negative results, reproduction kits, verifiers, and the current qualification package.
>
> [RSI leadership qualification package](qualification-2026-12-15/README.md): **NOT ACHIEVED** · all gates either `NOT_STARTED` or `PARTIAL` · G5 (two outside laboratories) not started.

## What CAIN-42 is (evidence-bound)
CAIN-42 is an experimental AI research system/program exploring governed autonomous research and recursive self-improvement (RSI). The verified local record in this package shows benchmarked mechanism-search experiments with preregistered protocols, raw results, negative outcomes, and offline verifiers.

## Architecture (governing model)
`AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES → SYSTEM EXECUTES → EVIDENCE REMEMBERS.`

**Governing principle:** `NO AUTHORIZATION → NO EXECUTION.`

This package documents the architecture claim at a high level; full production source/infrastructure is not fully included here. Components named in program materials: CAIN (decision/governance), MCPGate (execution boundary), ClawX/CAIN Studio/public evidence surfaces (publication/ops surfaces) — roles must be verified against canonical source repos before being treated as complete system documentation.

## Research Observatory (verified local)
| Claim | Experiment | Result | Control | Verifier | Status | Limitation | Public artifact |
|---|---|---:|---|---|---|---|---|
| First-order mechanism gain exists on constructed bench | RSI-LINEAGE-1 | 0.3478→0.9130 (+0.5652); ablation 0.739 (-0.1739) | STATIC, HUMAN_BEST, ORACLE, RANDOM_MECHANISM, ablation, withheld tier5, shuffled labels | `verify_lineage1_offline.py` PASS | PARTIAL / PREREGISTERED | cost 2.66× fail; no successor improvement; internal study | `evidence-lineage1/CAIN42_RSI_LINEAGE1_2026-12-14/` |
| Compounding appearance not causal inheritance | RSI-LINEAGE-2 (post-cutoff 2026-12-15) | C_COMPUTE; G2>G1 10/12 dev; but ablation as-good/better; RANDOM_36 within 2pp (H8 fail) | HUMAN_BEST ablation, RANDOM_36, 2 splits, leakage controls | `verify_lineage2_offline.py` PASS; RFC3161 | PARTIAL / NOT causal RSI | compute/search explains gain; post-cutoff artifact | `evidence-lineage2/CAIN42_RSI_LINEAGE2_2026-12-15/` |
| Inherited search strategy gives no measurable benefit | RSI-LINEAGE-3 (post-cutoff 2026-12-15) | NO_EFFECT; H1 +0.0011 CI [-0.0076,0.0095]; random 96/192 beats arms | S_HUMAN/S_SHUFFLED/S_ONLY/NO_INHERIT/RANDOM_48/96/192 | `verify_lineage3_offline.py` PASS; RFC3161 | INFORMATIVE NULL | one strategy representation; post-cutoff artifact | `evidence-lineage3/CAIN42_RSI_LINEAGE3_2026-12-15/` |

## What CAIN-42 has demonstrated (local verified)
- Preregistered benchmarked mechanism-search experiments with raw results, controls, ablations, and offline verifiers.
- A real first-order capability gain on a constructed benchmark (LINEAGE-1), with explicit cost/failure endpoints.
- Honest negative/compute-limited outcomes: no demonstrated causal successor improvement (L1), no causal inherited compounding (L2), no inherited search-strategy benefit (L3).

## What CAIN-42 has NOT demonstrated
- AGI or Level E.
- Causal second-order RSI / self-improving improver.
- Generational compounding attributable to inherited mechanisms/strategy beyond compute-matched search.
- Cross-domain generalizable transfer.
- Independent external replication.
- Prompt-reported E153/E154/E155/12-hour mission/RSI-SO-2 claims (no primary artifacts found on this host; marked UNVERIFIED).

## Evidence Vault
- `evidence-lineage1/`, `evidence-lineage2/`, `evidence-lineage3/` — preserved publish packages (manifests, prereg, results, verifiers, code).
- `evidence-forensics-post-lineage3/` — post-lineage3 forensic analysis (post-cutoff).
- `evidence/` — baseline hash summary, delta/census notes (sanitized), session note.
- `EXPERIMENT_REGISTRY.csv/.json` — machine-readable claim registry.
- `MANIFEST.sha256` — SHA-256 manifest for this publication package.

## Verify (offline)
```bash
python3 -I evidence-lineage1/CAIN42_RSI_LINEAGE1_2026-12-14/verify_lineage1_offline.py
python3 -I evidence-lineage2/CAIN42_RSI_LINEAGE2_2026-12-15/verify_lineage2_offline.py
python3 -I evidence-lineage3/CAIN42_RSI_LINEAGE3_2026-12-15/verify_lineage3_offline.py
```
Also verify package integrity: `sha256sum -c MANIFEST.sha256` (from package root).

## Independent replication
See `INDEPENDENT_REPLICATION.md` and `REPRODUCTION_GUIDE.md`. Internal verifier PASS is **not** independent external replication.

## Negative results
See `NEGATIVE_RESULTS.md`. Failures are first-class evidence.

## Next experiment (falsifiable)
See `NEXT_EXPERIMENT_PREREGISTRATION_DRAFT.md` — preregistered design to test inheritance-required primitive invention against >=2× compute-matched random on a held-out domain.

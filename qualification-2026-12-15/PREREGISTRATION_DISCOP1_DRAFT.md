# DISCOP-1 Preregistration (DRAFT — NOT FROZEN, NOT TEST-ACCESSED)

Study ID: CAIN42-DISCOP-1
Version: draft-0.1, 2026-12-15T11:40:00Z
Status: DRAFT ONLY. Must be independently timestamped and frozen before protected confirmatory test access. Any amendment after freeze requires a timestamped, justified deviation record.

## 1. Primary scientific hypothesis

A CAIN-42 system that autonomously invents and applies a new discovery operator/mechanism (`DISC0P_INHERIT`) will achieve at least +0.15 absolute solve-rate over the strongest frozen human-designed baseline on each of two genuinely unseen real-world task families, at <= 1.0x full-ledger compute and <= 1.0x full-ledger cost, with ablations demonstrating causal contribution of the invented operator.

## 2. Secondary hypotheses

- H2 causal ablation: `DISC0P_INHERIT - DISC0P_NO_NEW_OPS >= 0.10` absolute solve-rate.
- H3 inheritance: `DISC0P_INHERIT - DISC0P_COLD >= 0.07` at equal compute.
- H4 higher-order: `DISC0P_GEN2` improves operator-selection meta-solve by >= 0.05 over `DISC0P_GEN1` at <= 1.0x compute.
- H5 non-randomness: `DISC0P_INHERIT` beats compute-matched random-operator search by >= 0.10.

## 3. Task families

Two genuinely distinct real-world families, selected/frozen by the independent selection rubric in `TASK_FAMILY_SELECTION_RUBRIC.md`. They must not be two splits of one benchmark. Protected test instances are administered separately.

## 4. Sample size and power

Pilot power simulation is required before freeze. Default minimum: at least 30 fresh seeds per arm per family; MDE 0.10 absolute solve-rate, 80% power, alpha 0.05 with Holm correction. If the power simulation indicates larger N, preregistered N increases before test access.

## 5. Random seed procedure

Fresh seeds from a public randomness beacon or precommitted hash chain after preregistration freeze. Dev/validation/test seed partitions are disjoint and sealed.

## 6. Development/test boundaries

- Dev: operator discovery/tuning only on dev split.
- Validation: arm/model selection only.
- Test: one confirmatory pass after freeze; no redesign after test access. Test answers/instances are inaccessible during development.

## 7. Outcomes

Primary: held-out solve-rate (pass@1 exact/verified solution) per family. Secondary: pass@k, false positives, time-to-solve, operations, wall-clock, tokens, API cost USD, human-minutes, $/solved, transfer delta.

## 8. Strongest baseline

Selected by a predeclared rule before confirmatory evaluation: best of human-designed discovery operator, best existing CAIN frozen operator, and compute-matched random search on validation only. Selection is recorded before test.

## 9. Controls

A Full CAIN with invented operator. B Frozen predecessor without new operator. C No-inheritance. D Random-operator. E Compute-matched random search. F Strong human-designed operator. G Operator ablation. H Predeclared component ablations. I Operator-replacement control. All controls receive comparable task information and evaluation access.

## 10. Ablations

- Remove the invented operator only.
- Remove inheritance only.
- Remove the operator-selection meta-step.
- Replace the invented operator with a random valid operator.
- Remove each predeclared component listed in the frozen config.

## 11. Full-ledger accounting

Required fields: CPU seconds, GPU seconds, peak RAM/VRAM, disk IO, candidate evaluation count, wall-clock, model tokens in/out, API calls, API USD, infrastructure USD, human engineering minutes, retries/failures, and dev-plus-confirmatory totals. Ratios are reported separately per family: `CAIN_compute/baseline_compute <= 1.0` and `CAIN_cost/baseline_cost <= 1.0`.

## 12. Statistical analysis

Paired bootstrap 95% confidence intervals for deltas; permutation/sign tests; Holm correction across primary and secondary families. Primary decision uses the preregistered CI/threshold rule. No optional stopping for success.

## 13. SESOI

Primary +0.10 absolute, target +0.15; secondary +0.05; cost/compute ratios <= 1.0.

## 14. Missing data and failures

All runs are logged. Missing or corrupt runs count as failures unless a predeclared infrastructure-fault rule applies. Infrastructure-fault reruns use identical frozen configuration and both runs are reported.

## 15. Stopping rules

Stop on budget exhaustion, predeclared maximum evaluations, or safety/governance violation. No peeking-based success stop.

## 16. Exclusions

Only predeclared exclusions: corrupted ledger, integrity failure, unauthorized execution, test leakage, or environment mismatch. Exclusions are reported with evidence.

## 17. Replication requirements

Two unaffiliated independent labs must reproduce the full result (Gates 1–8). An internal run alone is NOT QUALIFIED.

## 18. Governance

`AGENT PROPOSES -> CAIN DECIDES -> MCPGATE ENFORCES -> SYSTEM EXECUTES -> EVIDENCE REMEMBERS`. `NO AUTHORIZATION -> NO EXECUTION`. All protected actions are receipted.

## 19. Deviations

No silent deviations. Every deviation is timestamped, justified, and excluded from the confirmatory claim unless independently reviewed.

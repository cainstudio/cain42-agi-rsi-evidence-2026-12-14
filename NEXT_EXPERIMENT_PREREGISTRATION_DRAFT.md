# NEXT EXPERIMENT PREREGISTRATION (DRAFT)
## RSI-PRIMITIVE-INHERIT-1

**Status:** DRAFT (must be frozen/hashed/timestamped before protected test access)  
**Program status line:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed paid offline review, 165 checks across 100 repositories) · [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine; run output not public yet)

### 1. Scientific question
Can a successor generation inherit a *new executable primitive* discovered by a prior generation and thereby solve a held-out task family that is unreachable (or compute-dominated) without that inherited primitive, under compute-matched controls?

### 2. Why previous experiments did not settle this
LINEAGE-1 showed first-order gain but no successor improvement. LINEAGE-2 showed apparent compounding explained by compute/search, not inheritance. LINEAGE-3 tested inheriting search strategy and found NO_EFFECT. None tested a heritable new primitive with an inheritance-required ablation and >=2x random compute control.

### 3. Competing hypotheses
- **H_A (inheritance-causal):** Successors with inherited primitive pass held-out family at >= target rate; removing inheritance drops below threshold.
- **H_B (compute artifact):** Compute-matched/excess random search matches or exceeds inherited-primitive arm.
- **H_C (no transfer):** Primitive helps source family but not held-out disjoint family.
- **H_D (non-executable artifact):** Proposed primitive fails deterministic execution/validation.

### 4. Design
- **Frozen source family S:** constructed tasks where primitive discovery is possible.
- **Frozen held-out family T:** disjoint task family requiring composed use of discovered primitive; no overlap/leakage.
- **Arms:** (A0) baseline/no discovery; (A1) discover+inherit primitive; (A2) no-inheritance ablation (rediscover from scratch); (A3) random/program search with 1x equal compute; (A4) random/program search with 2x compute; (A5) invalid-primitive ablation.
- **Budget:** fixed wall-clock + fixed eval count per arm; all logged.

### 5. Primary endpoint
On held-out family T (protected): A1 >= 0.60 success AND A1-A0 >= 0.20 AND A1-A2 >= 0.15 AND A1 >= A4 + 0.05.

### 6. Secondary endpoints
- Discovery validity: emitted primitive passes deterministic unit/property tests.
- Transfer: pass both S and T.
- Cost: A1 total evals <= A4.
- Robustness: result holds across >=5 preregistered seeds.

### 7. Failure / stop rules
FAIL if any primary endpoint condition fails; NULL if confidence intervals cross thresholds; INVALID if primitive execution/validation fails; LEAKAGE if holdout contamination detected.

### 8. Leakage controls
- Hash/freeze T before any run; publish hash/timestamp.
- No T examples in prompts/search traces.
- Post-hoc leakage audit by hash comparison.

### 9. Required artifacts
Prereg JSON, frozen tasks, seeds, raw traces, code, manifests, verifier, negative results, signed/timestamped manifest.

### 10. Integrity
SHA-256 manifest + RFC3161 timestamp before protected test access. No Ed25519 claim without available key.

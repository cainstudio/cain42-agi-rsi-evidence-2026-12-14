# RSI Laboratory

## Scope
This section reports only experiments with primary artifacts present in this package.

## LINEAGE-1 (2026-12-14) — B_first_order_only
- **Question:** Does a discovered mechanism make the next discovery process better?
- **Design:** CAIN-RSI-Bench v1 (fixed train/dev/protected splits, bench seed 12). Mechanism space 96 configs. G0 exhaustive discovery on dev; G1/G2 Hamming-1 local search from inherited config. Two lineages: A from STATIC, B from HUMAN_BEST.
- **Result:** G0_BASELINE 0.3478 -> DISCOVERED 0.9130 (+0.5652). Ablation no_witness 0.739 (-0.1739). ORACLE 0.9130. Human best 0.9130.
- **Controls/ablations:** STATIC, ABLATION_no_witness, HUMAN_BEST, ORACLE_protected, RANDOM_MECHANISM (~0.65 expected), withheld Tier 5, shuffled-label discovery.
- **Endpoints:** H1 capability PASS (+0.5652); H1 cost FAIL (2.66x > 1.25); H2 ablation PASS (-0.1739); H3 discovery efficiency PASS (1331/2576 < 27876); H4 successor improvement FAIL; H5 withheld family PASS (1.000).
- **Verdict:** Strong mechanism engineering / first-order gain only. Not second-order RSI.
- **Verifier:** `verify_lineage1_offline.py` PASS (0 errors).

## LINEAGE-2 (2026-12-15, post-cutoff) — C_COMPUTE
- **Question:** Does larger parametric search space produce compounding?
- **Design:** 907,200 genomes; G0 12 random; G1/G2 inherited + 10 one-step + 1 two-step (12 evals, no restart). 12 replicates x 2 lineages. Test tables built after genome selection fixed.
- **Result (primary lineage A):** test_L1 G0 0.7664, G1 0.7866, G2 0.8033 (G2-G0 +0.0369, G2-G1 +0.0167). test_C G0 0.7993, G1 0.8188, G2 0.8371. H8 fails (RANDOM_36 within 2pp). Inheritance ablation as-good/better (0.8133 vs 0.8033; 0.8361 vs 0.8371). H7 tier-5 fail.
- **Verdict:** Local search compounds but cause is compute/search, not inheritance. Not second-order RSI.
- **Integrity:** prereg SHA256 ee8e3873..., RFC3161 2026-12-15T00:14:05Z, verifier PASS.

## LINEAGE-3 (2026-12-15, post-cutoff) — NO_EFFECT
- **Question:** Can CAIN inherit/improve how it searches (strategy theta over 11 move types)?
- **Design:** Same 907,200-genome space; S_INHERIT/S_HUMAN/S_SHUFFLED/S_ONLY/NO_INHERIT/RANDOM_48/96/192; 48 replicates; 3 generations; cold start dev2.
- **Result (primary test_D):** G0 0.7974, S_INHERIT G3 0.8383, S_HUMAN 0.8372, S_SHUFFLED 0.8322, S_ONLY 0.8356, NO_INHERIT 0.8407, RANDOM_48 0.8221, RANDOM_96 0.8458, RANDOM_192 0.8520. H1 +0.0011 CI [-0.0076,0.0095], Holm p=1.0.
- **Verdict:** No measurable inherited strategy benefit; random 2x-4x better. Closes parameter-search line on this bench.
- **Integrity:** prereg SHA256 0fa0773d..., RFC3161 2026-12-15T01:04:34Z, verifier PASS.

## Unverified prompt claims (not in this package)
E153, E154, E155, 12-hour governed mission, RSI-SO-2/Stream V2: no primary artifacts found locally. Status UNVERIFIED.

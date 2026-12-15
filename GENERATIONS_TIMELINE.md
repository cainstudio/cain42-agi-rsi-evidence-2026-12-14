# Generational Evolution Timeline (verified local)

| Generation / run | What existed before | What was attempted | What changed | Measured result | Inherited? | Compounded? | Verdict |
|---|---|---|---|---:|---|---|---|
| LINEAGE-1 G0 | STATIC baseline on bench v1 | Exhaustive discovery over 96 configs | Discovered config selected | 0.3478 -> 0.9130 | N/A | First-order only | B |
| LINEAGE-1 G1/G2 | G0 discovered mechanism | Local search from inherited config | G1/G2 did not improve successor endpoint | G1 0.609 / G2 0.739 from STATIC lineage; 0.913/0.913 from HUMAN_BEST | Retained but not better | No | B fail on successor |
| LINEAGE-2 G0-G2 | Bench v1 + larger genome space | Multi-generation local search | G2>G1 on splits | +0.0369 / +0.0378 G2-G0 | Not causal (ablation as-good/better) | Appearance only | C_COMPUTE |
| LINEAGE-3 G0-G3 | L2 space + strategy theta | Inherit/update search strategy | No measurable gain | H1 +0.0011, CI crosses 0 | Carried but ineffective | No | NO_EFFECT |

## Timeline integrity note
LINEAGE-1 package date is 2026-12-14. LINEAGE-2/3 and post-lineage3 forensics are dated 2026-12-15 (post-cutoff) and are labeled as such.

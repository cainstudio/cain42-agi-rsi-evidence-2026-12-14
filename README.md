# CAIN-42 Public Research Headquarters (evidence snapshot)

**Snapshot generated (UTC):** 2026-12-15T02:42:49Z  
**Evidence cutoff requested:** 2026-12-14  
**Package scope:** local evidence accessible on this audit host + preserved publish packages (lineage1/2/3) + post-cutoff lineage2/3/forensics artifacts clearly labeled.

## Mandatory scientific status
- **AGI:** NOT ESTABLISHED
- **RSI:** EXPERIMENTAL
- **LEVEL E:** NOT ESTABLISHED
- **Independent external replications:** 0

> "AGI–RSI superorganism" is used here as CAIN-42's research-program identity/goal, **not** a demonstrated AGI certification.

> ## AGI–RSI evidence hub
> **Start here:** [AGI_RSI_EVIDENCE_HUB.md](AGI_RSI_EVIDENCE_HUB.md) — the central GitHub entry point for the public research HQ, audit snapshot, decisive study families, negative results, reproduction kits, verifiers, and the current qualification package.
>
> [RSI leadership qualification package](qualification-2026-12-15/README.md): **NOT ACHIEVED** · all gates either `NOT_STARTED` or `PARTIAL` · zero independent external replications.

## What CAIN-42 is (evidence-bound)
CAIN-42 is an experimental AI research system/program exploring governed autonomous research and recursive self-improvement (RSI). The verified local record in this package shows benchmarked mechanism-search experiments with preregistered protocols, raw results, negative outcomes, and offline verifiers.

## Architecture (governing model)
`AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES → SYSTEM EXECUTES → EVIDENCE REMEMBERS.`

**Governing principle:** `NO AUTHORIZATION → NO EXECUTION.`

This package documents the architecture claim at a high level; full production source/infrastructure is not fully included here. Components named in program materials: CAIN (decision/governance), MCPGate (execution boundary), ClawX/CAIN Studio/public evidence surfaces (publication/ops surfaces) — roles must be verified against canonical source repos before being treated as complete system documentation.

## Research Observatory (verified local)
| Claim | Experiment | Result | Control | Verifier | Status | Limitation | Public artifact |
|---|---|---:|---|---|---|---|---|
| First-order mechanism gain exists on constructed bench | RSI-LINEAGE-1 | 0.3478→0.9130 (+0.5652); ablation 0.739 (-0.1739) | STATIC, HUMAN_BEST, ORACLE, RANDOM_MECHANISM, ablation, withheld tier5, shuffled labels | `verify_lineage1_offline.py` PASS | PARTIAL / PREREGISTERED | cost 2.66× fail; no successor improvement; 0 external replications | `evidence-lineage1/CAIN42_RSI_LINEAGE1_2026-12-14/` |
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

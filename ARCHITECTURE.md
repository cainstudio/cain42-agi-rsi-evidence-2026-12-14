# Architecture (evidence-bound high-level)

## Governed execution model
`AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES → SYSTEM EXECUTES → EVIDENCE REMEMBERS.`

**Principle:** `NO AUTHORIZATION → NO EXECUTION.`

## Components (program-level)
| Component | Intended role | Evidence in this package | Status |
|---|---|---|---|
| Agents / research proposer | Generate hypotheses, code/mechanism candidates, experiment proposals | Lineage scripts show automated search/generation over mechanism/strategy spaces; no full agent runtime source included | PARTIAL / INFERRED |
| CAIN decision/governance | Evaluate and authorize consequential actions | Governance principle stated; no full policy engine source/log bundle included here | UNVERIFIED (local package) |
| MCPGate | Enforce authorization boundary at execution | Named in program materials; no standalone enforcement logs included here | UNVERIFIED (local package) |
| Execution system | Run approved experiments/code | Local experiment artifacts/results exist | PARTIAL |
| Evidence/memory/ledger | Preserve results, hashes, checkpoints, lineage | SHA256 manifests, RFC3161 timestamps, results JSON, baseline hash summary, publish packages | VERIFIED (artifact integrity) |

## What is missing for a full architecture proof
- Canonical source repo snapshot with component boundaries.
- Signed authorization/decision logs tied to executed actions.
- End-to-end trace: proposal -> decision -> gate -> execution -> evidence record.
- Independent reproduction on separate infrastructure.

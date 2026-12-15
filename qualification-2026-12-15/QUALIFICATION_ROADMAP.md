# CAIN-42 Global RSI Leadership Qualification Roadmap

Status line (unchanged): **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external replications: 0**

## Gate status summary

| Gate | Status | Why not PASSED |
|---|---|---|
| G1 Autonomous invention | NOT STARTED | No qualifying general discovery operator with full autonomous provenance and independent novelty/utility proof. |
| G2 Causal improvement | NOT STARTED | No confirmatory A-I causal suite for target operator; prior lines show confounds/nulls. |
| G3 Transfer to two real-world unseen families | NOT STARTED | No two genuinely distinct real-world protected-family transfer. |
| G4 Full-ledger compute + cost <= 1.0 | NOT STARTED | No full-ledger $/compute accounting across both families against strongest baseline. |
| G5 Two unaffiliated independent lab replications | NOT STARTED | Zero verified independent replications. |
| G6 Sealed one-command repro package | PARTIAL | Existing packages/verifiers exist, but not the full confirmatory one-command package. |
| G7 Signed raw ledgers/integrity | PARTIAL | Some signed/hashed artifacts exist; not uniform confirmatory ledger plus independent verification. |
| G8 Zero governance bypass | NOT STARTED | No runtime/adversarial/independent governance proof for the confirmatory run. |

## Mandatory work order

1. Protect and audit existing evidence — done for this package; no destructive actions.
2. Reconcile prior RSI results — done at summary level; see public headquarters evidence registry.
3. Independent task-family selection process — pending.
4. Qualify potential external labs — pending.
5. Design autonomous discovery-mechanism experiment — draft exists; pending freeze.
6. Define controls/causal tests — draft exists; pending freeze.
7. Full-ledger compute/cost accounting — pending.
8. Preregistration — pending freeze/timestamp.
9. Sealed reproduction package — architecture drafted; implementation pending.
10. Governance validation — pending.
11. Protocol review and resource authorization — pending.
12. Internal confirmatory execution — pending.
13. Replication package release — pending.
14. Two complete independent replications — pending.
15. Reconcile results — pending.
16. Final qualification report — pending.

## Detailed plan

| Step | Deliverable | Owner | Depends on | Resources | Acceptance criteria | Failure condition |
|---|---|---|---|---:|---|---|
| 1 Evidence lock | Baseline + hash inventory + read-only audit | Ops | none | < 1 CPU-hour, < 1 GB | baseline captured; no evidence mutation | any evidence altered/lost |
| 2 Claim reconciliation | Claim-to-artifact matrix including negatives/unverified | Science | 1 | < 2 CPU-hours | every major claim labeled VERIFIED/UNVERIFIED/FAILED | unsupported claim left unlabelled |
| 3 Task-family selection | Two real-world family specs plus independence review | Science + external advisor | 2 | 1–2 weeks, low compute | families distinct, objective scoring, protected tests, leakage review signed | overlapping/synthetic-only/leaky families |
| 4 External labs | Two unaffiliated labs, agreements, conflict disclosures | Program lead | 3 draft protocol | admin time | signed agreements, conflict disclosures, separate infra plans | affiliated/undisclosed/conflicted lab |
| 5 Discovery mechanism design | Operator-grammar/search/evaluation specification | RSI engineering | 2, 3 | 1–2 weeks | mechanism emits candidate operators plus traces autonomously | requires human per-task operator writing |
| 6 Controls/ablations | A-I control implementations plus ablation harness | RSI engineering + statistics | 5 | 1 week | all controls runnable with same task/eval access | missing control or unequal budget |
| 7 Full-ledger accounting | Meter for ops/wall/tokens/$/API/energy/human time | Infra | 5 | 1 week | ledger captures all required fields and reconciles to invoices/logs | excluded cost class |
| 8 Preregistration | Frozen preregistration plus hash and timestamp | Science/statistics | 3–7 | 2–3 days | timestamped before confirmatory test access | post-hoc hypothesis/threshold change |
| 9 Sealed package | One-command fail-closed `./reproduce.sh --profile full --verify` | Infra | 5–8 | 2 weeks, 10–20 GB | clean-machine dry run verifies and executes registered protocol | manual steps/silent skips |
| 10 Governance validation | MCPGate policy tests plus adversarial bypass suite | Security | 9 | 1 week | zero unauthorized protected actions; all blocked attempts logged | any bypass succeeds |
| 11 Review/authorization | Resource, budget, safety approval | Owner | 4, 8, 9, 10 | meeting | written approval, budget cap, storage/compute confirmed | missing approval/budget/storage |
| 12 Internal confirmatory run | Signed raw ledgers and report, pass or fail | RSI engineering | 11 | 20–80 CPU-hours pilot; 50 GB | all gates measured; raw artifacts complete | missing ledger/control or threshold change |
| 13 Replication release | Package, checklist, admin protocol | Program | 12 | 1–2 days | labs can verify and run independently | package ambiguous/incomplete |
| 14 Two independent replications | Two lab reports plus signed ledgers | External labs | 13 | lab-dependent | both labs complete full protocol and reproduce result | one fails/partial/not independent |
| 15 Reconciliation | Joint discrepancy report | Science/statistics | 14 | 1 week | all deviations explained; statistics recomputed | unresolved integrity mismatch |
| 16 Final qualification | Public matrix/report only if all pass | Program lead | 15 | 1 week | ALL GATES PASSED with evidence links | any gate not PASSED |

## Resource and safety gates before execution

- At least 20 GB free disk for preparation; at least 100 GB for pilot; at least 500 GB for full campaign.
- Isolated compute; no concurrent heavy jobs.
- Explicit owner authorization for paid API/GPU/cloud spend.
- External lab budgets and independence agreements approved.
- Never delete historical evidence to satisfy a storage threshold.

## Failure policy

Any failed gate is recorded as FAILED/PARTIAL in the matrix. No "global leadership" claim may be made. Negative outcomes are preserved and published.

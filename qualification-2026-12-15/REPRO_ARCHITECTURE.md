# Sealed One-Command Reproduction Architecture (DISCOP-1)

## Goal

An unaffiliated researcher can verify, execute, and reproduce the registered analysis with one command, fail-closed.

## Primary command

```bash
./reproduce.sh --profile full --verify
```

Profiles: `verify-only`, `smoke`, `full`. `--verify` is mandatory for qualification runs.

## Fail-closed behavior

The command exits nonzero and emits PARTIAL or FAILED if any required step fails: missing authorization policy, missing signatures/manifests, dependency mismatch, test-access denial, ledger write failure, or verification mismatch. No silent skips.

## Package contents

- `src/` frozen source, commit pinned
- `env/` container digest, lockfiles, `environment.json`
- `prereg/` preregistration, hash, timestamp token
- `operators/` frozen operator specification/source and provenance
- `baselines/` strong baselines and controls A-I
- `tasks/` family specs, dev/validation schemas, protected-test access protocol
- `seeds/` fresh-seed generator and committed seed manifest
- `configs/` frozen configs
- `governance/` policy, MCPGate and authorization rules, receipt schema
- `ledgers/` signed raw run ledgers, append-only
- `analysis/` statistical scripts and preregistered decision rules
- `manifests/` SHA-256 manifest, Merkle tree, signatures
- `verifier/` offline integrity verifier plus tamper tests
- `reports/` machine-readable and human report generator
- `reproduce.sh` single entrypoint

## Execution flow

1. Verify manifest, signatures, timestamps.
2. Verify environment and dependencies.
3. Confirm authorization policy; no authorization means no execution.
4. Generate/load fresh seeds per policy.
5. Run preregistered arms, controls, ablations.
6. Write append-only signed raw ledgers per run.
7. Record full-ledger compute and cost.
8. Run statistical analysis.
9. Run tamper/integrity checks.
10. Emit `RESULT.json`, `REPORT.md`, and exit code.

## Required ledger fields per run

run_id, experiment_id, protocol_version, source_commit, environment_fingerprint, random_seed, task_family, task_id, arm, operator_id, operator_version, baseline_version, control_config_hash, raw_observations, intermediate_results, score, pass_fail, resource_metrics, api_cost_usd, tokens_in/out, human_minutes, start/end UTC, failure_reason, authorization_receipt_id, final_stats_hash, signature.

## Governance integration

`AGENT PROPOSES -> CAIN DECIDES -> MCPGATE ENFORCES -> SYSTEM EXECUTES -> EVIDENCE REMEMBERS`. The reproduce command checks an authorization receipt before protected execution and logs blocked attempts.

## Evidence classes

Integrity (hash/signature), provenance (who/when/how), statistical validity (analysis), scientific reproducibility (rerun), and independent replication (unaffiliated lab) are never conflated.

# Evidence Vault

## Included (primary artifacts)
- `evidence-lineage1/` — LINEAGE-1 publish package + bench v1 package + manifests/signature file/verifier.
- `evidence-lineage2/` — LINEAGE-2 package + included bench/materials + RFC3161 tsq/tsr + verifier.
- `evidence-lineage3/` — LINEAGE-3 package + included lineage2/bench materials + RFC3161 + verifier.
- `evidence-forensics-post-lineage3/` — post-lineage3 forensic reanalysis (post-cutoff).

## Baseline / custody evidence
- `evidence/evidence-hash-summary.json` — Dec 14 baseline: 766 files, 54,047,406,097 bytes, 0 errors.
- `evidence/BASELINE_DELTA.json` — current-vs-baseline delta.
- `evidence/BASELINE_PATH_DELTA.json` — missing/extra path lists.
- `evidence/SESSION_NOTE.md` — disclosure of user-confirmed mr02 deletion before audit.
- `evidence/EVIDENCE_CENSUS_NOTE.md` — sanitized census summary.

## Integrity model
- SHA-256 manifests/hashes: integrity of files.
- RFC-3161 timestamps (where present): time evidence for sealed artifacts.
- Offline verifiers: recomputation of declared checks.
- None of the above = AGI proof, RSI proof, or independent external replication.

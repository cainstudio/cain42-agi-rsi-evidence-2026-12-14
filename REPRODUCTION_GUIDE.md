# Reproduction Guide (local artifacts)

## 1) Verify lineage packages (no network / no private CAIN modules)
```bash
cd /root/cain-work/publish/cain42-rsi-lineage1-2026-12-14/CAIN42_RSI_LINEAGE1_2026-12-14
python3 -I verify_lineage1_offline.py

cd /root/cain-work/publish/cain42-rsi-lineage2-2026-12-15/CAIN42_RSI_LINEAGE2_2026-12-15
python3 -I verify_lineage2_offline.py

cd /root/cain-work/publish/cain42-rsi-lineage3-2026-12-15/CAIN42_RSI_LINEAGE3_2026-12-15
python3 -I verify_lineage3_offline.py
```

Expected: `VERIFY: PASS (0 errors)`.

## 2) Inspect preregistration/result hashes
- `LINEAGE1_PREREGISTRATION.json`, `LINEAGE1_RESULTS*.json`, `MERKLE_MANIFEST.json`, `SHA256SUMS.txt`
- `LINEAGE2_PREREGISTRATION.json/.tsq/.tsr`, `LINEAGE2_RESULTS.json`, `SHA256SUMS.txt/.tsq/.tsr`
- `LINEAGE3_*` equivalent files

## 3) Evidence baseline comparison (this host)
- Baseline: `/root/cain-incident-reports/20261214T194347Z/evidence-sha256-pre.txt`
- Baseline summary: `/root/cain-incident-reports/20261214T194347Z/evidence-hash-summary.json`
- Current delta: `/root/cain-audit-2026-12-15T0202Z/BASELINE_DELTA.json`

## 4) Clean-copy verification (required before public claim)
Copy publish package to a temp dir outside `/root/cain-work`, rerun verifiers, compare SHA256 manifests. Do not claim "independently replicated" from this alone.

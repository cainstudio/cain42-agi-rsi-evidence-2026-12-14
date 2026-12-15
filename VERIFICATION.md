# Verification

## Package manifest
From package root:
```bash
sha256sum -c MANIFEST.sha256
```

## Offline verifiers
```bash
python3 -I evidence-lineage1/CAIN42_RSI_LINEAGE1_2026-12-14/verify_lineage1_offline.py
python3 -I evidence-lineage2/CAIN42_RSI_LINEAGE2_2026-12-15/verify_lineage2_offline.py
python3 -I evidence-lineage3/CAIN42_RSI_LINEAGE3_2026-12-15/verify_lineage3_offline.py
```

## Observed in this audit
- LINEAGE-1: PASS (0 errors)
- LINEAGE-2: PASS (0 errors)
- LINEAGE-3: PASS (0 errors)
- Baseline sample hash recheck (50 files): 0 mismatches

## Not performed
- Full 766-file rehash (disk/time intensive; baseline preserved).
- External clean-room download test from GitHub (no public publish performed yet).
- Verification of prompt-reported E153/E154/E155/12h mission/RSI-SO-2 (artifacts missing locally).

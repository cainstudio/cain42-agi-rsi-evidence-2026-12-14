# Verifier Failure Diagnosis (2026-12-15)

## HDA-1 verifier FAIL 15/16

Prior verifier runs reported `FAIL [authenticity] frozen HDA-1 RFC 3161 timestamp verifies` and `OVERALL: FAIL (15/16)`.

Diagnosis: verifier invocation/path-layout defect, not demonstrated timestamp forgery.

- The verifier expects a repository root containing `artifacts/hda/HDA1_PREREGISTRATION.json` and `.tsr`.
- The public clone inspected here stores the corresponding timestamp material under `artifacts_hda/` (underscore, not nested path).
- Direct verification of the timestamp token with `openssl ts -verify -data <preregistration> -in <token> -CAfile <CA bundle>` returned `Verification: OK`.
- Re-running the packaged verifier with the correct root still produced 15/16 because of the published path-layout mismatch.

Conclusion: this is a packaging/path defect to fix in qualification Step 1. It does not upgrade any scientific status. The HDA-1 claims remain unconfirmed on the audited host pending a clean, path-correct verifier pass.

## SO-4 verifier execution FAIL

Prior verifier invocation failed with `FileNotFoundError` for an absent default root path.

Diagnosis: hardcoded default root defect.

- `verify_so4.py` defaults its root to an absent path.
- The script supports an environment override.
- Re-running with the correct root returned `INTEGRITY PASS` and verdict `MECHANISM_ACQUISITION_SUPPORTED_LADDER_EXTENSION_NOT_REQUIRED`.

Conclusion: this repairs the execution blocker for SO-4 verification. It does not change AGI/RSI/Level E status or add independent replication.

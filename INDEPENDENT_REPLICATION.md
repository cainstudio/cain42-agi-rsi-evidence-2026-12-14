# Independent Replication

## Current status
- **Independent external scientific replications (Class E): 0** (no unaffiliated re-implementation generating new evidence on fresh holdout seeds; two-lab Gate G5/G remains unpassed).
- **External live frozen-engine reproductions of KSR-81R (Class D): 1 signed attestation verified (`11/11`) + 1 earlier unsigned reported re-run:**
  - **2026-12-15 — Darla Brown** (Independent, unaffiliated — self-declared): `REPRODUCED` (`14/14` primary, `2/2` structural, `0` determinism mismatches over 40 seeds, `6` disclosed secondary null-control deviations, Android/Termux `aarch64`, Python 3.14.10, `775.1 s`). Ed25519 attestation (`dIj50sldHD+gXRtz8M6NHG3/z/Fo2ZamemELJPeYX7c=`) passes `11/11` in `attestation/verify_attestation.py` and cryptographically matches `Darla_Brown_DIGEST.sha256` ([Zenodo `10.5281/zenodo.25246277`](https://zenodo.org/records/25246277) · [verification record](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown)). **Archival gap:** Zenodo `25246277` currently hosts `ATTESTATION.json` and `Darla_Brown_DIGEST.sha256` only; the zip bundle (`sha256 101c43f0…`), 40 raw seed files, `EVALUATION.json`, logs, and `termux_patch.diff` are pending upload to Zenodo. Covers frozen KSR-81R only (subject to the 2026-12-15 KSR-143R equal-compute correction).
  - **2026-12-11 — Unidentified reviewer (unsigned log):** Android/Termux re-run (`40/40` seeds, `14/14` primary, `2/2` structural, `15/15` deterministic arms bit-identical) archived in [`reported_runs/2026-12-11/`](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/reported_runs/2026-12-11); not counted as verified independent.
- **Scoped offline external review (Class A/B/C):** 1 — Amanda (`1amanda-ctrl`, 2026-12-07, Ed25519, 47 deterministic offline checks; independence unverified; no live engine execution).

## What "verified" means here
- Offline verifier PASS = package's declared checks recompute on included artifacts.
- SHA256/RFC3161 = integrity/timestamp evidence.
- Neither equals independent external scientific replication.

## How an external party can replicate
1. Download this package/release in a clean environment.
2. Verify `MANIFEST.sha256`.
3. Run the three lineage offline verifiers.
4. Recompute reported metrics from raw JSON/result files.
5. Run on independent hardware and publish full logs/verifier output.
6. For stronger replication: rerun from preregistration on new sealed holdout seeds.

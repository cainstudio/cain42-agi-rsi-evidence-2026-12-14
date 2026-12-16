# CAIN-42 — Scientific Status (snapshot)

**Evidence cutoff requested:** 2026-12-14  
**Audit snapshot generated (UTC):** 2026-12-15T02:35:06Z  
**Host:** vultr (/root), read-only audit

## Mandatory status (no change justified by verified local evidence)

- **AGI:** NOT ESTABLISHED
- **RSI:** EXPERIMENTAL
- **LEVEL E:** NOT ESTABLISHED
- **External reproductions:** 1 signed and published (Darla Brown, frozen KSR-81R engine, [Zenodo 25246277](https://zenodo.org/records/25246277); run output not public yet)
- **External review:** 1 signed, paid offline review ([Amanda](https://github.com/cainstudio/cain-42-external-review-ledger), 165 checks across 100 repositories)

## What this snapshot is
A conservative, artifact-based status from evidence accessible on this host at audit time. It does **not** claim to be a complete census of all CAIN-42 nodes/repos/HuggingFace/GitHub artifacts; inaccessible sources are listed as unverified.

## Verified local evidence (this host)
- Dec 14 evidence baseline manifest exists: 766 files, 54,047,406,097 bytes, 0 hash errors (`/root/cain-incident-reports/20261214T194347Z/evidence-hash-summary.json`).
- Current metadata scan of same roots: 733 files, 32,887,788,862 bytes. Delta: -33 files / -21,159,617,235 bytes, all attributable to `/var/lib/cain42-mr02` removed earlier this session after explicit user confirmation (stopped cain-mr2-node-3 data; see `SESSION_NOTE.md`). No other baseline roots missing.
- Sample SHA-256 recheck of 50 still-present baseline files: 0 mismatches.
- Lineage publish packages present: lineage1 (77 files), lineage2 (220 files), lineage3 (233 files).
- Offline verifiers re-run:
  - `verify_lineage1_offline.py` => PASS (0 errors), outcome `B_first_order_only`.
  - `verify_lineage2_offline.py` => PASS (0 errors), final `C_COMPUTE`.
  - `verify_lineage3_offline.py` => PASS (0 errors), final `NO_EFFECT`.

## Claims reported by prompt but UNVERIFIED on this host
No primary artifacts located locally for: 12-hour LONG_HORIZON_GOVERNED_MISSION (2,142 cycles etc.), E153, E154, E155, RSI-SO-2/Stream V2. These remain **UNVERIFIED** here (not confirmed, not denied).

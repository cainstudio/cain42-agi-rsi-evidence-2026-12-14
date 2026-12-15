# Autonomous Operations (evidence-bound)

## Verified local traces
- Lineage run scripts/results/logs are present in publish packages (`run_lineage2.py`, `RUN_LOG.txt`, `LINEAGE2_RESULTS.json`, etc.).
- Offline verifiers recompute/check reported outcomes from artifacts.

## Not verified locally
The mission prompt reports a 12-hour governed mission (2,142 cycles, 2,136 useful units, 214 signed checkpoints, 327 retained memory facts, 0 failed units, 0 restarts, journal integrity verified). **No primary journal/checkpoint/memory-digest artifacts for this mission were found on this host** in `/root/cain-work/publish`, lineage dirs, or bundle ref names. Therefore these figures are **UNVERIFIED** in this package.

## Required to substantiate the 12-hour mission claim
Raw cycle records, hash-chained journal, checkpoint signatures/hashes, memory digest inputs/outputs, wall-clock proof, verifier, and clean-room replay instructions.

# Independent Replication

## Current status
**Independent external replications: 0**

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

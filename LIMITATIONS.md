# Limitations

- This audit is **host-local** to `/root` on `vultr` and cannot see Atlanta/Los Angeles internals, private repos not mirrored here, or inaccessible remotes.
- No external web/GitHub/HF census was completed in this session; public-source claims not backed by local artifacts are marked UNVERIFIED.
- One baseline evidence root (`/var/lib/cain42-mr02`, 20G) was removed earlier in this same interactive session at explicit user request; metadata/hash baseline and incident note record the delta.
- Lineage-3 verifier was run to completion here (PASS) after an earlier 120s timeout attempt; runtime can exceed 100s.
- Lineage evidence is on constructed benchmark families; external replication count is 0.
- Lineage-2/3 artifacts are dated 2026-12-15, which is after the requested 2026-12-14 cutoff; they are preserved/reported but must be labeled post-cutoff for cutoff-strict claims.
- No cryptographic signing key for Ed25519 was available locally; integrity relies on SHA-256/RFC-3161 where present.
- No claim of AGI, Level E, or independent replication is made.

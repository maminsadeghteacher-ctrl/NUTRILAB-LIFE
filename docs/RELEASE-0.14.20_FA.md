# گزارش انتشار NUTRILAB LIFE 0.14.20

تاریخ: 2026-12-18  
Platform: Windows PC desktop only  
Schema: 8

## Full Portable package
- File: NUTRILAB-LIFE-Portable-0.14.20.zip
- Size: 41,410,573 bytes
- SHA-256: e8c1927b275e531ee513e170e21d10138b85a219da7b714b908ff84db7237e3f
- ZIP integrity: PASS
- Extracted archive test: 42 script invocations, 43 PASS markers, 0 FAIL markers
- Internal SHA256SUMS verification: 316 files, 0 mismatches

The full ZIP was delivered as a conversation download artifact. It is not currently attached as a GitHub Release asset.

## Data summary
- Foundation Foods: 424 unique records.
- SR Legacy: 7,005 unique records.
- FNDDS: 5,324 unique records.
- USDA total: 12,753 unique records in 130 source shards.
- External app search index: 12,329 SR Legacy/FNDDS records in 125 gzip shards. Foundation stays in the separate 424-record first-run seed.
- Exercise library: 887 unique Free Exercise DB records.
- Persian food match dictionary: 332 curated patterns (not food records).
- Branded packaged products excluded; unknown nutrients remain unknown; Schema 8 unchanged.

## Localization quality (external index)
- curated-regex: 961
- token-translated: 5,926
- partial-token-translation: 5,442

Partial translations need manual Persian language and semantic review.

## CI
Successful GitHub Actions build: [run 50309384205](https://github.com/maminsadeghteacher-ctrl/NUTRILAB-LIFE/actions/runs/50309384205)  
Commit: [60ff5aab2ef11670660a03a296be43d68b8d3439](https://github.com/maminsadeghteacher-ctrl/NUTRILAB-LIFE/commit/60ff5aab2ef11670660a03a296be43d68b8d3439)

## Not yet accepted
- Physical Windows PC and PowerShell execution.
- Real Edge/Chrome desktop rendering and File System Access permissions.
- Keyboard/mouse and Windows DPI review.
- USB copy/run/save/backup/restore.
- Performance/memory profiling on target hardware.
- CIQUAL 2025 data import.
- Human review of all partial/token-translated Persian names.

This is a development portable release, not final 1.0 acceptance.

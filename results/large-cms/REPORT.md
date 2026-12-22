# Measured results

Run: 2026-12-22T10-45-39.926Z. Apple M5; darwin/arm64; Node v26.13.1.

Each cell is a median of 3 independent runs when complete. All successful runs passed full-content SHA-256 verification, projected-content verification, and CRUD checks.

**Scope:** local embedded engines and loopback-only native servers, synthetic fixtures, one table, no replicas or backups. PGlite is PostgreSQL in WASM, not a production PostgreSQL server. LevelDB/LMDB are key-value engines. Timings include adapter/API work and are not feature-equivalent server benchmarks.

Storage is measured after each engine’s documented maintenance and clean close. Both total footprint and growth over an empty database are reported. Physical allocation uses stat.blocks × 512 (not an invoice, and may differ with APFS compression/clones). No OS cache eviction; reads are cache-affected. RSS includes fixtures, JS/WASM runtime, and result verification; native server child memory is excluded. Sparse file logical lengths are not physical disk consumption.

## cms — 100,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 1.622 | 1.637 | 1.621 | 1.633 | 2544.1 | 290.6 | 87.4 |
| iniBase (gzip + legacy log) | 3 | 1.622 | 1.641 | 1.621 | 1.633 | 2501.0 | 296.9 | 89.0 |
| leveldb | 3 | 15.295 | 15.387 | 15.295 | 15.375 | 285.9 | 196.2 | 181.2 |
| lmdb-lz4 | 3 | 18.914 | 19.152 | 18.875 | 19.109 | 1334.2 | 150.7 | 121.5 |
| mongodb | 3 | 211.319 | 22.359 | 11.015 | 21.996 | 621.9 | 331.3 | 88.0 |
| duckdb | 3 | 48.512 | 48.762 | 48.250 | 48.500 | 921.2 | 145.5 | 18.6 |
| iniBase (plain) | 3 | 127.597 | 127.613 | 127.596 | 127.609 | 5746.6 | 259.3 | 88.1 |
| iniBase (plain + legacy log) | 3 | 127.597 | 127.617 | 127.596 | 127.609 | 5704.1 | 254.3 | 88.7 |
| sqlite | 3 | 130.539 | 130.539 | 130.531 | 130.531 | 312.0 | 97.9 | 39.2 |
| lmdb | 3 | 149.352 | 149.355 | 149.313 | 149.313 | 412.3 | 133.4 | 91.5 |
| pglite | 3 | 314.445 | 314.488 | 276.422 | 276.422 | 900.6 | 342.2 | 139.6 |
| postgresql | 3 | 315.618 | 315.668 | 276.430 | 276.430 | 505.2 | 87.7 | 17.2 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 1063.8 | 92.4 | 567.1 | 0.0 | 2534.0–2583.9 |
| iniBase (gzip + legacy log) | 1069.3 | 78.9 | 3495.1 | 0.0 | 2194.2–2566.0 |
| leveldb | 0.5 | 0.5 | 0.3 | 2.9 | 273.7–289.3 |
| lmdb-lz4 | 0.3 | 19.3 | 19.9 | 0.0 | 1333.4–1371.2 |
| mongodb | 4.7 | 19.5 | 20.3 | 149.7 | 605.6–622.5 |
| duckdb | 3.6 | 1.2 | 0.8 | 202.2 | 908.3–938.1 |
| iniBase (plain) | 752.6 | 87.5 | 528.1 | 0.0 | 5694.3–6053.6 |
| iniBase (plain + legacy log) | 765.2 | 76.4 | 2142.6 | 0.0 | 5665.1–5731.9 |
| sqlite | 0.4 | 0.6 | 0.3 | 412.6 | 310.6–323.5 |
| lmdb | 0.3 | 18.9 | 19.9 | 0.0 | 359.7–419.2 |
| pglite | 3.5 | 1.4 | 0.6 | 112.5 | 886.8–921.9 |
| postgresql | 2.3 | 1.0 | 0.5 | 109.8 | 496.5–508.4 |

## Failures (excluded from rankings)

None.

iniBase version: 3.9.4. Published package, without runtime patches.

The `inibase-log` and `inibase-gzip-log` configurations use the format-2 log through `log: true`. Plain and gzip configurations use the published package defaults. The main storage snapshot precedes updates. The five-write phases capture any maintenance triggered during those operations.

The complete samples, configuration, checksums, input sizes, churn footprints, and RSS measurements are preserved in JSON. Do not infer cloud prices or universal winners from this run.

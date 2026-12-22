# Measured results

Run: 2026-12-22T10-55-44.326Z. Apple M5; darwin/arm64; Node v26.13.1.

Each cell is a median of 3 independent runs when complete. All successful runs passed full-content SHA-256 verification, projected-content verification, and CRUD checks.

**Scope:** local embedded engines and loopback-only native servers, synthetic fixtures, one table, no replicas or backups. PGlite is PostgreSQL in WASM, not a production PostgreSQL server. LevelDB/LMDB are key-value engines. Timings include adapter/API work and are not feature-equivalent server benchmarks.

Storage is measured after each engine’s documented maintenance and clean close. Both total footprint and growth over an empty database are reported. Physical allocation uses stat.blocks × 512 (not an invoice, and may differ with APFS compression/clones). No OS cache eviction; reads are cache-affected. RSS includes fixtures, JS/WASM runtime, and result verification; native server child memory is excluded. Sparse file logical lengths are not physical disk consumption.

## cms — 100,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 1.622 | 1.637 | 1.621 | 1.633 | 2799.7 | 303.1 | 97.3 |
| leveldb | 3 | 15.295 | 15.387 | 15.295 | 15.375 | 293.4 | 217.9 | 193.4 |
| lmdb-lz4 | 3 | 18.914 | 19.199 | 18.875 | 19.156 | 1413.7 | 156.7 | 120.8 |
| mongodb | 3 | 211.342 | 22.563 | 11.038 | 22.199 | 617.5 | 337.6 | 96.4 |
| duckdb | 3 | 48.262 | 48.762 | 48.000 | 48.500 | 944.4 | 161.2 | 21.1 |
| iniBase (plain) | 3 | 127.597 | 127.613 | 127.596 | 127.609 | 5737.8 | 256.2 | 88.3 |
| sqlite | 3 | 130.539 | 130.539 | 130.531 | 130.531 | 345.8 | 111.9 | 42.4 |
| lmdb | 3 | 149.352 | 149.355 | 149.313 | 149.313 | 392.0 | 151.8 | 98.9 |
| pglite | 3 | 314.445 | 314.488 | 276.422 | 276.422 | 952.6 | 351.4 | 146.8 |
| postgresql | 3 | 315.618 | 315.668 | 276.430 | 276.430 | 516.7 | 96.7 | 20.9 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 1397.6 | 97.8 | 567.6 | 0.0 | 2545.1–3019.9 |
| leveldb | 0.6 | 0.5 | 0.2 | 2.8 | 280.7–321.0 |
| lmdb-lz4 | 0.3 | 21.0 | 18.8 | 0.0 | 1366.1–1452.7 |
| mongodb | 6.9 | 18.6 | 19.3 | 45.0 | 604.6–656.5 |
| duckdb | 4.0 | 1.8 | 0.7 | 218.5 | 895.9–1180.9 |
| iniBase (plain) | 750.1 | 85.6 | 535.9 | 0.0 | 5695.9–6791.1 |
| sqlite | 0.4 | 0.6 | 0.3 | 474.0 | 323.1–346.9 |
| lmdb | 0.3 | 19.0 | 16.9 | 0.0 | 290.9–475.2 |
| pglite | 4.2 | 1.4 | 0.8 | 116.5 | 905.0–1102.4 |
| postgresql | 2.2 | 1.1 | 0.5 | 113.6 | 510.3–678.2 |

## Failures (excluded from rankings)

None.

iniBase version: 3.9.4. Published package, without runtime patches.

The main storage snapshot precedes the update and delete phases, which include any maintenance triggered by those operations.

The complete samples, configuration, checksums, input sizes, churn footprints, and RSS measurements are preserved in JSON. Do not infer cloud prices or universal winners from this run.

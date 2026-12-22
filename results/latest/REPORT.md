# Measured results

Run: 2026-12-22T10-54-04.465Z. Apple M5; darwin/arm64; Node v26.13.1.

Each cell is a median of 3 independent runs when complete. All successful runs passed full-content SHA-256 verification, projected-content verification, and CRUD checks.

**Scope:** local embedded engines and loopback-only native servers, synthetic fixtures, one table, no replicas or backups. PGlite is PostgreSQL in WASM, not a production PostgreSQL server. LevelDB/LMDB are key-value engines. Timings include adapter/API work and are not feature-equivalent server benchmarks.

Storage is measured after each engine’s documented maintenance and clean close. Both total footprint and growth over an empty database are reported. Physical allocation uses stat.blocks × 512 (not an invoice, and may differ with APFS compression/clones). No OS cache eviction; reads are cache-affected. RSS includes fixtures, JS/WASM runtime, and result verification; native server child memory is excluded. Sparse file logical lengths are not physical disk consumption.

## cms — 1,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.017 | 0.043 | 0.016 | 0.039 | 46.2 | 7.0 | 1.9 |
| leveldb | 3 | 0.155 | 0.172 | 0.155 | 0.160 | 3.4 | 2.4 | 1.6 |
| lmdb-lz4 | 3 | 0.242 | 0.246 | 0.203 | 0.203 | 16.2 | 2.8 | 1.2 |
| mongodb | 3 | 200.519 | 0.656 | 0.215 | 0.293 | 8.3 | 5.2 | 2.2 |
| duckdb | 3 | 1.012 | 1.012 | 0.750 | 0.750 | 1.9 | 2.4 | 0.5 |
| iniBase (plain) | 3 | 1.269 | 1.285 | 1.268 | 1.281 | 42.4 | 6.4 | 1.8 |
| sqlite | 3 | 1.313 | 1.313 | 1.305 | 1.305 | 2.4 | 0.7 | 0.2 |
| lmdb | 3 | 1.477 | 1.480 | 1.438 | 1.438 | 8.3 | 2.4 | 1.0 |
| pglite | 3 | 39.391 | 39.434 | 1.367 | 1.367 | 10.1 | 4.4 | 1.5 |
| postgresql | 3 | 40.563 | 40.613 | 1.375 | 1.375 | 6.5 | 1.9 | 0.4 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 44.9 | 47.4 | 39.9 | 0.0 | 45.0–48.1 |
| leveldb | 0.6 | 0.4 | 0.2 | 1.4 | 3.2–3.4 |
| lmdb-lz4 | 0.3 | 17.9 | 19.9 | 0.0 | 15.3–16.2 |
| mongodb | 3.4 | 17.2 | 19.2 | 41.3 | 8.3–9.2 |
| duckdb | 3.8 | 0.9 | 0.8 | 3.3 | 1.9–2.1 |
| iniBase (plain) | 35.9 | 45.9 | 37.2 | 0.0 | 34.2–45.1 |
| sqlite | 0.3 | 0.3 | 0.2 | 4.2 | 2.4–2.5 |
| lmdb | 0.3 | 19.5 | 19.0 | 0.0 | 6.4–10.3 |
| pglite | 4.0 | 1.1 | 0.6 | 3.4 | 9.8–10.4 |
| postgresql | 2.2 | 0.8 | 0.5 | 3.8 | 6.4–6.5 |

## mixed — 1,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.706 | 0.730 | 0.705 | 0.727 | 65.2 | 9.9 | 1.9 |
| duckdb | 3 | 1.262 | 1.262 | 1.000 | 1.000 | 2.0 | 2.2 | 0.3 |
| iniBase (plain) | 3 | 1.271 | 1.285 | 1.270 | 1.281 | 43.2 | 6.1 | 2.4 |
| sqlite | 3 | 1.313 | 1.313 | 1.305 | 1.305 | 2.4 | 0.7 | 0.2 |
| leveldb | 3 | 1.329 | 1.348 | 1.329 | 1.336 | 2.8 | 2.3 | 1.7 |
| lmdb | 3 | 1.477 | 1.480 | 1.438 | 1.438 | 8.3 | 2.3 | 0.9 |
| lmdb-lz4 | 3 | 1.586 | 1.590 | 1.547 | 1.547 | 18.3 | 2.6 | 1.1 |
| mongodb | 3 | 201.655 | 2.965 | 1.352 | 2.602 | 10.4 | 6.1 | 1.2 |
| pglite | 3 | 39.391 | 39.434 | 1.367 | 1.367 | 10.0 | 4.5 | 1.4 |
| postgresql | 3 | 40.563 | 40.613 | 1.375 | 1.375 | 6.6 | 1.8 | 0.4 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 78.0 | 44.5 | 39.6 | 0.0 | 61.2–67.2 |
| duckdb | 2.8 | 0.9 | 0.8 | 3.8 | 2.0–2.1 |
| iniBase (plain) | 36.8 | 44.5 | 39.5 | 0.0 | 38.2–47.4 |
| sqlite | 0.2 | 0.3 | 0.2 | 4.1 | 2.4–2.5 |
| leveldb | 0.5 | 0.4 | 0.2 | 3.3 | 2.8–2.8 |
| lmdb | 0.2 | 20.1 | 19.0 | 0.0 | 8.2–9.2 |
| lmdb-lz4 | 0.2 | 17.7 | 19.0 | 0.0 | 18.3–19.3 |
| mongodb | 3.5 | 18.7 | 20.2 | 40.2 | 9.0–10.6 |
| pglite | 4.0 | 1.2 | 0.6 | 3.4 | 9.7–10.3 |
| postgresql | 2.2 | 0.8 | 0.5 | 3.6 | 6.5–6.6 |

## compact — 1,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.010 | 0.035 | 0.010 | 0.031 | 34.2 | 6.1 | 2.0 |
| sqlite | 3 | 0.051 | 0.051 | 0.043 | 0.043 | 0.7 | 0.3 | 0.2 |
| leveldb | 3 | 0.037 | 0.055 | 0.036 | 0.043 | 1.2 | 1.3 | 0.8 |
| iniBase (plain) | 3 | 0.058 | 0.074 | 0.057 | 0.070 | 33.9 | 6.1 | 1.7 |
| lmdb | 3 | 0.148 | 0.152 | 0.109 | 0.109 | 4.1 | 2.2 | 0.7 |
| lmdb-lz4 | 3 | 0.148 | 0.152 | 0.109 | 0.109 | 5.3 | 2.3 | 0.7 |
| mongodb | 3 | 200.413 | 0.488 | 0.109 | 0.125 | 7.6 | 3.2 | 1.5 |
| duckdb | 3 | 0.762 | 0.762 | 0.500 | 0.500 | 1.3 | 1.5 | 0.4 |
| pglite | 3 | 38.156 | 38.199 | 0.133 | 0.133 | 3.9 | 3.1 | 1.5 |
| postgresql | 3 | 39.329 | 39.379 | 0.141 | 0.141 | 3.9 | 1.5 | 0.4 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 38.4 | 50.5 | 37.5 | 0.0 | 25.9–40.8 |
| sqlite | 0.2 | 0.3 | 0.2 | 0.4 | 0.7–0.7 |
| leveldb | 0.3 | 0.3 | 0.2 | 0.5 | 1.2–1.2 |
| iniBase (plain) | 31.4 | 49.5 | 39.1 | 0.0 | 26.9–36.1 |
| lmdb | 0.3 | 12.3 | 12.9 | 0.0 | 3.8–5.7 |
| lmdb-lz4 | 0.2 | 16.2 | 16.0 | 0.0 | 3.7–5.4 |
| mongodb | 3.1 | 17.6 | 20.3 | 38.4 | 7.3–9.0 |
| duckdb | 3.2 | 0.9 | 0.7 | 1.8 | 1.3–1.3 |
| pglite | 3.2 | 1.1 | 0.7 | 2.7 | 3.8–3.9 |
| postgresql | 1.9 | 0.8 | 0.5 | 3.2 | 3.8–3.9 |

## cms — 10,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.161 | 0.188 | 0.161 | 0.184 | 274.5 | 34.2 | 11.8 |
| leveldb | 3 | 1.528 | 1.555 | 1.528 | 1.543 | 29.1 | 20.0 | 18.7 |
| lmdb-lz4 | 3 | 2.023 | 2.027 | 1.984 | 1.984 | 135.3 | 16.0 | 12.9 |
| mongodb | 3 | 201.819 | 2.848 | 1.516 | 2.484 | 62.8 | 38.4 | 8.4 |
| duckdb | 3 | 3.012 | 3.012 | 2.750 | 2.750 | 15.5 | 13.5 | 2.2 |
| iniBase (plain) | 3 | 12.722 | 12.738 | 12.722 | 12.734 | 280.0 | 29.4 | 8.8 |
| sqlite | 3 | 13.063 | 13.063 | 13.055 | 13.055 | 31.4 | 7.8 | 3.5 |
| lmdb | 3 | 14.367 | 14.371 | 14.328 | 14.328 | 49.2 | 14.5 | 10.3 |
| pglite | 3 | 67.305 | 67.348 | 29.281 | 29.281 | 98.3 | 42.5 | 11.5 |
| postgresql | 3 | 68.477 | 68.527 | 29.290 | 29.289 | 49.9 | 10.2 | 3.3 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 148.7 | 53.4 | 81.4 | 0.0 | 271.0–283.1 |
| leveldb | 1.1 | 0.6 | 0.2 | 3.0 | 28.9–31.4 |
| lmdb-lz4 | 0.3 | 19.6 | 19.0 | 0.0 | 131.2–139.8 |
| mongodb | 4.8 | 19.1 | 19.3 | 154.3 | 62.5–65.2 |
| duckdb | 3.1 | 0.9 | 0.7 | 20.1 | 15.3–16.0 |
| iniBase (plain) | 119.5 | 51.3 | 76.4 | 0.0 | 278.3–284.2 |
| sqlite | 0.3 | 0.4 | 0.2 | 42.4 | 31.3–31.4 |
| lmdb | 0.3 | 18.9 | 19.0 | 0.0 | 48.2–49.2 |
| pglite | 3.5 | 1.3 | 0.6 | 16.2 | 91.8–101.0 |
| postgresql | 2.5 | 0.9 | 0.5 | 15.1 | 49.6–54.8 |

## mixed — 10,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| duckdb | 3 | 7.012 | 7.012 | 6.750 | 6.750 | 15.5 | 13.0 | 2.9 |
| iniBase (gzip) | 3 | 7.049 | 7.074 | 7.048 | 7.070 | 510.1 | 61.8 | 9.3 |
| iniBase (plain) | 3 | 12.733 | 12.750 | 12.732 | 12.746 | 287.3 | 29.1 | 9.5 |
| sqlite | 3 | 13.063 | 13.063 | 13.055 | 13.055 | 32.7 | 6.8 | 4.9 |
| leveldb | 3 | 13.306 | 13.324 | 13.305 | 13.313 | 32.7 | 18.8 | 18.5 |
| lmdb | 3 | 14.367 | 14.371 | 14.328 | 14.328 | 50.8 | 13.6 | 9.9 |
| lmdb-lz4 | 3 | 15.758 | 15.762 | 15.719 | 15.719 | 168.9 | 15.1 | 10.8 |
| mongodb | 3 | 213.920 | 26.684 | 13.616 | 26.320 | 78.7 | 42.4 | 11.9 |
| pglite | 3 | 67.305 | 67.348 | 29.281 | 29.281 | 97.7 | 42.2 | 14.3 |
| postgresql | 3 | 68.477 | 68.527 | 29.290 | 29.289 | 51.7 | 9.7 | 1.8 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| duckdb | 4.4 | 0.9 | 0.8 | 17.6 | 15.0–16.1 |
| iniBase (gzip) | 442.2 | 54.4 | 77.4 | 0.0 | 506.0–512.2 |
| iniBase (plain) | 119.8 | 55.3 | 83.9 | 0.0 | 278.2–341.1 |
| sqlite | 0.3 | 0.4 | 0.2 | 44.5 | 31.3–33.0 |
| leveldb | 0.6 | 0.5 | 0.2 | 12.6 | 32.1–34.0 |
| lmdb | 0.3 | 19.8 | 19.0 | 0.0 | 49.3–51.2 |
| lmdb-lz4 | 0.3 | 17.8 | 19.1 | 0.0 | 168.1–178.8 |
| mongodb | 4.0 | 18.6 | 18.9 | 153.7 | 75.4–83.6 |
| pglite | 3.7 | 1.4 | 0.7 | 17.3 | 95.8–100.2 |
| postgresql | 3.2 | 0.9 | 0.5 | 15.6 | 49.7–53.1 |

## compact — 10,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.096 | 0.121 | 0.095 | 0.117 | 246.0 | 25.2 | 9.1 |
| leveldb | 3 | 0.357 | 0.375 | 0.357 | 0.363 | 8.1 | 9.0 | 6.7 |
| sqlite | 3 | 0.438 | 0.438 | 0.430 | 0.430 | 5.8 | 3.3 | 1.7 |
| iniBase (plain) | 3 | 0.610 | 0.629 | 0.610 | 0.625 | 240.0 | 24.6 | 8.5 |
| duckdb | 3 | 0.762 | 0.762 | 0.500 | 0.500 | 9.0 | 6.2 | 3.0 |
| lmdb | 3 | 1.023 | 1.027 | 0.984 | 0.984 | 41.3 | 9.5 | 7.2 |
| lmdb-lz4 | 3 | 1.023 | 1.027 | 0.984 | 0.984 | 39.2 | 10.0 | 7.0 |
| mongodb | 3 | 200.773 | 1.176 | 0.469 | 0.813 | 56.2 | 16.1 | 7.4 |
| pglite | 3 | 39.008 | 39.051 | 0.984 | 0.984 | 31.0 | 27.6 | 11.4 |
| postgresql | 3 | 40.180 | 40.230 | 0.993 | 0.992 | 25.7 | 5.9 | 3.2 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 99.6 | 53.4 | 82.1 | 0.0 | 241.1–246.2 |
| leveldb | 0.4 | 0.4 | 0.2 | 2.5 | 8.0–8.5 |
| sqlite | 0.3 | 0.4 | 0.2 | 1.9 | 5.5–5.8 |
| iniBase (plain) | 94.4 | 53.3 | 78.7 | 0.0 | 234.0–246.0 |
| duckdb | 3.2 | 1.0 | 0.7 | 4.3 | 8.9–9.5 |
| lmdb | 0.2 | 19.5 | 19.9 | 0.0 | 39.2–50.2 |
| lmdb-lz4 | 0.2 | 20.2 | 19.9 | 0.0 | 38.2–40.2 |
| mongodb | 4.7 | 19.1 | 20.2 | 40.2 | 48.6–62.3 |
| pglite | 3.9 | 1.4 | 0.7 | 9.9 | 30.8–34.5 |
| postgresql | 2.4 | 0.9 | 0.6 | 11.9 | 24.6–25.9 |

## Failures (excluded from rankings)

None.

iniBase version: 3.9.4. Published package, without runtime patches.

The main storage snapshot precedes the update and delete phases, which include any maintenance triggered by those operations.

The complete samples, configuration, checksums, input sizes, churn footprints, and RSS measurements are preserved in JSON. Do not infer cloud prices or universal winners from this run.

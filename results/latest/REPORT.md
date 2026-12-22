# Measured results

Run: 2026-12-22T10-43-26.372Z. Apple M5; darwin/arm64; Node v26.13.1.

Each cell is a median of 3 independent runs when complete. All successful runs passed full-content SHA-256 verification, projected-content verification, and CRUD checks.

**Scope:** local embedded engines and loopback-only native servers, synthetic fixtures, one table, no replicas or backups. PGlite is PostgreSQL in WASM, not a production PostgreSQL server. LevelDB/LMDB are key-value engines. Timings include adapter/API work and are not feature-equivalent server benchmarks.

Storage is measured after each engine’s documented maintenance and clean close. Both total footprint and growth over an empty database are reported. Physical allocation uses stat.blocks × 512 (not an invoice, and may differ with APFS compression/clones). No OS cache eviction; reads are cache-affected. RSS includes fixtures, JS/WASM runtime, and result verification; native server child memory is excluded. Sparse file logical lengths are not physical disk consumption.

## cms — 1,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.017 | 0.043 | 0.016 | 0.039 | 45.0 | 7.0 | 1.9 |
| iniBase (gzip + legacy log) | 3 | 0.017 | 0.047 | 0.016 | 0.039 | 44.2 | 7.1 | 2.0 |
| leveldb | 3 | 0.155 | 0.172 | 0.155 | 0.160 | 3.2 | 2.5 | 1.7 |
| lmdb-lz4 | 3 | 0.242 | 0.246 | 0.203 | 0.203 | 16.3 | 2.7 | 1.2 |
| mongodb | 3 | 200.562 | 0.703 | 0.215 | 0.293 | 8.1 | 5.3 | 2.3 |
| duckdb | 3 | 1.012 | 1.012 | 0.750 | 0.750 | 1.9 | 2.1 | 1.0 |
| iniBase (plain) | 3 | 1.269 | 1.285 | 1.268 | 1.281 | 42.0 | 6.2 | 1.8 |
| iniBase (plain + legacy log) | 3 | 1.269 | 1.289 | 1.268 | 1.281 | 40.4 | 7.0 | 1.9 |
| sqlite | 3 | 1.313 | 1.313 | 1.305 | 1.305 | 2.5 | 0.8 | 0.2 |
| lmdb | 3 | 1.477 | 1.480 | 1.438 | 1.438 | 7.3 | 2.4 | 0.9 |
| pglite | 3 | 39.391 | 39.434 | 1.367 | 1.367 | 10.0 | 4.5 | 1.5 |
| postgresql | 3 | 40.563 | 40.613 | 1.375 | 1.375 | 6.7 | 2.0 | 0.4 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 45.9 | 46.4 | 38.5 | 0.0 | 43.2–45.2 |
| iniBase (gzip + legacy log) | 48.0 | 36.4 | 177.1 | 0.0 | 40.5–49.4 |
| leveldb | 0.6 | 0.4 | 0.2 | 1.4 | 3.1–3.2 |
| lmdb-lz4 | 0.3 | 18.8 | 18.0 | 0.0 | 15.3–16.3 |
| mongodb | 3.5 | 18.7 | 19.2 | 42.9 | 8.1–10.5 |
| duckdb | 3.2 | 0.9 | 0.8 | 3.2 | 1.9–1.9 |
| iniBase (plain) | 36.8 | 49.0 | 38.7 | 0.0 | 41.2–43.1 |
| iniBase (plain + legacy log) | 39.8 | 34.5 | 166.1 | 0.0 | 38.5–45.5 |
| sqlite | 0.3 | 0.3 | 0.2 | 4.3 | 2.5–2.5 |
| lmdb | 0.3 | 18.8 | 18.9 | 0.0 | 7.3–8.2 |
| pglite | 4.1 | 1.3 | 0.7 | 3.4 | 9.7–10.3 |
| postgresql | 2.2 | 0.9 | 0.5 | 3.7 | 6.5–6.7 |

## mixed — 1,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.706 | 0.730 | 0.705 | 0.727 | 63.2 | 10.0 | 1.7 |
| iniBase (gzip + legacy log) | 3 | 0.706 | 0.734 | 0.705 | 0.727 | 66.5 | 10.6 | 2.0 |
| duckdb | 3 | 1.262 | 1.262 | 1.000 | 1.000 | 1.9 | 2.1 | 0.3 |
| iniBase (plain) | 3 | 1.271 | 1.285 | 1.270 | 1.281 | 40.1 | 6.5 | 1.8 |
| iniBase (plain + legacy log) | 3 | 1.271 | 1.289 | 1.270 | 1.281 | 38.6 | 6.5 | 1.8 |
| sqlite | 3 | 1.313 | 1.313 | 1.305 | 1.305 | 2.5 | 0.8 | 0.2 |
| leveldb | 3 | 1.329 | 1.348 | 1.329 | 1.336 | 2.9 | 2.3 | 1.6 |
| lmdb | 3 | 1.477 | 1.480 | 1.438 | 1.438 | 8.3 | 2.3 | 1.0 |
| lmdb-lz4 | 3 | 1.586 | 1.590 | 1.547 | 1.547 | 19.2 | 2.7 | 1.1 |
| mongodb | 3 | 201.655 | 2.965 | 1.352 | 2.602 | 9.6 | 6.1 | 1.5 |
| pglite | 3 | 39.391 | 39.434 | 1.367 | 1.367 | 10.4 | 4.6 | 1.6 |
| postgresql | 3 | 40.563 | 40.613 | 1.375 | 1.375 | 6.5 | 1.8 | 0.4 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 79.1 | 46.4 | 39.8 | 0.0 | 63.1–68.1 |
| iniBase (gzip + legacy log) | 82.2 | 35.4 | 292.9 | 0.0 | 63.6–66.6 |
| duckdb | 2.9 | 0.9 | 0.8 | 3.8 | 1.8–2.0 |
| iniBase (plain) | 38.0 | 44.5 | 40.2 | 0.0 | 39.1–45.1 |
| iniBase (plain + legacy log) | 39.5 | 36.9 | 163.7 | 0.0 | 38.5–45.6 |
| sqlite | 0.2 | 0.3 | 0.2 | 4.3 | 2.4–2.6 |
| leveldb | 0.5 | 0.4 | 0.2 | 3.3 | 2.8–2.9 |
| lmdb | 0.2 | 19.9 | 19.0 | 0.0 | 6.3–8.5 |
| lmdb-lz4 | 0.2 | 16.3 | 18.9 | 0.0 | 18.3–19.2 |
| mongodb | 3.4 | 19.0 | 20.3 | 44.3 | 9.0–9.9 |
| pglite | 4.0 | 1.2 | 0.6 | 3.6 | 10.3–10.7 |
| postgresql | 2.2 | 0.9 | 0.5 | 3.8 | 6.4–6.9 |

## compact — 1,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.010 | 0.035 | 0.010 | 0.031 | 42.9 | 6.5 | 1.9 |
| iniBase (gzip + legacy log) | 3 | 0.011 | 0.039 | 0.010 | 0.031 | 38.6 | 6.4 | 2.3 |
| sqlite | 3 | 0.051 | 0.051 | 0.043 | 0.043 | 0.6 | 0.3 | 0.2 |
| leveldb | 3 | 0.037 | 0.055 | 0.036 | 0.043 | 1.2 | 1.3 | 0.7 |
| iniBase (plain) | 3 | 0.058 | 0.074 | 0.057 | 0.070 | 41.1 | 6.1 | 1.7 |
| iniBase (plain + legacy log) | 3 | 0.058 | 0.078 | 0.057 | 0.070 | 37.3 | 6.6 | 2.0 |
| lmdb | 3 | 0.148 | 0.152 | 0.109 | 0.109 | 7.2 | 2.3 | 0.7 |
| lmdb-lz4 | 3 | 0.148 | 0.152 | 0.109 | 0.109 | 5.4 | 2.4 | 0.7 |
| mongodb | 3 | 200.413 | 0.488 | 0.109 | 0.125 | 7.8 | 3.1 | 1.1 |
| duckdb | 3 | 0.762 | 0.762 | 0.500 | 0.500 | 1.4 | 1.6 | 0.5 |
| pglite | 3 | 38.156 | 38.199 | 0.133 | 0.133 | 3.7 | 3.2 | 1.4 |
| postgresql | 3 | 39.329 | 39.379 | 0.141 | 0.141 | 3.9 | 1.5 | 0.4 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 39.2 | 52.8 | 40.3 | 0.0 | 40.9–45.0 |
| iniBase (gzip + legacy log) | 42.2 | 36.9 | 153.5 | 0.0 | 37.1–40.1 |
| sqlite | 0.2 | 0.3 | 0.2 | 0.5 | 0.6–0.8 |
| leveldb | 0.4 | 0.3 | 0.2 | 0.6 | 1.2–1.2 |
| iniBase (plain) | 32.9 | 49.1 | 40.4 | 0.0 | 35.9–44.0 |
| iniBase (plain + legacy log) | 35.8 | 38.4 | 151.1 | 0.0 | 37.2–42.0 |
| lmdb | 0.2 | 18.6 | 19.9 | 0.0 | 7.2–10.3 |
| lmdb-lz4 | 0.3 | 18.1 | 19.0 | 0.0 | 5.3–6.2 |
| mongodb | 3.1 | 18.4 | 19.3 | 42.3 | 7.2–8.2 |
| duckdb | 3.5 | 1.0 | 0.8 | 1.9 | 1.3–1.9 |
| pglite | 3.3 | 1.1 | 0.9 | 2.8 | 3.7–4.0 |
| postgresql | 2.0 | 0.8 | 0.5 | 3.3 | 3.9–3.9 |

## cms — 10,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.161 | 0.188 | 0.161 | 0.184 | 280.4 | 34.4 | 8.4 |
| iniBase (gzip + legacy log) | 3 | 0.161 | 0.191 | 0.161 | 0.184 | 264.0 | 34.4 | 12.0 |
| leveldb | 3 | 1.528 | 1.555 | 1.528 | 1.543 | 29.9 | 19.7 | 19.0 |
| lmdb-lz4 | 3 | 2.023 | 2.027 | 1.984 | 1.984 | 139.1 | 16.0 | 12.9 |
| mongodb | 3 | 201.819 | 2.848 | 1.516 | 2.484 | 62.8 | 37.5 | 9.3 |
| duckdb | 3 | 3.012 | 3.012 | 2.750 | 2.750 | 16.5 | 13.4 | 1.9 |
| iniBase (plain) | 3 | 12.722 | 12.738 | 12.722 | 12.734 | 269.2 | 29.6 | 9.0 |
| iniBase (plain + legacy log) | 3 | 12.722 | 12.742 | 12.722 | 12.734 | 280.1 | 30.0 | 9.1 |
| sqlite | 3 | 13.063 | 13.063 | 13.055 | 13.055 | 31.9 | 7.9 | 3.4 |
| lmdb | 3 | 14.367 | 14.371 | 14.328 | 14.328 | 49.2 | 14.7 | 10.6 |
| pglite | 3 | 67.305 | 67.348 | 29.281 | 29.281 | 93.5 | 42.6 | 12.3 |
| postgresql | 3 | 68.477 | 68.527 | 29.290 | 29.289 | 50.3 | 10.5 | 3.2 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 151.8 | 54.4 | 77.7 | 0.0 | 276.1–283.0 |
| iniBase (gzip + legacy log) | 151.4 | 40.5 | 448.4 | 0.0 | 260.6–265.4 |
| leveldb | 1.1 | 0.4 | 0.2 | 3.1 | 29.2–30.4 |
| lmdb-lz4 | 0.3 | 19.3 | 19.9 | 0.0 | 136.3–140.2 |
| mongodb | 4.0 | 19.1 | 20.1 | 148.5 | 62.8–64.4 |
| duckdb | 3.1 | 0.9 | 0.8 | 20.0 | 16.1–16.6 |
| iniBase (plain) | 121.0 | 53.3 | 78.9 | 0.0 | 269.2–303.2 |
| iniBase (plain + legacy log) | 122.9 | 41.3 | 322.1 | 0.0 | 274.2–289.2 |
| sqlite | 0.4 | 0.3 | 0.2 | 42.3 | 31.5–33.3 |
| lmdb | 0.3 | 19.7 | 18.9 | 0.0 | 48.2–51.1 |
| pglite | 3.6 | 1.4 | 0.7 | 16.8 | 90.2–101.1 |
| postgresql | 2.5 | 0.9 | 0.5 | 15.1 | 50.2–52.1 |

## mixed — 10,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| duckdb | 3 | 7.012 | 7.012 | 6.750 | 6.750 | 14.9 | 13.6 | 2.9 |
| iniBase (gzip) | 3 | 7.049 | 7.074 | 7.048 | 7.070 | 523.1 | 61.6 | 9.3 |
| iniBase (gzip + legacy log) | 3 | 7.049 | 7.078 | 7.048 | 7.070 | 511.5 | 61.3 | 9.7 |
| iniBase (plain) | 3 | 12.733 | 12.750 | 12.732 | 12.746 | 285.2 | 28.2 | 8.8 |
| iniBase (plain + legacy log) | 3 | 12.733 | 12.754 | 12.732 | 12.746 | 273.2 | 29.3 | 9.1 |
| sqlite | 3 | 13.063 | 13.063 | 13.055 | 13.055 | 32.1 | 6.6 | 4.9 |
| leveldb | 3 | 13.306 | 13.324 | 13.305 | 13.313 | 31.4 | 18.3 | 15.4 |
| lmdb | 3 | 14.367 | 14.371 | 14.328 | 14.328 | 50.1 | 13.5 | 10.2 |
| lmdb-lz4 | 3 | 15.758 | 15.762 | 15.719 | 15.719 | 170.0 | 14.4 | 10.5 |
| mongodb | 3 | 213.874 | 26.637 | 13.570 | 26.273 | 78.1 | 46.2 | 10.7 |
| pglite | 3 | 67.305 | 67.348 | 29.281 | 29.281 | 93.6 | 36.1 | 14.4 |
| postgresql | 3 | 68.477 | 68.527 | 29.290 | 29.289 | 49.0 | 8.9 | 1.8 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| duckdb | 4.6 | 1.0 | 0.8 | 18.4 | 14.6–15.7 |
| iniBase (gzip) | 433.9 | 55.4 | 78.2 | 0.0 | 518.1–577.3 |
| iniBase (gzip + legacy log) | 440.4 | 41.4 | 1564.8 | 0.0 | 506.1–519.2 |
| iniBase (plain) | 118.3 | 51.4 | 76.8 | 0.0 | 276.2–344.1 |
| iniBase (plain + legacy log) | 119.5 | 45.4 | 327.6 | 0.0 | 270.2–279.2 |
| sqlite | 0.4 | 0.4 | 0.2 | 42.9 | 31.9–32.3 |
| leveldb | 0.5 | 0.5 | 0.2 | 11.9 | 31.0–31.6 |
| lmdb | 0.3 | 19.8 | 20.0 | 0.0 | 49.3–50.2 |
| lmdb-lz4 | 0.3 | 19.2 | 19.0 | 0.0 | 168.8–173.0 |
| mongodb | 5.4 | 17.7 | 19.3 | 148.7 | 74.8–83.6 |
| pglite | 3.9 | 1.4 | 0.7 | 16.9 | 93.4–95.3 |
| postgresql | 2.7 | 0.9 | 0.5 | 15.0 | 48.1–49.4 |

## compact — 10,000 records

| Engine | Runs | Total MiB | Allocated MiB | Growth logical MiB | Growth allocated MiB | Insert ms | Full read ms | Projection ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iniBase (gzip) | 3 | 0.096 | 0.121 | 0.095 | 0.117 | 227.9 | 23.8 | 8.5 |
| iniBase (gzip + legacy log) | 3 | 0.096 | 0.125 | 0.095 | 0.117 | 232.2 | 24.3 | 8.9 |
| leveldb | 3 | 0.357 | 0.375 | 0.357 | 0.363 | 8.1 | 8.9 | 6.6 |
| sqlite | 3 | 0.438 | 0.438 | 0.430 | 0.430 | 5.5 | 3.2 | 1.6 |
| iniBase (plain) | 3 | 0.610 | 0.629 | 0.610 | 0.625 | 247.2 | 24.2 | 8.7 |
| iniBase (plain + legacy log) | 3 | 0.610 | 0.633 | 0.610 | 0.625 | 223.2 | 24.6 | 8.7 |
| duckdb | 3 | 0.762 | 0.762 | 0.500 | 0.500 | 9.3 | 6.2 | 2.2 |
| lmdb | 3 | 1.023 | 1.027 | 0.984 | 0.984 | 41.2 | 9.9 | 5.8 |
| lmdb-lz4 | 3 | 1.023 | 1.027 | 0.984 | 0.984 | 39.2 | 9.5 | 6.9 |
| mongodb | 3 | 200.773 | 1.176 | 0.469 | 0.813 | 54.3 | 15.7 | 9.4 |
| pglite | 3 | 39.008 | 39.051 | 0.984 | 0.984 | 29.6 | 27.3 | 11.4 |
| postgresql | 3 | 40.180 | 40.230 | 0.993 | 0.992 | 24.7 | 5.8 | 3.0 |

| Engine | 20 lookups ms | 5 updates ms | 5 deletes ms | Maintenance ms | Insert min–max ms |
|---|---:|---:|---:|---:|---:|
| iniBase (gzip) | 95.8 | 53.4 | 82.4 | 0.0 | 196.4–277.1 |
| iniBase (gzip + legacy log) | 100.8 | 40.4 | 231.5 | 0.0 | 203.0–282.1 |
| leveldb | 0.4 | 0.4 | 0.2 | 2.5 | 8.1–8.6 |
| sqlite | 0.3 | 0.4 | 0.2 | 1.8 | 5.5–5.6 |
| iniBase (plain) | 97.4 | 55.4 | 80.9 | 0.0 | 228.4–266.0 |
| iniBase (plain + legacy log) | 99.1 | 42.9 | 221.6 | 0.0 | 192.0–231.2 |
| duckdb | 3.4 | 1.0 | 0.9 | 4.5 | 8.8–10.0 |
| lmdb | 0.2 | 18.9 | 18.9 | 0.0 | 41.1–42.2 |
| lmdb-lz4 | 0.2 | 18.8 | 20.0 | 0.0 | 37.1–40.2 |
| mongodb | 3.7 | 18.4 | 20.4 | 41.5 | 51.7–56.7 |
| pglite | 3.9 | 1.4 | 0.8 | 9.7 | 29.6–29.6 |
| postgresql | 2.4 | 0.9 | 0.5 | 11.7 | 24.4–25.3 |

## Failures (excluded from rankings)

None.

iniBase version: 3.9.4. Published package, without runtime patches.

The `inibase-log` and `inibase-gzip-log` configurations use the format-2 log through `log: true`. Plain and gzip configurations use the published package defaults. The main storage snapshot precedes updates. The five-write phases capture any maintenance triggered during those operations.

The complete samples, configuration, checksums, input sizes, churn footprints, and RSS measurements are preserved in JSON. Do not infer cloud prices or universal winners from this run.

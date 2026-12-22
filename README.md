# iniContent database benchmarks

Storage and operation timings for eight database engines across three synthetic datasets, using published **iniBase 3.9.4**. All twelve configurations are rerun on the same Apple M5 host, with full durability and independent data verification. The 1,000/10,000-record matrix and the 100,000-record CMS matrix were collected sequentially. All **252 trials passed verification**.

[1,000- and 10,000-record results](results/latest/REPORT.md) · [100,000-record CMS results](results/large-cms/REPORT.md) · [Methodology](METHODOLOGY.md)

## 100,000-record CMS results

[![Allocated disk usage by engine for 100,000 synthetic CMS records](results/large-cms/storage.png)](results/large-cms/REPORT.md)

Medians of three trials per configuration. Times are totals in milliseconds. Disk usage is measured after bulk loading, maintenance and close, before updates and deletes.

| Configuration | Insert 100k | Full read 100k | Projection 100k | 20 key lookups | 5 updates | 5 deletes | Allocated MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| iniBase (plain) | 5,746.598 | 259.278 | 88.103 | 752.613 | 87.481 | 528.136 | 127.613 |
| iniBase (gzip) | 2,544.124 | 290.571 | 87.413 | 1,063.811 | 92.425 | 567.113 | 1.637 |
| iniBase (plain + legacy log) | 5,704.143 | 254.320 | 88.734 | 765.212 | 76.353 | 2,142.585 | 127.617 |
| iniBase (gzip + legacy log) | 2,501.030 | 296.931 | 88.967 | 1,069.275 | 78.898 | 3,495.064 | 1.641 |
| SQLite | 312.033 | 97.915 | 39.175 | 0.391 | 0.624 | 0.303 | 130.539 |
| DuckDB | 921.172 | 145.494 | 18.633 | 3.594 | 1.182 | 0.787 | 48.762 |
| PGlite | 900.565 | 342.195 | 139.617 | 3.498 | 1.423 | 0.607 | 314.488 |
| LevelDB | 285.936 | 196.201 | 181.225 | 0.542 | 0.501 | 0.316 | 15.387 |
| LMDB | 412.288 | 133.354 | 91.488 | 0.308 | 18.943 | 19.896 | 149.355 |
| LMDB LZ4 | 1,334.176 | 150.665 | 121.503 | 0.329 | 19.325 | 19.936 | 19.152 |
| PostgreSQL | 505.204 | 87.677 | 17.226 | 2.258 | 1.044 | 0.470 | 315.668 |
| MongoDB | 621.879 | 331.279 | 88.004 | 4.705 | 19.451 | 20.258 | 22.359 |

Plain and gzip iniBase tables use the release defaults, including automatic incremental writes for eligible mutations. The legacy-log rows use the format-2 compatibility path. Each update and delete commits separately. The totals include any maintenance triggered during those operations.

iniBase filters on the application `seq` field, while the other engines use their native primary keys. Read timings are affected by the filesystem cache. Native server footprints include dedicated cluster overhead.

[Raw CMS samples](results/large-cms/results.json) · [CMS run environments](results/large-cms/environment.json) · [CMS CSV](results/large-cms/summary.csv)

## Storage across datasets

[![Allocated disk usage by engine at 10,000 records for CMS, mixed and compact fixtures](results/latest/storage.png)](results/latest/REPORT.md)

The full matrix covers 1,000 and 10,000 records. The CMS fixture contains repetitive HTML, the mixed fixture uses high-entropy text, and the compact fixture uses short records. The report includes timings, allocated and logical disk sizes, and growth over the empty baseline.

[Raw matrix samples](results/latest/results.json) · [Matrix run environments](results/latest/environment.json) · [Matrix CSV](results/latest/summary.csv)

## Reproduce the benchmarks

Requires Node 22.13 or newer, npm, and the Unix tools used by iniBase. The package lock pins the published package. The runs use fresh directories, full durability, disabled iniBase query caching, and batches of up to 1,000 records. Each trial verifies the full dataset, projection, lookups, updates, and remaining records after deletion.

```sh
npm ci
npm test
npm run bench -- --output=.work/fresh-matrix
npm run bench -- --rows=100000 --profiles=cms --output=.work/fresh-cms
npm run verify -- .work/fresh-matrix
npm run verify -- .work/fresh-cms
```

Recreate the figures with Python 3.9 or newer and the pinned dependencies.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements-figures.txt
.venv/bin/python src/figures.py .work/fresh-matrix
.venv/bin/python src/figures.py .work/fresh-cms
```

The [previous 3.9.0 comparison](https://github.com/inicontent/benchmarks/tree/e4e5cfcbee2f8d77b79dd7209bf6d795472292de) preserves the refresh with archived competitor samples, including its raw results and methodology.

## Three-engine qualification

A separate qualification ran 81 verified trials across iniBase, SQLite, and PostgreSQL on three synthetic datasets and three record counts. It measures committed update and delete latency and allocated disk usage after the mixed workload.

[Qualification report](https://github.com/inicontent/inibase/blob/315a74652999fac8af085606cdda62ca989bcb61/benchmark/results/automatic-deltas-20261101/REPORT.md) · [Raw results](https://github.com/inicontent/inibase/tree/315a74652999fac8af085606cdda62ca989bcb61/benchmark/results/automatic-deltas-20261101/qualified) · [Reproduction script](https://github.com/inicontent/inibase/blob/315a74652999fac8af085606cdda62ca989bcb61/benchmark/results/automatic-deltas-20261101/REPRODUCE.sh)

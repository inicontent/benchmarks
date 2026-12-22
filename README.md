# iniContent database benchmarks

Storage and operation timings for eight database engines across three synthetic datasets, using published **iniBase 3.9.4**. All ten configurations are rerun on the same Apple M5 host, with full durability and independent data verification. The 1,000/10,000-record matrix and the 100,000-record CMS matrix were collected sequentially. All **210 trials passed verification**.

[1,000- and 10,000-record results](results/latest/REPORT.md) · [100,000-record CMS results](results/large-cms/REPORT.md) · [Methodology](METHODOLOGY.md)

## 100,000-record CMS results

[![Allocated disk usage by engine for 100,000 synthetic CMS records](results/large-cms/storage.png)](results/large-cms/REPORT.md)

Medians of three trials per configuration. Times are totals in milliseconds. Disk usage is measured after bulk loading, maintenance and close, before updates and deletes.

| Configuration | Insert 100k | Full read 100k | Projection 100k | 20 key lookups | 5 updates | 5 deletes | Allocated MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| iniBase (plain) | 5,737.825 | 256.242 | 88.310 | 750.050 | 85.552 | 535.880 | 127.613 |
| iniBase (gzip) | 2,799.709 | 303.076 | 97.344 | 1,397.637 | 97.793 | 567.630 | 1.637 |
| SQLite | 345.781 | 111.858 | 42.422 | 0.421 | 0.649 | 0.288 | 130.539 |
| DuckDB | 944.380 | 161.233 | 21.086 | 3.952 | 1.767 | 0.727 | 48.762 |
| PGlite | 952.609 | 351.381 | 146.824 | 4.219 | 1.363 | 0.771 | 314.488 |
| LevelDB | 293.439 | 217.865 | 193.421 | 0.641 | 0.509 | 0.230 | 15.387 |
| LMDB | 392.034 | 151.773 | 98.872 | 0.323 | 18.976 | 16.868 | 149.355 |
| LMDB LZ4 | 1,413.725 | 156.735 | 120.835 | 0.331 | 21.041 | 18.826 | 19.199 |
| PostgreSQL | 516.746 | 96.744 | 20.928 | 2.181 | 1.055 | 0.462 | 315.668 |
| MongoDB | 617.502 | 337.614 | 96.413 | 6.872 | 18.638 | 19.274 | 22.562 |

Plain and gzip iniBase tables use the release defaults, including automatic incremental writes for eligible mutations. Each update and delete commits separately. The totals include any maintenance triggered during those operations.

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

## Three-engine qualification

A separate qualification ran 81 verified trials across iniBase, SQLite, and PostgreSQL on three synthetic datasets and three record counts. It measures committed update and delete latency and allocated disk usage after the mixed workload.

[Qualification report](https://github.com/inicontent/inibase/blob/315a74652999fac8af085606cdda62ca989bcb61/benchmark/results/automatic-deltas-20261101/REPORT.md) · [Raw results](https://github.com/inicontent/inibase/tree/315a74652999fac8af085606cdda62ca989bcb61/benchmark/results/automatic-deltas-20261101/qualified) · [Reproduction script](https://github.com/inicontent/inibase/blob/315a74652999fac8af085606cdda62ca989bcb61/benchmark/results/automatic-deltas-20261101/REPRODUCE.sh)

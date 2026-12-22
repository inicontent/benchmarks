"""Recreate the storage figures: python src/figures.py results/latest."""
import json
import math
import os
import statistics
import sys
import textwrap
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/inicontent-benchmarks-matplotlib")
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

BACKGROUND = "#181512"
PANEL = "#25211D"
GRID = "#4B4033"
TEXT = "#F7F3EB"
MUTED = "#BEB7AD"
ORANGE = "#FF9800"
COMPARATOR = "#948B80"

LABELS = {
    "inibase": "iniBase (plain)",
    "inibase-gzip": "iniBase (gzip)",
    "inibase-log": "iniBase (plain + legacy log)",
    "inibase-gzip-log": "iniBase (gzip + legacy log)",
    "inibase-gzip-patched": "iniBase gzip + patch*",
    "sqlite": "SQLite",
    "duckdb": "DuckDB",
    "pglite": "PGlite",
    "leveldb": "LevelDB",
    "lmdb": "LMDB",
    "lmdb-lz4": "LMDB LZ4",
    "postgresql": "PostgreSQL",
    "mongodb": "MongoDB",
}

root = Path(sys.argv[1] if len(sys.argv) > 1 else "results/latest")
run = json.loads((root / "results.json").read_text())
metadata = run["metadata"]
n = max(metadata["sizes"])
profiles = metadata["profiles"]

# Use a shared order and logarithmic scale across the dataset panels so each
# configuration can be compared directly across CMS, mixed, and compact data.
medians = {}
for profile in profiles:
    groups = {}
    for sample in run["results"]:
        if sample["rows"] == n and sample["profile"] == profile:
            groups.setdefault(sample["engine"], []).append(
                sample["stored"]["allocated"] / 1048576
            )
    medians[profile] = {
        engine: statistics.median(values) for engine, values in groups.items()
    }

reference = medians[profiles[0]]
engines = sorted(
    {engine for values in medians.values() for engine in values},
    key=lambda engine: (reference.get(engine, float("inf")), engine),
)
values = [value for profile in medians.values() for value in profile.values()]
min_value = min(values)
max_value = max(values)
if min_value <= 0:
    raise ValueError("Allocated disk must be positive for the logarithmic chart")
axis_min = 10 ** math.floor(math.log10(min_value))

width = 11.5 if len(profiles) == 1 else 16
height = max(7.5, 3.5 + 0.38 * len(engines))
fig, axes = plt.subplots(
    1,
    len(profiles),
    figsize=(width, height),
    sharey=True,
    squeeze=False,
    facecolor=BACKGROUND,
)
fig.subplots_adjust(
    left=0.27 if len(profiles) == 1 else 0.24,
    right=0.96,
    top=0.77,
    bottom=0.22,
    wspace=0.34,
)

for index, (ax, profile) in enumerate(zip(axes[0], profiles)):
    ax.set_facecolor(PANEL)
    ax.set_xscale("log")
    ax.set_xlim(axis_min, max_value * 4.2)
    ax.set_ylim(len(engines) - 0.45, -0.55)
    ax.xaxis.set_major_locator(LogLocator(base=10, numticks=8))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}"))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.grid(axis="y", color=GRID, linewidth=0.5, alpha=0.5)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", colors=MUTED, labelsize=10, length=0, pad=8)
    ax.tick_params(axis="x", which="minor", length=0)
    ax.tick_params(axis="y", length=0, pad=12, labelleft=index == 0)
    ax.set_title(profile.upper(), color=ORANGE, loc="left", fontsize=15,
                 fontweight="bold", pad=13)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_yticks(range(len(engines)), [LABELS.get(engine, engine) for engine in engines])
    if index == 0:
        for tick, engine in zip(ax.get_yticklabels(), engines):
            tick.set_color(ORANGE if engine.startswith("inibase") else TEXT)
            tick.set_fontsize(12)
            tick.set_fontweight("bold" if engine.startswith("inibase") else "regular")

    for y, engine in enumerate(engines):
        value = medians[profile].get(engine)
        if value is None:
            ax.text(0.5, y, "—", transform=ax.get_yaxis_transform(),
                    color=MUTED, va="center", ha="center")
            continue
        highlighted = engine.startswith("inibase")
        color = ORANGE if highlighted else COMPARATOR
        ax.hlines(y, xmin=axis_min, xmax=value, color=color, linewidth=2.5)
        ax.scatter(value, y, s=38, color=color, zorder=3)
        number = f"{value:.3f}" if value < 0.1 else f"{value:.2f}"
        ax.annotate(number, (value, y), xytext=(7, 0), textcoords="offset points",
                    va="center", color=ORANGE if highlighted else TEXT,
                    fontsize=11, fontweight="bold" if highlighted else "regular")

fig.text(0.035, 0.965, "INICONTENT / DATABASE BENCHMARKS",
         color=ORANGE, fontsize=13, fontweight="bold", va="top")
fig.text(0.035, 0.925, f"Storage footprint at {n:,} records",
         color=TEXT, fontsize=28, fontweight="bold", va="top")
fig.text(0.035, 0.86,
         f"Allocated MiB · {metadata['repeats']} trials per configuration · Lower is better",
         color=MUTED, fontsize=13, va="top")
fig.text(0.60 if len(profiles) > 1 else 0.61, 0.165,
         "Allocated disk MiB (logarithmic scale)", color=MUTED,
         fontsize=12, ha="center")

disclosure = f"Published iniBase {metadata['dependencies']['inibase']}."
if "inibase-gzip-patched" in metadata["engines"]:
    disclosure += " *Historical append patch shown separately."
elif "archivedComparators" in metadata:
    disclosure += " Other engines use archived measurements from an earlier session."
failed = len(run["failures"])
verification = f"{failed} failed trials excluded (— = no verified sample); see report." if failed else "All trials passed verification."
footer = (
    "Median allocated footprint after maintenance and clean close, before updates and deletes.\n"
    f"{disclosure} {verification}\n"
    f"Synthetic data on {metadata['cpu']}. Dedicated server totals include fixed cluster overhead."
)
if len(profiles) == 1:
    footer = "\n".join(textwrap.fill(line, 108) for line in footer.splitlines())
fig.text(0.035, 0.045, footer, fontsize=11, color=MUTED, ha="left",
         linespacing=1.45)

plt.rcParams["svg.hashsalt"] = "inicontent-benchmarks"
fig.savefig(root / "storage.png", dpi=160, facecolor=BACKGROUND)
fig.savefig(root / "storage.svg", facecolor=BACKGROUND, metadata={"Date": None})
plt.close(fig)

svg = root / "storage.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")

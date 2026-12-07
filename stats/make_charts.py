"""Draws the progress charts in the root README.

    python3 stats/make_charts.py

Reads the three csv files next to this script and writes three png files:
  problems.csv   one row per problem logged since 2026-09-30 (help = alone / hints / saw)
  archive.csv    one row per solution file in 0-1000/, dated by when it was last saved
  contests.csv   rating after each rated round
"""
import csv
from collections import Counter, OrderedDict
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
SURFACE, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9"
BLUE, ORANGE = "#2a78d6", "#eb6834"
HELP = [("alone", "Idea found alone", BLUE), ("hints", "Needed a hint on the idea", ORANGE),
        ("saw", "Saw the solution", MUTED)]

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 10.5, "text.color": INK, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": GRID, "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE, "axes.titlesize": 12.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.titlepad": 12, "savefig.facecolor": SURFACE,
})


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def day(s):
    return date.fromisoformat(s)


def clean(ax, grid_axis="y"):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


problems, archive, contests = read("problems.csv"), read("archive.csv"), read("contests.csv")

# ---- 1. solutions over time, and per month ----
dates = sorted([day(r["date"]) for r in archive] + [day(r["date"]) for r in problems])
restart = day(problems[0]["date"])
fig, (a, b) = plt.subplots(2, 1, figsize=(9, 6.6), height_ratios=[1.5, 1])
a.step(dates, range(1, len(dates) + 1), where="post", color=BLUE, linewidth=2)
a.plot(dates[-1], len(dates), "o", color=BLUE, markersize=7, markeredgecolor=SURFACE, markeredgewidth=2)
a.annotate(str(len(dates)), (dates[-1], len(dates)), xytext=(8, 0), textcoords="offset points", va="center")
before = sum(d < restart for d in dates)
a.axvline(restart, color=MUTED, linewidth=1, linestyle=(0, (3, 3)))
a.annotate("restart, 30 Sep", (restart, 8), xytext=(-6, 0), textcoords="offset points", ha="right",
           color=INK2, fontsize=9.5)
a.set_title("Solutions written over time")
a.set_ylim(0, len(dates) * 1.08)
a.xaxis.set_major_locator(mdates.MonthLocator())
a.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
a.margins(x=0.03)
clean(a)

months = OrderedDict()
y, m = dates[0].year, dates[0].month
while (y, m) <= (dates[-1].year, dates[-1].month):
    months[(y, m)] = 0
    y, m = (y + 1, 1) if m == 12 else (y, m + 1)
for d in dates:
    months[(d.year, d.month)] += 1
labels = [date(y, m, 1).strftime("%b") for y, m in months]
bars = b.bar(range(len(months)), list(months.values()), width=0.55, color=BLUE)
for i, n in enumerate(months.values()):
    if n:
        b.annotate(str(n), (i, n), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=9.5)
b.set_xticks(range(len(months)), labels)
b.set_title("Solutions per month")
b.set_ylim(0, max(months.values()) * 1.18)
clean(b)
fig.text(0.012, 0.012, f"Every solution file in the repo ({before} from the archive, dated by last save; "
         f"{len(dates) - before} logged since the restart). Dec 2025 to Dec 2026.", color=INK2, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 1), h_pad=2.2)
fig.savefig(HERE / "progress.png", dpi=170)
plt.close(fig)


# ---- 2. by skill and by problem rating ----
def split(ax, key, title, order):
    counts = Counter((r[key], r["help"]) for r in problems)
    groups = order(sorted({r[key] for r in problems}), counts)
    left = [0] * len(groups)
    for k, label, color in HELP:
        vals = [counts[(g, k)] for g in groups]
        ax.barh(range(len(groups)), vals, left=left, height=0.56, color=color, label=label,
                edgecolor=SURFACE, linewidth=1.6)
        left = [l + v for l, v in zip(left, vals)]
    for i, total in enumerate(left):
        ax.annotate(str(total), (total, i), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9.5)
    ax.set_yticks(range(len(groups)), [g.replace("_", " ") for g in groups])
    ax.invert_yaxis()
    ax.set_xlim(0, max(left) * 1.12)
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.set_title(title)
    clean(ax, "x")
    ax.spines["bottom"].set_visible(False)


def total(counts, g):
    return sum(counts[(g, k)] for k, _, _ in HELP)


fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.9), width_ratios=[1.25, 1])
split(a, "skill", "By skill", lambda gs, c: sorted(gs, key=lambda g: (-total(c, g), -c[(g, "alone")])))
split(b, "rating", "By problem rating", lambda gs, c: sorted(gs, key=int))
handles, names = a.get_legend_handles_labels()
fig.legend(handles, names, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.995), fontsize=10)
fig.text(0.012, 0.012, f"The {len(problems)} problems logged since 30 Sep 2026. \"Alone\" means no hint on the idea; "
         "there may have been hints on bugs.", color=INK2, fontsize=9)
fig.tight_layout(rect=(0, 0.045, 1, 0.93), w_pad=3)
fig.savefig(HERE / "skills.png", dpi=170)
plt.close(fig)

# ---- 3. contest rating ----
xs, ys = [day(r["date"]) for r in contests], [int(r["rating"]) for r in contests]
fig, ax = plt.subplots(figsize=(9, 3.6))
ax.plot(xs, ys, color=BLUE, linewidth=2, marker="o", markersize=7, markeredgecolor=SURFACE, markeredgewidth=2)
ax.annotate(str(ys[-1]), (xs[-1], ys[-1]), xytext=(9, 0), textcoords="offset points", va="center")
peak = max(range(len(ys)), key=lambda i: ys[i])
ax.annotate(f"peak {ys[peak]}", (xs[peak], ys[peak]), xytext=(0, 9), textcoords="offset points", ha="center",
            color=INK2, fontsize=9.5)
ax.set_title(f"Contest rating after each of {len(ys)} rated rounds")
ax.set_ylim(0, max(ys) * 1.15)
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.margins(x=0.04)
clean(ax)
fig.tight_layout()
fig.savefig(HERE / "rating.png", dpi=170)
plt.close(fig)
print("wrote progress.png, skills.png, rating.png")

# -*- coding: utf-8 -*-
"""Figure for D's page 1: what causes the blocking bugs (paper numbers only).

The layout is explicit rather than tight_layout-driven: the earlier version
put the title over the axes, so it overflowed the figure and was clipped on
the left, and the group brackets were drawn inside the bars.

Every number comes from the paper's own Table 6, transcribed in
scripts/parse_dataset.py (PAPER[6]). The paper-vs-ours comparison belongs to
A's page 4, so this chart shows the paper's numbers only.
"""
import ast
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = os.path.expanduser("~/Desktop/CS340-Replication")
OUT = os.path.join(REPO, "slides", "figures", "s1_paper_blocking_causes.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

src = open(os.path.join(REPO, "scripts", "parse_dataset.py"), encoding="utf-8").read()
PAPER = None
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign):
        for t in node.targets:
            if getattr(t, "id", None) == "PAPER":
                PAPER = ast.literal_eval(node.value)

COLS = ["Mutex", "RWMutex", "Wait", "Chan", "ChanWith", "MessagingLib"]
SHARED = ["Mutex", "RWMutex", "Wait"]
MP = ["Chan", "ChanWith", "MessagingLib"]
rows = PAPER[6]
totals = [sum(r[i] for r in rows) for i in range(len(COLS))]
assert sum(totals) == 85, totals
n_shared = sum(totals[COLS.index(c)] for c in SHARED)
n_mp = sum(totals[COLS.index(c)] for c in MP)
assert n_shared + n_mp == 85

NAVY = "#18344B"
ICE = "#9EC5E8"
GREY = "#506272"

fig = plt.figure(figsize=(6.35, 3.15), dpi=200)
ax = fig.add_axes([0.165, 0.255, 0.545, 0.545])

y = list(range(len(COLS)))
colors = [ICE if c in SHARED else NAVY for c in COLS]
ax.barh(y, totals, height=0.6, color=colors)
for i, c in enumerate(COLS):
    ax.text(totals[i] + 0.7, i, str(totals[i]), va="center", fontsize=12,
            color=NAVY, fontweight="bold")

ax.set_yticks(y)
ax.set_yticklabels(COLS, fontsize=12, color=NAVY)
ax.invert_yaxis()
ax.set_xlabel("cause assignments, 85 blocking bugs (paper Table 6)",
              fontsize=10, color=GREY, labelpad=3)
ax.set_xlim(0, 32)
ax.spines[["top", "right"]].set_visible(False)
ax.spines[["left", "bottom"]].set_color("#C6D6E6")
ax.tick_params(colors=GREY, labelsize=10)
ax.grid(axis="x", color="#E3E9F0", linewidth=0.8)
ax.set_axisbelow(True)


def bracket(ytop, ybot, label):
    """Group bracket drawn in the right margin, clear of the bars."""
    trans = ax.get_yaxis_transform()
    x = 1.03
    ax.plot([x, x], [ytop, ybot], color=GREY, linewidth=1.0, transform=trans,
            clip_on=False)
    ax.plot([x, x + 0.03], [ytop, ytop], color=GREY, linewidth=1.0,
            transform=trans, clip_on=False)
    ax.plot([x, x + 0.03], [ybot, ybot], color=GREY, linewidth=1.0,
            transform=trans, clip_on=False)
    ax.text(x + 0.05, (ytop + ybot) / 2.0, label, fontsize=10, color=NAVY,
            va="center", ha="left", fontweight="bold", transform=trans,
            clip_on=False, linespacing=1.3)


bracket(-0.42, 2.42, "shared\nmemory  %d" % n_shared)
bracket(2.58, 5.42, "message\npassing  %d" % n_mp)

fig.text(0.022, 0.905, "Message passing causes %d of the %d blocking bugs"
         % (n_mp, 85), fontsize=13, color=NAVY, fontweight="bold",
         ha="left", va="center")
fig.text(0.022, 0.045,
         "source: scripts/parse_dataset.py (PAPER[6]) - paper Table 6",
         fontsize=8.5, color=GREY, ha="left", va="center")

fig.savefig(OUT, facecolor="white")
print("wrote", OUT)
print("shared %d  message %d  total %d" % (n_shared, n_mp, sum(totals)))

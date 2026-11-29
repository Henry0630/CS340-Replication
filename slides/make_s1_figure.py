# -*- coding: utf-8 -*-
"""Figure for D's page 1: what causes the blocking bugs (paper only).

Every number comes from the paper's own Table 6, transcribed in
scripts/parse_dataset.py (PAPER[6]). The paper-vs-ours comparison is A's
page 4, so this chart deliberately shows the paper's numbers only.
"""
import ast, os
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

# Table 6 columns: Mutex, RWMutex, Wait, Chan, ChanWith, MessagingLib
COLS = ["Mutex", "RWMutex", "Wait", "Chan", "ChanWith", "MessagingLib"]
rows = PAPER[6]
totals = [sum(r[i] for r in rows) for i in range(len(COLS))]
assert sum(totals) == 85, totals

SHARED = ["Mutex", "RWMutex", "Wait"]
MP = ["Chan", "ChanWith", "MessagingLib"]
n_shared = sum(totals[COLS.index(c)] for c in SHARED)
n_mp = sum(totals[COLS.index(c)] for c in MP)
assert n_shared + n_mp == 85

NAVY = "#18344B"
ICE = "#9EC5E8"
GREY = "#506272"

fig, ax = plt.subplots(figsize=(6.35, 3.15), dpi=200)

y = range(len(COLS))
colors = [ICE if c in SHARED else NAVY for c in COLS]
ax.barh(list(y), totals, height=0.62, color=colors)

for i, c in enumerate(COLS):
    ax.text(totals[i] + 0.5, i, str(totals[i]), va="center", fontsize=13,
            color=NAVY, fontweight="bold")

ax.set_yticks(list(y))
ax.set_yticklabels(COLS, fontsize=14, color=NAVY)
ax.invert_yaxis()
ax.set_xlabel("cause assignments for the 85 blocking bugs (paper Table 6)",
              fontsize=12, color=GREY)
ax.set_xlim(0, max(totals) * 1.22)
ax.spines[["top", "right"]].set_visible(False)
ax.spines[["left", "bottom"]].set_color("#C6D6E6")
ax.tick_params(colors=GREY)
ax.grid(axis="x", color="#E3E9F0", linewidth=0.8)
ax.set_axisbelow(True)

# grouping brackets on the right
def bracket(names, label, ytop, ybot):
    x = max(totals) * 1.10
    ax.plot([x, x], [ytop, ybot], color=GREY, linewidth=1.1)
    ax.plot([x - 0.6, x], [ytop, ytop], color=GREY, linewidth=1.1)
    ax.plot([x - 0.6, x], [ybot, ybot], color=GREY, linewidth=1.1)
    ax.text(x + 0.6, (ytop + ybot) / 2.0, label, fontsize=12.5, color=NAVY,
            va="center", fontweight="bold")

bracket(SHARED, "shared\nmemory  %d" % n_shared, -0.45, 2.45)
bracket(MP, "message\npassing  %d" % n_mp, 2.55, 5.45)

ax.set_title("Message passing causes %d of the %d blocking bugs" % (n_mp, 85),
             fontsize=15, color=NAVY, fontweight="bold", pad=10)

fig.text(0.005, 0.005,
         "source: scripts/parse_dataset.py (PAPER[6]) - paper Table 6",
         fontsize=9.5, color=GREY)

fig.tight_layout(rect=(0, 0.045, 0.80, 1))
fig.savefig(OUT, facecolor="white")
print("wrote", OUT)
print("shared %d  message %d  total %d" % (n_shared, n_mp, sum(totals)))

"""Print-ready versions of the main charts, for the research paper.

Differences from the notebook charts:
- sized for the text width of an A4 page with 3 cm and 1.5 cm side margins (16.5 cm);
- a Times-style serif font, to match a Times New Roman document;
- no title or source line inside the image: put those in the figure caption in the document.

Run from the repository root:  python scripts/paper_figures.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "figures" / "paper"
OUT.mkdir(parents=True, exist_ok=True)

RUSSIA, INTL, MUTED, INK, GREY = "#9E2A2B", "#1F4E79", "#A6A6A6", "#222222", "#666666"
TEXT_WIDTH_IN = 16.5 / 2.54

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "Times", "DejaVu Serif"],
    "font.size": 10, "savefig.dpi": 300,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#888888", "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
})

# ---------------------------------------------------------------- Figure: scale
scale = pd.read_csv(RAW / "scale_and_scope.csv").set_index("measure")
rows = [
    ("children_in_occupied_territories_exposed", "Children under occupation exposed\nto indoctrination and militarisation", MUTED),
    ("deported_or_forcibly_transferred", "Children deported or\nforcibly transferred", RUSSIA),
    ("returned_to_ukraine", "Children returned to Ukraine", INTL),
    ("identified_in_adoption_and_fostering", "Children identified by name in Russia's\nadoption and fostering system", RUSSIA),
]
qual = {"approximately": "c.", "more than": ">", "at least": "≥", "over": ">"}
fig, ax = plt.subplots(figsize=(TEXT_WIDTH_IN, 2.9))
for y, (m, label, colour) in enumerate(rows[::-1]):
    v = scale.loc[m, "value"]
    ax.barh(y, v, color=colour, height=0.62)
    ax.text(v * 1.25, y, f"{qual.get(scale.loc[m, 'qualifier'], '')} {v:,.0f}  ({scale.loc[m, 'kind']})",
            va="center", fontsize=9)
ax.set_yticks(range(len(rows)), [r[1] for r in rows[::-1]], fontsize=9)
ax.set_xscale("log")
ax.set_xlim(100, 1e7)
ax.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6], ["100", "1,000", "10,000", "100,000", "1,000,000"])
ax.set_xlabel("Number of children (logarithmic scale)", fontsize=9)
fig.tight_layout()
fig.savefig(OUT / "figure_scale_of_transfers.png", bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- Figure: timeline
tl = pd.read_csv(RAW / "policy_timeline.csv", parse_dates=["date"]).sort_values("date")
tl = tl[tl["date"] >= "2022-01-01"].reset_index(drop=True)
short = {
    "Presidential decree simplifying Russian citizenship": "Decree simplifying Russian citizenship for children from Ukraine",
    "Federal Law No. 261-FZ": "Federal Law No. 261-FZ creating the youth movement “Movement of the First”",
    "Treaties annexing": "Annexation of four Ukrainian regions",
    "Decree No. 809": "Decree No. 809 on “traditional values” in state policy",
    "Federal Law No. 19-FZ": "Federal Law No. 19-FZ on education in annexed regions",
    "Decree No. 523": "Decree No. 523 on cadet education",
    "ICC issues arrest warrants": "ICC arrest warrants for Vladimir Putin and Maria Lvova-Belova",
    "Yale HRL report": "Yale Humanitarian Research Lab identifies 314 children",
    "OHCHR report": "UN human rights office (OHCHR) report on children",
}
tl["label"] = [next(v for k, v in short.items() if e.startswith(k)) for e in tl["event"]]
n = len(tl)
fig, ax = plt.subplots(figsize=(TEXT_WIDTH_IN, 0.36 * n + 0.6))
x_date, x_dot, x_text = 0.0, 0.17, 0.20
ax.vlines(x_dot, -0.4, n - 0.6, color="#CCCCCC", lw=1.5)
for i, r in tl.iterrows():
    y = n - 1 - i
    colour = RUSSIA if r["lane"] == "russian_policy" else INTL
    ax.text(x_date, y, f"{r['date']:%-d %b %Y}", va="center", fontsize=9, color=GREY)
    ax.plot(x_dot, y, "o", ms=6, color=colour, zorder=3)
    ax.text(x_text, y, r["label"], va="center", fontsize=9.5, color=colour)
icc = n - 1 - tl.index[tl["label"].str.startswith("ICC")][0]
ax.hlines(icc - 0.5, 0, 1, color="#999999", ls=(0, (4, 3)), lw=0.7)
ax.plot([], [], "o", color=RUSSIA, label="Russian laws and decrees")
ax.plot([], [], "o", color=INTL, label="International responses")
ax.legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, frameon=False, fontsize=9, handletextpad=0.3)
ax.set_xlim(0, 1)
ax.set_ylim(-0.6, n - 0.4)
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "figure_policy_timeline.png", bbox_inches="tight")
plt.close(fig)

print("Saved to", OUT)

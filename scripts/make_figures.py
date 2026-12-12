import os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from hazop_data import R, NODES, LOPA
from design_basis import D
FIG = os.path.join(os.path.dirname(__file__), "..", "figures"); os.makedirs(FIG, exist_ok=True)
COL = {"Low": "#92D050", "Medium": "#FFE699", "High": "#F4B183", "Very High": "#FF5050"}
def cls(x): return "Very High" if x >= 15 else "High" if x >= 10 else "Medium" if x >= 5 else "Low"

# 1 risk matrices
fig, axs = plt.subplots(1, 2, figsize=(12, 5.4))
for ax, (si, li, title) in zip(axs, [(7, 8, "Initial risk (with design safeguards)"), (10, 11, "Residual risk (after recommendations)")]):
    cnt = collections.Counter((r[si], r[li]) for r in R)
    for s in range(1, 6):
        for l in range(1, 6):
            ax.add_patch(plt.Rectangle((l - .5, s - .5), 1, 1, color=COL[cls(s * l)], ec="white", lw=2))
            n = cnt.get((s, l), 0)
            if n: ax.text(l, s, n, ha="center", va="center", fontsize=15, weight="bold")
    ax.set_xlim(.5, 5.5); ax.set_ylim(.5, 5.5); ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6))
    ax.set_xlabel("Likelihood (1 remote … 5 frequent)"); ax.set_ylabel("Severity (1 negligible … 5 catastrophic)"); ax.set_title(title, weight="bold")
fig.suptitle(f"HAZOP risk matrices — {len(R)} scenarios, 11 nodes", fontsize=14, weight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "risk_matrix_before_after.png"), dpi=170); plt.close(fig)

# 2 by node stacked
nodes = [n[0] for n in NODES]
fig, axs = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
for ax, idx, t in zip(axs, [(7, 8), (10, 11)], ["Initial", "Residual"]):
    bottom = np.zeros(len(nodes))
    for c in ["Low", "Medium", "High", "Very High"]:
        v = np.array([sum(1 for r in R if r[0] == n and cls(r[idx[0]] * r[idx[1]]) == c) for n in nodes])
        ax.bar(nodes, v, bottom=bottom, color=COL[c], label=c, ec="white"); bottom += v
    ax.set_title(f"{t} risk classes by node", weight="bold"); ax.set_xlabel("HAZOP node")
axs[0].set_ylabel("Number of scenarios"); axs[1].legend()
fig.tight_layout(); fig.savefig(os.path.join(FIG, "risk_by_node.png"), dpi=170); plt.close(fig)

# 3 hazard category
cat = collections.Counter(r[12].split(" / ")[0] for r in R)
fig, ax = plt.subplots(figsize=(7, 5))
ax.barh(list(cat.keys()), list(cat.values()), color="#2c3e50"); ax.invert_yaxis()
for i, v in enumerate(cat.values()): ax.text(v + .5, i, v, va="center")
ax.set_xlabel("Scenarios"); ax.set_title("HAZOP scenarios by primary hazard category", weight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "hazard_categories.png"), dpi=170); plt.close(fig)

# 4 LOPA
ids, mit, tgt = [], [], []
for l in LOPA:
    ids.append(l[0]); mit.append(l[4] * l[6] * l[8] * l[10] * l[11] * l[12]); tgt.append(l[13])
x = np.arange(len(ids))
fig, ax = plt.subplots(figsize=(9.5, 5))
ax.bar(x, mit, color="#c0392b", label="Mitigated frequency (existing IPLs)")
ax.axhline(1e-5, color="k", ls="--", label="Target 1e-5 /yr"); ax.set_yscale("log")
for i, m in enumerate(mit): ax.text(i, m * 1.2, f"RRF {max(1, m / 1e-5):.0f}", ha="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(ids); ax.set_ylabel("events / year"); ax.legend()
ax.set_title("LOPA: gap to target and required extra risk reduction", weight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "lopa_gap.png"), dpi=170); plt.close(fig)

# 5 thermal runaway of US loop
t = np.linspace(0, 90, 200)
T = 40 + D["heat_K_per_min"] * t
fig, ax = plt.subplots(figsize=(8.5, 4.8))
ax.plot(t, T, lw=2.5, color="#c0392b")
for y, lab in [(50, "TSH-402 alarm 50 C"), (55, "TSHH-403 trip 55 C"), (78, "Boiling ~78 C")]:
    ax.axhline(y, ls="--", color="gray"); ax.text(1, y + 0.8, lab, fontsize=9)
ax.axvline(D["min_to_trip"], color="#e67e22", ls=":"); ax.text(D["min_to_trip"] + 1, 42, f'{D["min_to_trip"]:.0f} min to trip', color="#e67e22")
ax.set_xlabel("Minutes after loss of loop cooling"); ax.set_ylabel("Slurry temperature (C)")
ax.set_title("Ultrasonic loop without cooling (30 kW into ~1.05 t slurry)", weight="bold"); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "ultrasonic_loop_heat_up.png"), dpi=170); plt.close(fig)

# 6 top risks table figure
top = sorted(R, key=lambda r: -(r[7] * r[8]))[:12]
fig, ax = plt.subplots(figsize=(12, 5.6)); ax.axis("off")
rows = [[f"{r[0]}", r[3] + " / " + r[2], r[4][:48], str(r[7] * r[8]), str(r[10] * r[11])] for r in top]
rows = [[f"H-{r[0][1:]}", f"{r[1]} {r[2]}", r[3][:55], str(r[7] * r[8]), str(r[10] * r[11])] for r in top]
tb = ax.table(cellText=rows, colLabels=["Node", "Guide word / parameter", "Deviation", "Initial", "Residual"], loc="center", cellLoc="left", colWidths=[.07, .22, .5, .08, .08])
tb.auto_set_font_size(False); tb.set_fontsize(9); tb.scale(1, 1.5)
for (i, j), c in tb.get_celld().items():
    if i == 0: c.set_facecolor("#1b2a3a"); c.set_text_props(color="white", weight="bold")
    elif j == 3: c.set_facecolor(COL[cls(int(rows[i - 1][3]))])
    elif j == 4: c.set_facecolor(COL[cls(int(rows[i - 1][4]))])
ax.set_title("Top-12 initial-risk scenarios", weight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "top_risks.png"), dpi=170); plt.close(fig)
print("figures ok")

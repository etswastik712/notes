"""GC05 figure: two-room tank, annual energy cycle, seasons.   .venv/bin/python -W ignore scripts/fig_gc05.py"""
from figlib import *
from matplotlib.patches import Rectangle
fig, ax = plt.subplots(1, 3, figsize=(14, 4.4), gridspec_kw=dict(width_ratios=[1, 1.25, 1.1]))
b = ax[0]; b.axis("off"); b.set_xlim(0, 10); b.set_ylim(-.5, 10); b.set_title("(a) available potential energy")
for y0, k in ((5.4, 0), (.6, 1)):
    if k == 0: b.add_patch(Rectangle((1, y0), 4, 3.6, fc=BLUE, alpha=.45, lw=0)); b.add_patch(Rectangle((5, y0), 4, 3.6, fc=ORANGE, alpha=.45, lw=0)); b.text(3, y0 + 1.6, "cold", ha="center"); b.text(7, y0 + 1.6, "warm", ha="center")
    else: b.add_patch(Rectangle((1, y0), 8, 1.8, fc=BLUE, alpha=.45, lw=0)); b.add_patch(Rectangle((1, y0 + 1.8), 8, 1.8, fc=ORANGE, alpha=.45, lw=0)); b.text(5, y0 + .7, "cold", ha="center"); b.text(5, y0 + 2.5, "warm", ha="center")
b.annotate("", (5, 4.35), (5, 5.3), arrowprops=dict(arrowstyle="->", color=INK, lw=1.6)); b.text(5.3, 4.65, "releases energy", color=MUTED)
b = ax[1]; b.axis("off"); b.set_xlim(-1.2, 11.2); b.set_ylim(-.6, 10.4); b.set_title("(b) Northern Hemisphere, year")
P = {"PM": (2, 7), "KM": (8, 7), "PE": (2, 2), "KE": (8, 2)}; V = {"PM": "$P_M$\n33.6", "KM": "$K_M$\n3.8", "PE": "$P_E$\n14.1", "KE": "$K_E$\n7.8"}
for k, (x, y) in P.items(): b.add_patch(Rectangle((x - 1, y - 1), 2, 2, fc=(ORANGE if k[0] == "P" else BLUE), alpha=.3, lw=0)); b.text(x, y, V[k], ha="center", va="center")
def ar(p, q, w, t, tx): b.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=INK, lw=.8 + 2.2 * w, shrinkA=0, shrinkB=0)); b.text(*tx, t, color=INK, ha="center")
ar((-.9, 7), (.95, 7), 1.26, "1.26", (0, 7.4)); ar((2, 5.95), (2, 3.05), 1.22, "1.22", (2.8, 4.4)); ar((-.9, 2), (.95, 2), .7, "0.7*", (0, 2.4)); ar((3.05, 2), (6.95, 2), 2.0, "2.0", (5, 2.45)); ar((8, 3.05), (8, 5.95), .29, "0.29", (8.8, 4.4)); ar((9.05, 2), (10.9, 2), 1.7, "1.7", (10, 2.45)); ar((9.05, 7), (10.9, 7), .13, "0.13", (10, 7.4)); ar((6.95, 7), (3.05, 7), .16, "0.16", (5, 7.4)); ar((2, 8.05), (2, 9.6), .2, "0.20", (2.8, 8.8))
b = ax[2]; L = ["$P_M$", "$P_E$", "$K_M$", "$K_E$"]; x = np.arange(4); b.bar(x - .2, [56.4, 9.2, 8.0, 8.8], .38, color=BLUE, label="Dec-Feb"); b.bar(x + .2, [22.6, 5.5, 2.1, 5.1], .38, color=ORANGE, label="Jun-Aug"); b.set_xticks(x, L); b.set_ylabel("10$^5$ J m$^{-2}$"); b.legend(); b.set_title("(c) stores, winter and summer")
fig.tight_layout(); save(fig, "fig_gc05_lorenz")

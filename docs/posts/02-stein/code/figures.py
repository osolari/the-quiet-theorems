"""The Quiet Theorems No. 02: figures (matplotlib).

Runs in the notebook after check.py, in the same namespace
(uses Dexact from check.py).
Figure 1: defect D_a(u) of W_a = a eps + sqrt(1 - a^2) Z at
the test function sin(u w)/u; grey level linear in a^4.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.cm import ScalarMappable
from matplotlib.colors import LinearSegmentedColormap

grey = LinearSegmentedColormap.from_list(
    "grey", [(0.78, 0.78, 0.78), (0, 0, 0)])
us = np.linspace(0.02, 10, 500)
avals = [0, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 1]

fig, ax = plt.subplots(figsize=(6.2, 3.6))
for a in avals:
    ax.plot(us, Dexact(a, us), color=grey(float(a) ** 4), lw=1.6)
ax.set_xlim(0, 10)
ax.set_ylim(-1.2, 1.25)
ax.set_xlabel("frequency u of the test function sin(uw)/u")
ax.set_ylabel(r"defect $D_a(u)$")
ax.text(3.95, 0.8, "a = 1 (random sign)", va="center")
ax.text(2.1, -0.08, "a = 0 (Gaussian)", ha="center", va="top")
for s in ax.spines.values():
    s.set_color("black")
cb = fig.colorbar(ScalarMappable(cmap=grey), ax=ax, pad=0.03)
cb.set_ticks([a ** 4 for a in avals], labels=avals)
cb.ax.set_title("a", fontsize=10)
plt.tight_layout()
plt.show()

"""The Quiet Theorems No. 02: figures (matplotlib).

Runs in the notebook after check.py, in the same namespace
(uses Dexact from check.py).
Figure 1: defect D(u) of W_a = a eps + sqrt(1 - a^2) Z at
the test function sin(u w), for five values of a.
"""
import matplotlib.pyplot as plt
import numpy as np

us = np.linspace(0, 4, 201)
curves = [(1.0, "crimson", "a = 1 (fair sign)"),
          (0.95, "goldenrod", "a = 0.95"),
          (0.9, "forestgreen", "a = 0.9"),
          (0.8, "steelblue", "a = 0.8"),
          (0.0, "black", "a = 0 (Gaussian)")]

fig, ax = plt.subplots(figsize=(5.6, 3.4))
for a, col, lab in curves:
    ax.plot(us, Dexact(a, us), color=col, lw=2, label=lab)
ax.set_xlim(0, 4)
ax.set_ylim(-0.4, 3.5)
ax.set_xlabel("frequency u of the test function sin(uw)")
ax.set_ylabel("defect D(u)")
ax.legend(frameon=False, loc="upper left")
for s in ax.spines.values():
    s.set_visible(True)
    s.set_color("black")
plt.tight_layout()
plt.show()

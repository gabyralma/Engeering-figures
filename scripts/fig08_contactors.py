"""Fig. 8b: pressure drop per length vs superficial velocity.

Lines: calculated (air, 25 °C). Points: measured, Ghasemian et al. 2026, SI Table S5
(N2, 25 °C, 2.0 cm column, 1.5 cm length).
"""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from sorbentfig import ergun, square_channel, parallel_plates

ROOT = Path(__file__).resolve().parents[1]
u = np.geomspace(1e-3, 3, 200)
lines = [("beads, d_p = 2 mm", ergun(u, 2e-3), "-"),
         ("beads, d_p = 0.4 mm", ergun(u, 0.4e-3), "--"),
         ("honeycomb 400 cpsi", square_channel(u, 1.27e-3, 0.152e-3), "-"),
         ("honeycomb 100 cpsi", square_channel(u, 2.54e-3, 0.30e-3), "--"),
         ("laminate, 0.5 mm gap", parallel_plates(u, 0.5e-3, 0.5e-3), ":")]
meas = pd.read_csv(ROOT / "data/source/fig8_source_dP_measured_Ghasemian2026.csv")

plt.rcParams.update({"font.size": 8, "svg.fonttype": "none"})
fig, ax = plt.subplots(figsize=(4.5, 3.2))
for name, y, ls in lines:
    ax.plot(u, y, ls, lw=1.2, label=name)
for col, m in [("powder bed", "s"), ("bead bed", "o"), ("M-105 monolith", "D")]:
    ax.scatter(meas.U, meas[col], marker=m, facecolor="white", edgecolor="k", s=20, label=f"measured: {col}")
ax.set(xscale="log", yscale="log", xlabel="Superficial velocity (m s$^{-1}$)", ylabel="ΔP / L (Pa m$^{-1}$)")
ax.legend(fontsize=6.5, frameon=False)
out = ROOT / "figures/fig08_contactors.svg"
fig.savefig(out, bbox_inches="tight")
pd.DataFrame({"u_m_s": u, **{n: y for n, y, _ in lines}}).to_csv(ROOT / "data/source/fig8_source_dP_model.csv", index=False)
print("wrote", out)

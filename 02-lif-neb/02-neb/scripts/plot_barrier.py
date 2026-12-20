"""Plot the Lesson 5 NEB barrier profile from data/LiF_neb.dat.

Columns in LiF_neb.dat: reaction coordinate (0..1), energy relative to
image 1 (eV), residual force error (eV/Angstrom). Written by neb.x.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

coord, energy, error = [], [], []
with open("data/LiF_neb.dat") as f:
    for line in f:
        parts = line.split()
        if len(parts) == 3:
            coord.append(float(parts[0]))
            energy.append(float(parts[1]))
            error.append(float(parts[2]))

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(coord, energy, "o-", color="#c0392b", lw=2, ms=7)
for i, (x, y) in enumerate(zip(coord, energy), start=1):
    ax.annotate(str(i), (x, y), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=9)
ax.annotate(f"barrier = {max(energy):.3f} eV (climbing image 4)",
            xy=(coord[3], energy[3]), xytext=(0.55, max(energy) * 0.92),
            arrowprops=dict(arrowstyle="->"), fontsize=10)
ax.set_xlabel("Reaction coordinate (image 1 = vacancy at site A, image 7 = vacancy at site B)")
ax.set_ylabel("Energy relative to endpoint 1 (eV)")
ax.set_title("LiF Li+ vacancy migration barrier (CI-NEB, PBEsol)")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("figures/barrier_profile.svg")
print(f"barrier = {max(energy):.6f} eV, images = {len(energy)}")

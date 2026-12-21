# Lesson 6 — MgO band structure

I am still learning DFT. In Lesson 3, my DOS gave a PBE gap of 4.48 eV, but DOS
cannot say where in k-space the gap lives. This lesson answers that.

## Prediction (before running)

I predicted the smallest gap would be at Gamma. I did not know the reason.

## What I ran

1. SCF at my relaxed lattice (A = 4.249 Å, Lesson 2), ecutwfc 90 Ry,
   ecutrho 540 Ry, 8x8x8 k-points.
2. `calculation = 'bands'` with `nbnd = 12` and a `K_POINTS crystal_b` path:
   Gamma -> X -> W -> Gamma -> L, 20 points per segment.
3. `bands.x` to write `MgO_bands.dat`, then plotted it with Python
   (I am still learning Python; the plot script had AI help, the data is
   from my real output).

## Result

- Valence band maximum: Gamma
- Conduction band minimum: Gamma
- Direct gap at Gamma: 4.851 eV (PBE)

My prediction was right. The gap is direct at Gamma.

The DOS gap from Lesson 3 (4.48 eV) is smaller because the tetrahedra DOS
grid and the bands path sample k-space differently; the bands value is the
one tied to a specific k-point.

## Common mistake I made

`bands.x` failed with "reading bands namelist" because my input file had no
trailing newline after the final `/`. Fixed with `echo >> MgO_bandsx.in`.

![MgO band structure](figures/mgo-bands.png)

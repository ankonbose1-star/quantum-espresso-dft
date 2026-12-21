# Lesson 6 — MgO band structure

I am still learning DFT. In Lesson 3, my DOS gave a PBE gap of 4.48 eV, but DOS
cannot say where in k-space the gap lives. This lesson answers that.

## Prediction (before running)

I predicted the smallest gap would be at Gamma. I did not know the reason.

## What I ran

1. SCF at my relaxed lattice (A = 4.249 Å, Lesson 2), ecutwfc 90 Ry,
   ecutrho 540 Ry, 8x8x8 k-points (`inputs/MgO.in`).
2. `calculation = 'bands'` with `nbnd = 12` and a `K_POINTS crystal_b` path:
   Gamma -> X -> W -> Gamma -> L, 20 points per segment
   (`inputs/MgO_bands.in`, same prefix/outdir as the SCF).
3. `bands.x` to write `MgO_bands.dat` (`inputs/MgO_bandsx.in`).

Update `pseudo_dir` in the inputs to your own pseudopotential folder.

## Result

- Valence band maximum: Gamma, 5.372 eV
- Conduction band minimum: Gamma, 9.847 eV
- Direct gap at Gamma: 4.475 eV (PBE)

My prediction was right. The gap is direct at Gamma, and 4.475 eV matches
the Lesson 3 DOS gap of 4.48 eV, as it should for the same cell.

## Mistake I made and fixed

My first bands run read an old SCF charge density from before the vc-relax
(A = 4.212 Å), so it gave 4.851 eV. An audit caught the `alat` vs
`celldm(1)` mismatch in the output. Rerunning the SCF and bands cleanly
at A = 4.249 Å gave 4.475 eV.

`bands.x` also failed once with "reading bands namelist" because my input
file had no trailing newline after the final `/`. Fixed with
`echo >> MgO_bandsx.in`.

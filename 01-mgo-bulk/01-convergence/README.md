# Lesson 1: MgO bulk — cutoff and k-point convergence

> Status: In progress

## 1. Crystal structure first

MgO crystallises in the rocksalt structure (space group Fm-3m, No. 225).
Every Mg is surrounded by six O neighbours in an octahedron, and every O is
surrounded by six Mg. The conventional cubic cell contains 8 atoms
(4 Mg + 4 O), but the primitive cell contains only 2 atoms (1 Mg + 1 O) —
that is the cell used here, because a smaller cell means a faster calculation
for exactly the same crystal.

The experimental lattice parameter is about 4.21 Angstrom at room temperature.
Keep that number in mind: Lesson 2 will compare the calculated value with it.

## 2. Predict before you run

- As the plane-wave cutoff (`ecutwfc`) increases, the total energy should
  decrease and then level off. Past the plateau, a higher cutoff only costs
  computer time.
- The same should happen as the k-point grid gets denser.
- Oxygen usually sets the harder cutoff in an oxide, so check the SSSP
  recommendation for O, not only for Mg, before choosing your scan range.

## 3. Input, explained

<!-- TODO (Ankon): write the input yourself, then explain the important lines
     here: calculation, ecutwfc, ecutrho, occupations, K_POINTS, celldm/ibrav
     or CELL_PARAMETERS, ATOMIC_SPECIES with pseudopotential names and source. -->

Scan plan:

- Cutoff scan: `ecutwfc` = 30, 40, 50, 60, 70 Ry at a fixed k-point grid,
  with `ecutrho = 8 x ecutwfc`.
- k-point scan: 4x4x4, 6x6x6, 8x8x8, 10x10x10, 12x12x12 at the chosen cutoff.
- One separate `ecutrho` check at the end, changing only `ecutrho`, so the
  two cutoffs are not only ever changed together.

## 4. Run it

<!-- TODO (Ankon): exact command and runtime on your laptop for one SCF run. -->

## 5. Check your result

The settings are converged when increasing the cutoff (or the k-grid) changes
the total energy by less than **1 meV per atom**. Plot energy difference vs
cutoff and vs k-grid — the plateau is the lesson, not a single number.

## 6. Common mistake

Changing two things at once. If `ecutwfc` and `ecutrho` always move together,
you cannot tell which one your energy was actually sensitive to. This lesson
ends with a separate `ecutrho` check for exactly that reason.

## 7. Try it yourself

Repeat one cutoff point with a much coarser k-grid (for example 2x2x2).
How large is the energy error, and why is a coarse grid especially risky
for a small primitive cell?

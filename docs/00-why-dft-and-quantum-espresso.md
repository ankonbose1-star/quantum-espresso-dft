# Lesson 0 — Why DFT, and why Quantum ESPRESSO?

I am still learning DFT. Before Lesson 1, I want to write down why I am
learning it at all, and why I chose Quantum ESPRESSO. This page was
drafted with AI help from my own explanation, in my own words as far as
possible.

## Why compute materials at all?

A material's properties — whether it conducts, how stiff it is, how
ions move through it — come from its atoms and electrons. Experiments
measure these properties, but they do not always show the microscopic
reason behind them, and some experiments are expensive or difficult.
Computation gives another way: build a model of the crystal, calculate,
and see how the atomic structure and the electrons produce the property.
It does not replace experiment. It helps explain it.

## The many-body problem

In principle, everything about the electrons is in the many-electron
Schrödinger equation. In practice, we cannot solve it directly. The
wavefunction of N electrons depends on 3N coordinates — three for every
electron — so it grows impossibly large as the system grows. No computer
can store or solve that for a real material. We need a smarter
formulation that keeps the quantum physics but throws away the
impossible part.

## DFT: density instead of wavefunction

Density functional theory does exactly that. Instead of the wavefunction,
DFT works with the **electron density** — how much electronic charge is
at each point in space. The density depends on only 3 coordinates,
whether the system has ten electrons or ten thousand.

Two ideas make this legitimate. The Hohenberg–Kohn theorems say the
ground-state density determines the ground-state properties of the
system. The Kohn–Sham formalism then turns the interacting-electron
problem into a set of single-electron equations in an effective
potential, solved self-consistently: guess a density, build the
potential, solve for new states, get a new density, repeat until it
stops changing. That loop is the SCF calculation in every lesson here.

## The approximation I must not forget

One part of DFT is not known exactly: the exchange–correlation
functional. Practical calculations approximate it — LDA, PBE, PBEsol.
This is why my results are never exact. In Lesson 3, PBE gives MgO a
band gap of 4.48 eV, while the experimental gap is about 7.8 eV. The
calculation converged, the input was correct, and the answer is still
far from experiment, because the approximation itself has a known
weakness. Converged does not mean accurate. I try to remember that in
every lesson.

## Why Quantum ESPRESSO?

DFT is a theory, not a program. VASP, ABINIT, CASTEP and Quantum
ESPRESSO all implement it. I chose Quantum ESPRESSO for practical
reasons:

- **It is open source and free.** As a student, I cannot afford
  expensive commercial software. QE costs nothing to download and use.
- **It has many functions.** SCF, relaxation, DOS, band structure,
  phonons (DFPT), NEB — everything in these lessons runs in one suite.
- **Plane waves and pseudopotentials.** QE describes electrons with
  plane waves, which suits periodic crystals, and uses pseudopotentials
  so the inert core electrons do not need full treatment. That keeps
  calculations possible on my laptop.

QE is not better than every other package. It is capable, free, and
accessible — the right starting point for a student.

## The workflow in this repository

Every lesson follows the same chain:

1. **Structure** — build and understand the crystal first.
2. **SCF** — solve self-consistently for the density and energy.
3. **Convergence** — check the result does not change when cutoffs and
   k-points improve.
4. **Properties** — DOS, bands, phonons, barriers, elastic constants.
5. **Interpretation** — compare with experiment, state the limitations.

[Lesson 1](../01-mgo-bulk/01-convergence/README.md) starts with
convergence, because nothing after it means anything if the numbers are
not stable. The later lessons build on it:
[relaxation](../01-mgo-bulk/02-vc-relax/README.md),
[DOS](../01-mgo-bulk/03-dos-pdos/README.md),
[defects and NEB](../02-lif-neb/01-vacancy-endpoints/README.md),
[band structure](../01-mgo-bulk/04-band-structure/README.md),
[phonons](../01-mgo-bulk/05-phonon/README.md) and
[elastic constants](../01-mgo-bulk/06-elastic-constants/README.md).

## What this repository is, and is not

This is my learning record, not publication-ready research. The values
here are textbook-system results with known approximations and, in
places, convergence tests still missing. I document my mistakes because
they are where I learned the most.

The point is not to generate numbers. It is to understand how the
electrons and atoms inside a material produce the properties we
measure — and to know how much to trust each calculation along the way.

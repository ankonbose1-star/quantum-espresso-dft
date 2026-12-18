# Learning DFT with Quantum ESPRESSO

I am a materials engineering student learning density functional theory (DFT)
in public. This repository is not a collection of finished research results.
It is a step-by-step record of small, well-understood systems, written so that
another student can repeat each calculation, understand why each choice was
made, and learn from the mistakes I make along the way.

## How to use this repository

Start with Lesson 1 and work in order. Every lesson follows the same pattern:

1. **Crystal structure first** — what the material is before any input file.
2. **Predict before you run** — what result you expect, and why.
3. **Input, explained** — what the important lines mean.
4. **Run it** — the command, and roughly how long it took on a normal laptop.
5. **Check your result** — the value or test that tells you it worked.
6. **Common mistake** — one real mistake, and how to recognise it.
7. **Try it yourself** — one small change to make and explain.

## Lessons

| Lesson | System | What you will learn | Status |
|---|---|---|---|
| 1 | MgO bulk | Plane-wave cutoff and k-point convergence | In progress |
| 2 | MgO bulk | `vc-relax` and comparing the lattice parameter with experiment | Planned |
| 3 | MgO bulk | DOS and PDOS: reading which orbitals form the bands | Planned |
| 4 | LiF supercell | Building a vacancy supercell and relaxing both endpoints | Planned |
| 5 | LiF supercell | Climbing-image NEB and checking endpoint symmetry | Planned |

Earlier practice work (SnTe convergence, MoS2 adsorption) is kept separately
under `00-earlier-practice/` and labelled honestly, including its limitations.

## Ground rules I follow here

- Convergence before production runs: no result rests on untested settings.
- Every number in a lesson comes from an output file in this repository.
- Pseudopotentials are named and sourced, not redistributed here.
- Unpublished research systems stay private; only textbook systems are public.
- If a lesson contains a mistake, I correct it and note what changed.

## Tools

- Quantum ESPRESSO (`pw.x`, `dos.x`, `projwfc.x`, `neb.x`)
- SSSP pseudopotentials (Efficiency set, PBE) — check the SSSP page for the
  recommended cutoffs for your elements before you run.

## About me

Ankon Kumar Bose — Ceramic & Metallurgical Engineering undergraduate at RUET,
Bangladesh. [ORCID](https://orcid.org/0009-0003-8209-9904) ·
[LinkedIn](https://www.linkedin.com/in/ankon-kumar-bose)

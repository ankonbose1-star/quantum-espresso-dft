# Lesson 7 — MgO phonon dispersion

I calculated the phonon dispersion of bulk MgO with DFPT (ph.x), then
q2r.x and matdyn.x for the dispersion curve and phonon DOS.

## Prediction

Before running, I predicted the optical modes at Gamma would be much
higher than the acoustic modes. My reason was not fully right — I linked
it to the large band gap, but phonon frequency depends on bond stiffness
and atomic mass, not directly on the electronic gap. The direction of
the prediction was correct.

## Setup

- SCF first: [`MgO_scf.in`](MgO_scf.in), PBE lattice A = 4.249 Å from
  Lesson 2, ecutwfc 90 Ry, ecutrho 540 Ry, 8×8×8 k-grid,
  prefix `MgO_ph`, outdir `./phonon`.
- Phonons: [`MgO_ph.in`](MgO_ph.in), `ldisp = .true.`, 4×4×4 q-grid
  (8 irreducible q-points). For an insulator, ph.x computes the
  dielectric tensor and Born effective charges at Gamma automatically
  in this mode — I first thought `epsil = .true.` had to be added by
  hand; it does not.
- Force constants: [`MgO_q2r.in`](MgO_q2r.in).
- Dispersion: [`MgO_matdyn_disp.in`](MgO_matdyn_disp.in), path
  Γ–X–W–K–Γ–L–U–W–L–K.
- DOS: [`MgO_matdyn_dos.in`](MgO_matdyn_dos.in), 24×24×24 q-mesh.

The SCF and ph.x runs must share the same prefix and outdir, because
ph.x looks for `outdir/prefix.save`. Different prefixes fail.

## Result

At Gamma (first row of [`outputs/MgO.freq.gp`](outputs/MgO.freq.gp)):

- Acoustic modes: 0 cm⁻¹, as they must be.
- TO modes: 372.3 cm⁻¹.
- LO mode: 681.7 cm⁻¹.

The LO–TO splitting is large because MgO is ionic: the longitudinal
mode creates a macroscopic electric field that stiffens it. No negative
frequencies anywhere on the path, so the structure is dynamically
stable. In the phonon DOS the low
part is mostly Mg and the high part mostly O, because O is lighter.



## Plot

![MgO phonon dispersion](figures/MgO_phonon_dispersion_dos.png)

The plot script is [`scripts/plot_mgo_phonon.py`](scripts/plot_mgo_phonon.py).
It was written with AI help (Gemini) and checked against the raw
frequency data; I am still learning Python.



Run order: SCF, then ph.x, then q2r.x and matdyn.x in the folder that
contains the `MgO.dyn*` files. In this repository those raw files are
under `outputs/`, so copy them next to the inputs or run from `outputs/`.

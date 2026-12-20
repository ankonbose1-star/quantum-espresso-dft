# Lesson 5 — LiF climbing-image NEB: how expensive is one Li hop?

**Status: complete (20 December 2026).** Lesson 4 built and relaxed the
two endpoints: a charged Li⁺ vacancy at site A (endpoint 1) and the
same vacancy at neighbouring site B (endpoint 2). This lesson connects
them with a climbing-image nudged elastic band (CI-NEB) and measures
the **migration barrier** — the energy a Li⁺ must climb to hop into
the vacancy. That barrier is the quantity that decides how easily
lithium moves through a material, which is the core question behind
solid electrolytes for batteries.

**Result: barrier = 0.669 eV.**

![Barrier profile](figures/barrier_profile.svg)

## 1. Crystal structure first

Same cell as Lesson 4, nothing new to build: 2×2×2 repeat of the
primitive LiF cell at the PBEsol lattice (A = 4.007 Å), 15 atoms
(Li7F8), one Li⁺ vacancy, `tot_charge = 1`. The hop is between two
neighbouring Li sites 2.833 Å apart (A/√2). Halfway, the hopping Li⁺
must squeeze between two F⁻ ions — that bottleneck is where the
barrier comes from.

The NEB does not know which Li hops. Endpoint 2 is how you tell it:
"vacancy now at B" means B's Li hopped into A. `neb.x` then builds
the intermediate pictures (images) itself, relaxes them together
under spring forces so they stay spread along the path, and the
highest image (the climbing image) is pushed up to the saddle point.
The barrier is the saddle energy minus the endpoint energy.

## 2. Predict before running

Recorded before the input was written:

- **Author's prediction: barrier less than 0.1 eV.** Wrong by ~7×.
- **Mentor estimate: 0.5–1.0 eV**, because the hopping Li⁺ squeezes
  between two F⁻ in a strongly ionic, small-lattice crystal; 0.1 eV
  would mean near-liquid mobility. Confirmed.

Lesson: barrier scale follows lattice tightness and ionicity, not how
"small" the hopping ion feels.

## 3. The input, explained

`LiF_neb.in` has two parts. The `&PATH` part controls the band:

```text
BEGIN
BEGIN_PATH_INPUT
&PATH
   restart_mode = 'from_scratch'
   string_method = 'neb'
   nstep_path = 100
   ds = 1.0D0
   opt_scheme = "broyden"
   num_of_images = 7
   CI_scheme = "auto"
   path_thr = 0.05D0
/
END_PATH_INPUT
BEGIN_ENGINE_INPUT
... pw.x-like settings ...
BEGIN_POSITIONS
FIRST_IMAGE
ATOMIC_POSITIONS (angstrom)
... endpoint 1 final coordinates (Lesson 4) ...
LAST_IMAGE
ATOMIC_POSITIONS (angstrom)
... endpoint 2 final coordinates, rows 1-2 swapped (see §6) ...
END_POSITIONS
END_ENGINE_INPUT
END
```

- `num_of_images = 7`: 7 images total — 2 frozen endpoints + 5 moving.
- `CI_scheme = "auto"`: the highest image climbs to the saddle point.
- `path_thr = 0.05`: path converged when residual force < 0.05 eV/Å.
- `ds`: spring step between images.
- Engine part: identical settings to the Lesson 4 endpoints
  (60/480 Ry, 4×4×4 k-grid, `tot_charge = 1`, `mixing_beta = 0.2`,
  `mixing_mode = 'local-TF'`), with `calculation = 'scf'` — NEB moves
  the atoms, each image only needs an SCF. One change from the
  endpoints was forced on us: **smearing** (see §6).

The input is published exactly as run, including the AWS
`pseudo_dir = '/home/ubuntu/pseudo/SSSP_PBEsol_Efficiency'` — change
it to your own path (on the author's laptop it is
`/home/ankon/pseudo/SSSP_PBEsol_Efficiency`).

## 4. Run it

```bash
mpirun -np 8 neb.x -inp LiF_neb.in > LiF_neb.out
```

Note `-inp`, not pw.x's `-in`, and `neb.x` does not read stdin.

This run was done on a cloud VM (AWS, 8 cores, Quantum ESPRESSO
v.7.6) because the author's laptop (4 cores, QE v.7.5) needed
~85 s per image SCF against ~15 s on the VM. Wall time on AWS:
**18m 12s**. On the laptop the same run would take roughly 3–4
hours. Raw files are in `outputs/` (`LiF_neb.out`, `.path`, `.int`,
`.crd`, `.axsf`, `.xyz`, plus the per-image inputs `pw_1.in` /
`pw_2.in` that neb.x generates); the final profile data is
`data/LiF_neb.dat`, plotted by `scripts/plot_barrier.py`.

## 5. Check the result

From `outputs/LiF_neb.out`, final iteration:

```text
     activation energy (->) =   0.668614 eV
     activation energy (<-) =   0.668617 eV

     image        energy (eV)        error (eV/A)        frozen

         1      -6672.3851065            0.000578            T
         2      -6672.2572821            0.030168            F
         3      -6671.9299753            0.041666            F
         4      -6671.7164922            0.048125            F
         5      -6671.9299684            0.041661            F
         6      -6672.2572763            0.030202            F
         7      -6672.3851089            0.000352            T

     climbing image =  4

     neb: convergence achieved in  16 iterations
```

Checks that must pass, and do:

- **Converged, not just finished:** `neb: convergence achieved in
  16 iterations`, every image error < `path_thr` = 0.05 eV/Å.
  (Lesson 4's rule applies here too: JOB DONE does not mean
  converged.)
- **Endpoint symmetry:** images 1 and 7 differ by 0.0000024 eV —
  the two endpoints really are the same site, as Lesson 4 proved.
- **Profile symmetry:** images 2/6 and 3/5 match pairwise; the
  saddle sits exactly midway (image 4, reaction coordinate 0.5).
- **Barrier:** 0.668614 eV forward, 0.668617 eV backward →
  **0.669 eV**.

What this number is and is not: it is the PBEsol migration barrier
for one Li⁺ vacancy hop in a 16-atom cell at 12.5% vacancy
concentration, with a charged periodic cell and no finite-size
correction. It is a learning-grade number, honestly labelled — not
yet a publishable transport coefficient. Supercell-size and
image-count convergence are the obvious next tests (§7).

## 6. Common mistakes (all actually made)

1. **Fixed occupations killed every intermediate image.** The
   endpoints converged fine with `occupations = 'fixed'`, so the
   first NEB used it too. Image 1 converged; image 2's SCF accuracy
   oscillated at 0.01–0.05 Ry and never came down — on both the
   laptop and the VM, at `mixing_beta` 0.2, 0.1 and 0.05. Lowering
   beta only made the failure slower. Diagnosis: halfway through
   the hop the Li⁺ sits close to F⁻, the band gap nearly closes,
   and fixed occupations suffer charge sloshing. Fix: Gaussian
   smearing (`occupations = 'smearing'`, `smearing = 'gaussian'`,
   `degauss = 0.01`). The same image-2 structure then converged in
   16 SCF iterations, and the full NEB ran clean. **An insulator at
   the endpoints is not guaranteed an insulator at the saddle.**
2. **Atom-order trap in LAST_IMAGE.** Endpoint 1 row 1 is F, row 2
   is the hopping Li; endpoint 2 as relaxed has them swapped
   (row 1 Li at the origin, row 2 F). NEB interpolates row by row,
   so without swapping rows 1–2 of LAST_IMAGE, an F would try to
   travel to a Li site and the whole barrier would be garbage.
   Caught in review before running; the warning is also in
   Lesson 4 §6. **Always diff the endpoint rows before building
   the band.**
3. **`neb.dat` is not progress.** It is a restart copy of the
   `&PATH` namelist. Energies appear in `LiF_neb.out` after each
   iteration (`grep 'activation energy' LiF_neb.out`); the final
   profile is `LiF_neb.dat` (coordinate, relative energy, error).
4. **Wrong input skeleton first.** The first draft put `&PATH`
   outside `BEGIN_PATH_INPUT`/`END_PATH_INPUT`, used
   `calculation = 'relax'`, and left the cell vectors as `...`.
   The correct block structure is in §3. `calculation` must be
   `'scf'`: the band optimizer moves atoms, images only do SCF.
5. **Time estimate wrong by ~4×.** "30–60 minutes on the laptop"
   assumed endpoint-like SCF times. Cold-start SCF at intermediate
   images plus 5 images × ~16 iterations made it hours. Estimate
   from one image SCF, multiplied honestly.
6. **Restarting from a crashed run's `.save`** reproduced the
   Lesson 4 Davidson crash (`cdiaghg: S matrix not positive
   definite`). Delete the outdir and generated files
   (`LiF/`, `pw_*.in`, `neb.dat`, `LiF_neb.path`) before a fresh
   start.

## 7. Try it yourself

1. Rerun with 5 images instead of 7. Predict first: does the
   barrier move by more or less than 0.01 eV? Then check.
2. Rerun with `degauss = 0.005` and `0.02`. How much does the
   barrier depend on the smearing width that saved the SCF?
3. The saddle image (4) has the Li⁺ midway between sites. Measure
   its distance to the two nearest F⁻ from `outputs/LiF_neb.xyz`
   and compare with the endpoint Li–F distance (2.003 Å). That
   squeeze is the barrier, in one number.
4. Estimate a hop rate at 300 K from ν·exp(−0.669 eV / kT) with
   ν = 10¹³ s⁻¹, and say in one sentence why LiF is a poor Li-ion
   conductor despite containing lithium.

## Quick steps

- [ ] Endpoints relaxed and energies equal (Lesson 4).
- [ ] Predict the barrier, with a reason, before writing the input.
- [ ] Build `LiF_neb.in`: `&PATH` block, engine settings =
      endpoint settings, FIRST/LAST_IMAGE final coordinates.
- [ ] Swap LAST_IMAGE rows if atom order differs between endpoints;
      diff the rows to prove it.
- [ ] If intermediate-image SCF sloshes, add Gaussian smearing
      (`degauss = 0.01`) — do not just lower `mixing_beta`.
- [ ] Run `neb.x -inp`; watch `grep 'activation energy'`.
- [ ] Verify `convergence achieved`, all errors < `path_thr`,
      endpoint/profile symmetry; only then quote the barrier.

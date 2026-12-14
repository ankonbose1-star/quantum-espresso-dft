# Quantum ESPRESSO DFT

Quantum ESPRESSO DFT calculations — convergence tests, adsorption studies, and
analysis scripts — by Ankon Kumar Bose, an undergraduate student in Ceramic &
Metallurgical Engineering at Rajshahi University of Engineering & Technology
(RUET), Bangladesh.

ORCID: https://orcid.org/0009-0003-8209-9904
LinkedIn: https://www.linkedin.com/in/ankon-kumar-bose

## Contents

### SnTe convergence practice
A Quantum ESPRESSO practice calculation used to learn cutoff-energy convergence
testing. In this test, `ecutwfc` and `ecutrho` were changed together
(`ecutrho = 8 × ecutwfc`), and the total energy flattened after about 85 Ry.
Because both cutoffs moved together, this is a learning exercise rather than a
complete convergence study. Next step: a k-point convergence test at fixed
cutoffs.

### MoS2 adsorption (prior practice)
Earlier DFT practice on Li/Na adsorption on a MoS2 monolayer. Adsorption
energies from that work were −1.699 eV for Li and −1.090 eV for Na, with
estimated charge transfer of about 0.75e and 0.55e, respectively. Diffusion
barriers and ion transport were not calculated in that work.

## Notes
This repository documents methods I am learning. It is not presented as
published research. Unpublished thesis and manuscript work is kept private
until submission.

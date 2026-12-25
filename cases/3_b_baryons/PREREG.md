# B1. How much of the b-jet response difference between Herwig 7 and Pythia 8 is the number of b baryons, a number that is measured?

Written 2026-12-24 before the response was looked at by type of b hadron.

## How this came up, and what is already seen
The general scan (`jetscope.compare`, b jets in top pairs, 48,000 events per sample) first found the second kaon copy. In the content part that remained, one entry dominated: Herwig b jets carry 3.4 points more of their momentum in hyperons, worth -0.75% in response with Pythia slopes. Looking at the b hadrons in the stored list: 13.6% of Herwig b jets hold a Lambda_b against 3.8% in Pythia; all b baryons together about 21% against 5% (rough count). So the sign and rough size of the result are expected. What is not known is the response itself by b-hadron type, and what is left of the difference.

Measured: fraction of b baryons in Z decays 0.084 +- 0.011, B_s 0.100 +- 0.008, B0 = B+ = 0.408 +- 0.007 (HFLAV, https://hflav-eos.web.cern.ch/hflav-eos/osc/PDG_2020/). ATLAS already reweights Pythia 8 to these numbers in a top-mass measurement and lists 0.047 for Powheg+Pythia 8.2 (arXiv:2511.23091, Table 1). So neither the measured number nor the idea of reweighting is new. At low pT hadron colliders see more b baryons (Tevatron 0.198 +- 0.046, same page); jets here are above 50 GeV, where the fraction is expected to come down to the Z value (INFERENCE).

## Method
- Samples 68046 (Herwig 7 CH3) and 67992 (Pythia 8 CP5), top pairs. b jets, generated pT 50 to 300, |eta| < 1.3, matched within 0.2, jets with more than half their momentum in electrons or muons left out.
- Class of a jet: its weakly decaying b hadron with the largest momentum share. Baryon: Lambda_b, Xi_b, Omega_b. Meson: B0, B+, B_s, B_c. Jets with none stay as they are.
- Response of Herwig corrected for the second kaon copy: y = response - 0.925 x share of K0 made beyond 2.9 cm (0.925 from K1b, another sample).
- Weights per jet and per program, in each pT bin (50, 70, 100, 150, 300): baryons times 0.084 / f, mesons times 0.916 / (1 - f), with f the fraction of that program in that bin.
- D0 = mean y (Herwig) - mean y (Pythia); D1 = the same with weights. Average over pT bins with equal weights, and also weighted with the number of Herwig jets. Errors: 40 blocks.

## Decision (equal-weight average)
- EXPLAINS PART if D1 - D0 is at least 0.15% in size and 4 errors from zero.
- NEGLIGIBLE if |D1 - D0| is below 0.05% with an error below 0.03%.
- Otherwise: SMALL, with the number.
D1 is reported whatever it is, also if it is larger than D0. The split of what remains is descriptive.

## Checks
- Null: random classes with the same fractions must give D1 - D0 compatible with zero.
- The response of baryon jets minus meson jets is given for both programs. They pass through the same simulation, so they should agree within errors unless the decays differ.
- Sensitivity: f = 0.063, 0.084, 0.106 (about two measured errors), and 0.12.

## What it cannot say
Which program describes b jets better in general. The measured fraction is from Z decays, not from jets at the LHC.

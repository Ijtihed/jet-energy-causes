# R11. The reference built the way CMS builds it

*(Names in this file: B2 = case 4, T3 = case 7, R5 = case 9, R6 to R8 = case 10, R9 = case 11. "Agent P" = `../14_strange_setting/AGENT_REPORT.md`.)*

Written 2026-12-25 (time: see commit), after review P2 (`reviews/P2_physics.md`, points 1, 2, 3, 5) and before the calculation. This is a correction after a review, not a new test. The reviewer's estimate by hand was +0.46 +- 0.10 for gluon jets at 100 to 200 GeV, so the direction is known.

**What was wrong.** CMS builds the reference from the response difference of each flavour times the flavour fractions of the Z/photon + jet mixture in Pythia (arXiv:1607.03663, eqs. 26 and 27), at 200 GeV. R5 and R6 used the measured response of the jet opposite a Z boson. That number also contains differences between the samples (coupling 0.118 against 0.1244) and in the mixture. And the parts (kaons, protons and neutrons) were quoted for gluon jets alone, next to a total relative to Z + jet.

**Now.**
- Fractions F of gluon, u/d/s, c, b: jets opposite a Z boson, 150 to 300 GeV, Pythia record 35671, hadron label for b and c, parton label for the rest. About 2 million events.
- Reference = sum of F times (Herwig minus Pythia) of that flavour, 150 to 300 GeV, in the same multijet samples as the jets that are compared (63116, 63118).
- Gluon relative to this reference at 50 to 100, 100 to 200, 200 to 300 GeV; b jets in multijet events and in top pairs, with the fault and without (then taken out of the reference too).
- Parts relative to the reference, in two conventions: (1) kaons exchanged for charged pions, everything else fixed; (2) kaons exchanged for the average of all other particles.
- The LEP step relative to the reference.
- Errors: 40 blocks, all flavours of one sample together; 0.1% for the gluon label as in R6; 0.02 for each fraction.

**Which number leads from now on.** This one for gluon jets, because it follows the formula of CMS and because both sides come from one sample, so the coupling mostly drops out. The direct reference stays as a cross-check and both are shown. For b jets in top pairs the direct reference stays in front, because those samples and the Z + jet sample have the same coupling; the new one is shown next to it.
**Rule for "in use is larger":** as in R6, in use minus the absolute value above 2 errors.

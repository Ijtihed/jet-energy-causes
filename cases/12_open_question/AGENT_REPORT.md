# R3 hunt: why do Herwig and Pythia jets with the same particles respond differently?

2026-12-24, 22:49 to about 23:55. Predictions were written before each test (`LOG.md`). All numbers in % of the mean response, Herwig minus Pythia unless stated. Errors are statistical (40 blocks of events).

## Answer in short
**No single cause was found. The rest is not one shift; it splits into parts, and one part (b jets in top pairs, about +0.2) stays unexplained.**

| Jets | Rest at the start | After a better description of the content | and against an inclusive Pythia top sample | and only events without a second vertex within 2 mm |
|---|---|---|---|---|
| light, multijet | +0.170 +- 0.024 | +0.071 +- 0.026 | (same process) | +0.091 +- 0.031 |
| light, top pairs | +0.234 +- 0.050 | +0.162 +- 0.055 | +0.113 +- 0.046 | **+0.061 +- 0.061** |
| b, top pairs | +0.279 +- 0.048 | +0.252 +- 0.049 | +0.253 +- 0.048 | **+0.202 +- 0.060** |
| c, top pairs | +0.018 +- 0.107 | +0.095 +- 0.107 | +0.101 +- 0.091 | +0.067 +- 0.116 |
| b, multijet | +0.060 +- 0.126 | +0.124 +- 0.143 | (same process) | not run |
| c, multijet | +0.116 +- 0.104 | +0.224 +- 0.110 | (same process) | not run |

1. **Light multijet jets: at least half of the rest was the method.** Pythia jets weighted to carry Herwig's particle content, compared with plain Pythia, leave +0.084 +- 0.029 in the 55-term fit although there is no generator difference. Two better methods agree on +0.07 to +0.08 +- 0.03 for what is left.
2. **The two top samples are not the same process.** 68046 is inclusive, 67992 is semileptonic only. Two Pythia top samples (all-hadronic and semileptonic) differ from each other by +0.10 +- 0.07 with the same method. T24 below was made against the semileptonic sample only.
3. **A real detector effect was found that the method cannot see, but it is not the answer for Herwig minus Pythia.** b hadron decays make a second vertex next to the main one; the jet reconstruction of this release throws out every charged hadron that belongs to another vertex, however close. In events with another vertex within 0.5 mm, b jets lose 6.4 +- 0.1% and light jets 2.3 +- 0.15% of their response at equal content. It explains most of why multijet and top jets of the SAME generator differ (rest +0.43, falls by 0.28 +- 0.05; removed charged energy measured directly 0.21 +- 0.02). In Herwig minus Pythia the directly measured removed energy differs by only 0.044 +- 0.037 (b) and 0.048 +- 0.025 (light).
4. **b jets in top pairs keep +0.20 +- 0.06.** Flat in 19 variables, not in far decays, not in lepton decays, not in the tails.

The split-vertex loss is known to CMS: later releases (12_4_0, 13_0_0) keep charged hadrons of the first two other vertices within 2 mm (`PFPileUpAlgo.cc`); 10_6_25, used here, does not. It is not a discovery. New is at most its size here and that it enters generator comparisons.

## Table of causes
| Cause | Prediction | Measured | Verdict |
|---|---|---|---|
| C1 method: linear description of content | rest without generator difference | dressed Pythia minus Pythia: mj light +0.084 +- 0.029, tt light +0.06 +- 0.07, tt b +0.04 +- 0.06. Finer species, squares, 500 bent functions: mj light 0.170 to 0.071, tt light 0.234 to 0.162, tt b 0.279 to 0.252 | **supported for light jets (about half), excluded as the main cause for tt b** |
| C2 squares, products, change of spread | mj light below 0.08 | 0.119 alone, 0.088 with all others | part of C1 |
| C3 pT and eta inside cells | move above 0.05 | below 0.005 | excluded |
| C4 process of the top samples (inclusive against semileptonic) | P hadronic - P semileptonic: b +0.45, light +0.3 | b +0.086 +- 0.070, light +0.135 +- 0.063. With inclusive Pythia: b +0.274, light +0.113 +- 0.046 | b: excluded as main cause. light: **part (about 0.05)** |
| C5 wrong main vertex, C6 tails, selection, matching | rest gone after clipping 0.7 to 1.3 | 90 to 103% of it stays | excluded |
| C7 constant energy from outside the jet | rest x pT constant (factor 3.5 in %) | mj light 0.19, 0.18, 0.17, 0.16 from 50 to 300 GeV | excluded |
| C8 hand-over of other particles, far decays | b falls by 0.08 without them | falls by 0.03 | excluded as main cause (hint of 0.03, see below) |
| C9 particle against antiparticle | needs new reading | - | not tested |
| C10 beam spot, pileup, conditions | differences in position or number of vertices | position equal within 2 micrometres, vertices 18.009 and 18.018 +- 0.016, z spread equal, same release, tags and pileup library | excluded |
| C11 quark/gluon label | - | parton label is 0 for all Herwig jets, cannot be used. In Pythia, gluon minus quark leaves +0.035 +- 0.055 (mj) | not tested directly |
| C12 rounding, C13 leptons and gen-jet definition | rest falls without lepton and tau jets | b +0.255, light +0.249 (before 0.279, 0.234) | excluded |
| C14 statistics | halves disagree | halves agree within 1.7 errors | excluded |
| C15 charged energy lost to a split vertex | removed energy H - P: tt b -0.12 to -0.30, tt light -0.10 to -0.25 | -0.044 +- 0.037, -0.048 +- 0.025. Rest in clean events with matched process falls by 0.076 +- 0.049 (b), 0.052 +- 0.045 (light). The effect itself is confirmed (multijet minus top -0.213 +- 0.019) | **real effect, but excluded as the main cause of H - P; about 0.05 of it** |
| Jet energy subtraction (known) | - | makes 0.15 +- 0.01 of multijet minus top within one generator, nothing in H - P | excluded for H - P |
| Neighbouring jets, tau jets, slopes that depend on pT (for multijet minus top) | rest falls below 0.2 | stays 0.4 to 0.6 | excluded |

## Direct look at the candidates (T24)
Charged pT removed from the jet because the track belongs to another vertex within 2 mm, in % of the generated jet pT, at equal content (56,000 and 54,000 top events, 12,000 multijet events each):

| Pair | Predicted | Measured |
|---|---|---|
| Pythia light, multijet minus top | -0.2 to -0.4 | **-0.213 +- 0.019** |
| Herwig - Pythia, tt b | -0.12 to -0.30 | **-0.044 +- 0.037**, failed |
| Herwig - Pythia, tt light | -0.10 to -0.25 | **-0.048 +- 0.025**, failed |
| Herwig - Pythia, multijet light | 0 +- 0.05 | +0.023 +- 0.022 |
| Pythia multijet light, with b jet minus without | +0.3 to +0.45 | +0.15 +- 0.09, too small |

By the rule written before the test, split vertices do not make the Herwig - Pythia rest. They give about 0.05 of it.

## What the six values say together
Last numbers of each row above (mj b, mj c: flexible description, all events): average **+0.11 +- 0.02**, chi2 4.6 for 5 degrees of freedom (+0.09 +- 0.02 with mj light from all events). A common shift of 0.18 has become about 0.1. The value for mj light moved between 0.06 and 0.12 with the choice of the description, so I would not claim 0.1 as a real effect either: my estimate of the uncertainty from the description is 0.04 (INFERENCE).

## Failed or weak points
- Failed: split vertices as the cause of Herwig minus Pythia (T24, both top values below the predicted range).
- Failed: the charged part of (P hadronic - P semileptonic) light jets stays at +0.235 +- 0.063 in clean events (I predicted below 0.15). The total does go to zero.
- One prediction was only half met: tt b in clean events was to fall below 0.15; it is +0.15 +- 0.07 against semileptonic and +0.20 +- 0.06 against inclusive Pythia.
- The split-vertex idea came after looking at T1 and T21. It was then tested with new quantities (T23, T24, T27). The first look at T24 with a fifth of the data agreed with the idea for Herwig minus Pythia; the full data did not.
- "Clean" events are chosen with reconstructed vertices. If Herwig and Pythia split vertices in different jets, the choice itself can shift the rest a little. Not checked.
- About 130 numbers were compared in the scans over variables (T21). The b jets with a charm radius above 2 cm (+0.96 +- 0.28, photons) are a hint from looking, not a result.
- The table at the top mixes two descriptions: tt light and tt c against inclusive Pythia use 55 terms + pT, eta, rings, species steps; tt b and multijet use the flexible one. For tt b both give the same (0.274 and 0.253; clean 0.198 and 0.202).
- T24 counts electrons and muons near the jet as well; the CMS code removes only charged hadrons. The effect on the differences was not checked.

## Most likely cause, with my honest probability
- Light jets (multijet and top): the rest is the sum of an incomplete description of the content and, in top, of unequal processes. **About 70%** that nothing from the generators is left above 0.05.
- b jets in top pairs: +0.20 +- 0.06 is left, cause unknown. **About 50%** that it is a real difference handed over by the generator (no suspect left that passed a test; decays far from the beam line give only 0.03), 30% method or process in some way not seen, 20% fluctuation.
- Split vertices as the main cause of Herwig minus Pythia: **below 5%** after T24.

## What I would run next
1. The clean decision for tt b: the same events simulated twice (Herwig events with status 11 changed to 2 before Geant4). Nothing else separates hand-over from physics.
2. b jets with a charm radius above 2 cm, with the photon energy as the prediction: +0.7 in H - P, 0 between two Pythia samples. This tests a hint and can explain only 0.03 of the 0.2. Needs about four times more events (public: 75 and 145 million).
3. Repeat the 55-term method with a Pythia sample against a second Pythia sample of the SAME process and another tune (CP5down, CP5CR1: records 67846, 67842) to get the true uncertainty of the method.
4. For the thesis text: compare inclusive with inclusive, never 68046 with 67992 alone; and quote the split-vertex loss as a known effect.

## Count
31 named tests were run (between T0 and T30, with T2b, T3b, T4x and T5x; T9, T10 and T25 were not run as such, T11 was not possible), plus 68 comparisons inside the scan T21. Files are in this folder; the output texts are in `out/`.

## Note on CHECK_BY_MAIN.md
That file was written in this folder by the main session at about 23:34, before the final T24. It calls the "difference between Herwig and Pythia" of the split-vertex loss new. After the full data that difference is not established (0.044 +- 0.037 and 0.048 +- 0.025). Only the rate of events with a second vertex within 0.5 mm differs clearly: Herwig inclusive 12.83 +- 0.09%, Pythia semileptonic 13.59 +- 0.09%, Pythia all-hadronic 13.21 +- 0.13%.

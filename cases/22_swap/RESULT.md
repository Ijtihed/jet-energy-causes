# H4. Result of the swap test: both parts are real effects of the predicted size

25 December 2026. Rule: [PREREG.md](PREREG.md), written before any event of this test existed. The analysis program was committed before any reconstructed jet existed. A note on two particles that were not exchanged was committed before the result was looked at ([NOTE_BEFORE_RESULT.md](NOTE_BEFORE_RESULT.md)).

The same 480 generated events went through the CMS detector simulation three times: unchanged, with neutral kaons handed over as charged pions of the same momentum (K), and with neutrons and hyperons handed over as charged pions (N). 605 of 606 jets have a partner in all three. A = measured change of the response over the change that the table of causes predicts. A = 1: the table is right. A = 0: the fitted slope has nothing to do with these particles.

| Exchange | A | Verdict by the rule | My prediction | Mean change of the response |
|---|---|---|---|---|
| K: neutral kaons | **0.88 ± 0.09** | CONFIRMED | CONFIRMED (70%), 0.95 | +3.99 ± 0.51% at a mean share of 13.4% |
| N: neutrons and hyperons | **1.01 ± 0.07** | CONFIRMED | CONFIRMED (65%), 0.95 | +5.66 ± 0.52% at a mean share of 15.5% |

## Checks
| Check | Result |
|---|---|
| a. Were the particles exchanged? | N: all 8,959. K: 11,480 of 11,482. **By the letter of the check (none left) K misses it by two particles.** They come from D mesons that decayed outside the beam pipe, where my change of the program does not reach. Without these two events A = 0.88 ± 0.09, the same verdict |
| b. Changed program without an exchange against the unchanged CMSSW | exactly the same energy in all three calorimeters in 20 of 20 events |
| c. Jets with less than 1% of the exchanged kind: mean change zero? | K: +0.53 ± 0.93% (151 jets). N: +1.34 ± 0.83% (185 jets). Both within 2 errors |

## Also reported, without a rule
| | K | N |
|---|---|---|
| Jets with a share below 15% | 0.30 ± 0.36 | 1.00 ± 0.34 |
| Jets with a share above 15% | 0.91 ± 0.09 | 1.01 ± 0.08 |
| Slopes from multijet events in place of top pairs | 0.91 ± 0.09 | 1.07 ± 0.08 |
| Kinds apart | K0_L 0.76 ± 0.13, K0_S 1.10 ± 0.19 | neutrons 0.91 ± 0.09, hyperons 1.25 ± 0.17 |

- Nearly all of the information comes from jets with a large share. For kaons the jets with a small share give 0.30 ± 0.36: two errors below 1, less than one error above 0. They alone would not show the effect.
- K0_L alone is 1.8 errors below 1, hyperons 1.5 errors above 1. Not enough to say that a slope is wrong.

## What it means
The parts "neutral kaons in the place of pions" and "neutrons and hyperons" of the table are now more than a fit: if these particles are exchanged, the simulated response changes, by the predicted amount within about 10%. If the kaon part of the gluon row (-0.50%) were scaled by 0.88 it would be -0.44%. That is within the errors of the table, so I leave the table as it is.

## What it does not show
- **Other content (+0.41% in the gluon row) was not exchanged.** It is a sum of many small terms and stays a fit.
- **Only gluon jets of 100 to 200 GeV, from Pythia, without pileup.** Quark jets and Herwig jets were not tested.
- **The test uses the detector simulation of CMS, as the table does.** Whether Geant4 treats kaons and neutrons as nature does is another question.
- **It says nothing about the amounts.** That Herwig has too many kaons is shown by LEP, not by this test.
- Events were chosen for a large share of these particles, so it is a test of the slope, not a measurement in typical jets.

# H4. Result of the swap test: both simulated response changes are consistent with the predicted sensitivities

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
The parts "neutral kaons in the place of pions" and "neutrons and hyperons" of the table are now more than a fit: if these particles are exchanged, the simulated response changes, and the change agrees with the prediction within its errors of 7 to 9%. **That is not the same as "right within 10%":** the 95% intervals are 0.70 to 1.07 (K) and 0.86 to 1.16 (N). It is a test of how sensitive the response is to a kind of particle. It does not confirm the whole table. If the kaon part of the gluon row (-0.50%) were scaled by 0.88 it would be -0.44%. That is within the errors of the table, so I leave the table as it is.

## What it does not show
- **Other content (+0.41% in the gluon row) was not exchanged.** It is a sum of many small terms and stays a fit.
- **Only gluon jets of 100 to 200 GeV, from Pythia, without pileup.** Quark jets came later ([H5](../23_swap_quark/RESULT.md)). Herwig jets were not tested.
- **The test uses the detector simulation of CMS, as the table does.** Whether Geant4 treats kaons and neutrons as nature does is another question.
- **It says nothing about the amounts.** That Herwig has too many kaons is shown by LEP, not by this test.
- Events were chosen for a large share of these particles. What this means for ordinary gluon jets is calculated below.
- **The exchange is artificial.** The momentum stays, so the energy changes a little with the mass. Neutral particles become charged, the total charge of the event is not kept, tracks bend and shower differently, and particles outside the jet are exchanged too. No change of the hadronisation in nature looks like this. It is a controlled change at the entrance of the detector.

## Added after a reader had recalculated the result (25 December 2026, evening)
The reader took the stored numbers of the jets, wrote a separate calculation and got the same values (0.881 ± 0.093 and 1.014 ± 0.074). Its further points, calculated here with `python -m jetscope.swap`. No rule, the result was known.

| | K | N |
|---|---|---|
| Line that need not go through zero: A | 0.79 ± 0.13 | 0.88 ± 0.10 |
| its value at zero share | +0.78 ± 0.68% | +1.36 ± 0.62% |
| Weight of the jets with a share above 15% in A | 95% | 97% |
| **Weighted back to ordinary gluon jets** | **0.85 ± 0.10** | **1.03 ± 0.08** |
| Error of A from the errors of the slopes in the table, not included above | 0.02 | 0.02 |

- **Free line.** Both values go down by about 0.1 and both agree with 1 within 1.7 errors. The value at zero share is 1.1 and 2.2 errors above zero. Without exchanged particles nothing should change, so the line through zero is the right one if particles outside the jet do not matter. Both arms are compared with the same base simulation, so a chance fluctuation there moves both in the same direction.
- **Enriched jets.** 21% of all gluon jets of 100 to 200 GeV have a share of kaons above 15%, 24% for neutrons and hyperons (1,615 generated jets, before the choice of events). So these jets are not rare, the choice made them two times as frequent. All jets above 15% were in chosen events; the others count 7.7 times to make up for the events that were left out. In ordinary jets, too, about 90% of the weight comes from jets above 15%.

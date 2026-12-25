# H5. Result of the swap test in ordinary quark jets: both parts confirmed, each with an error of 11 to 14%

25 December 2026. Rule: [PREREG.md](PREREG.md), committed at 19:48 before any event of this test existed; the programs at 19:49, before any simulated event. The result was calculated once, at 22:32, after check (a).

The test of H4 again, with two differences: jets from u, d and s quarks in place of gluons, and **no choice of events by content**. The first 480 events with a quark jet of 100 to 200 GeV went through the CMS detector simulation three times: unchanged, with neutral kaons handed over as charged pions of the same momentum (K), and with neutrons and hyperons handed over as charged pions (N). 548 of 549 quark jets have a partner in all three. A = measured change of the response over the change that the table of causes predicts.

| Exchange | A | 95% interval | Verdict by the rule | Shown within 25%? | My prediction | Mean change of the response |
|---|---|---|---|---|---|---|
| K: neutral kaons | **1.04 ± 0.11** | 0.81 to 1.27 | CONFIRMED | no | CONFIRMED (65%), 0.95 | +2.50 ± 0.61% (predicted +2.71%) at a mean share of 10.3% |
| N: neutrons and hyperons | **0.86 ± 0.14** | 0.59 to 1.15 | CONFIRMED | no | CONFIRMED (70%), 1.0 | +2.17 ± 0.60% (predicted +2.00%) at a mean share of 7.0% |

**The stricter question is not answered by these jets alone.** With ordinary jets the intervals are too wide to show agreement within 25%. I gave that a chance of 35%.

**Gluon and quark jets together** (weighted mean, a calculation without a rule, because H4 was known):

| | H4, gluon jets | H5, quark jets | Together | 95% interval |
|---|---|---|---|---|
| K | 0.88 ± 0.09 | 1.04 ± 0.11 | **0.94 ± 0.07** | 0.80 to 1.08 |
| N | 1.01 ± 0.07 | 0.86 ± 0.14 | **0.98 ± 0.07** | 0.85 to 1.11 |

The two tests agree with each other (chi-square 1.2 and 1.0 for one degree of freedom each). Together both intervals lie within 25% of 1. The mean assumes that the table is equally good or bad for both kinds of jets, which is not shown.

## Checks
| Check | Result |
|---|---|
| a. Were the particles exchanged? At most 0.1% may be left | passed. K: 1 of 9,746 left. N: 0 of 7,139 left |
| b. Changed program against unchanged CMSSW | not repeated, same program as in H4 |
| c. Jets with less than 1% of the exchanged kind: mean change zero within 3 errors? | passed. K: -1.74 ± 0.88% (253 jets), **2.0 errors, not comfortable**. N: -0.27 ± 0.73% (356 jets) |

## Also reported, without a rule
| | K | N |
|---|---|---|
| Line that need not go through zero: A | 1.08 ± 0.14 | 0.81 ± 0.16 |
| its value at zero share | -0.44 ± 0.68% | +0.55 ± 0.62% |
| Jets with a share below 15% | 1.72 ± 0.46 | 1.81 ± 0.59 |
| Jets with a share above 15% | 1.00 ± 0.12 | 0.83 ± 0.14 |
| Slopes from multijet events in place of top pairs | 1.26 ± 0.14 | 1.07 ± 0.17 |
| Kinds apart | K0_L 1.05 ± 0.21, K0_S 1.03 ± 0.14 | neutrons 0.83 ± 0.17, hyperons 0.94 ± 0.33 |
| Error of A from the errors of the slopes in the table, not included above | 0.01 | 0.01 |

- **The jets were not chosen, but the information still comes from the rich ones.** 122 of 548 jets have more than 15% kaons and carry 95% of the weight. For neutrons and hyperons it is 90 jets and 97%.
- **The value at zero share.** In H4 it was above zero for both exchanges (+0.78 and +1.36%). Here one is below and one above zero, both within one error. So the shift in H4 does not come back.
- **Which slopes.** With the lower slopes of multijet events the kaon part gives 1.26 ± 0.14, 1.9 errors above 1. The rule named the slopes of top pairs beforehand, because the table is made for top pairs. I had expected trouble in the other direction (A near 0.85).

## Added after a reader had recalculated the result (25 December 2026, late evening)
The reader took the stored numbers of the quark jets, wrote a separate calculation and got the same values (1.041 ± 0.114 and 0.858 ± 0.140). It proposed one more check. A gives jets with a large share more weight. For the calibration the plain average counts, where every jet has the same weight. No rule, the result was known.

| Mean change of the response | Predicted | Measured | Measured minus predicted |
|---|---|---|---|
| Quark jets, K | +2.71% | +2.50% | -0.21 ± 0.56% |
| Quark jets, N | +2.00% | +2.17% | +0.17 ± 0.57% |
| Gluon jets of H4, K | +4.07% | +3.99% | -0.08 ± 0.50% |
| Gluon jets of H4, N | +4.90% | +5.66% | +0.76 ± 0.48% |

All four averages agree with the prediction within 1.6 errors. The errors, about half a percent, are as large as the parts of the gluon row themselves, but these jets were changed much more than Herwig and Pythia differ: here all of these particles were exchanged.

Two limits that the reader named and that stay:
- The narrow interval of gluon and quark jets together says nothing about each kind of jet alone.
- Below a share of 15% both values of the quark jets lie well above 1 (1.72 ± 0.46 and 1.81 ± 0.59), one value of the gluon jets well below. None is a clear disagreement. A response that depends on the rest of the jet is not excluded.

## What it means
The two parts of the table that carry the kaon question were tested with really exchanged particles in both kinds of jets that the gluon row compares, and four of four tests are consistent with the predicted size. In quark jets this holds for jets that nobody chose by content.

## What it does not show
- **It is not a proof of accuracy.** In quark jets alone the true change could be 0.81 to 1.27 times the predicted one for kaons, and 0.59 to 1.15 times for neutrons and hyperons (95% intervals).
- **Other content was not exchanged.** It stays a fit.
- Only Pythia jets, 100 to 200 GeV, no pileup. b and c jets and Herwig jets were not tested.
- The detector simulation is the one the table uses. Whether Geant4 treats these particles as nature does is another question.
- It says nothing about how many of these particles there are.
- The exchange is artificial, as in H4: neutral particles become charged, and particles outside the jet are exchanged too.

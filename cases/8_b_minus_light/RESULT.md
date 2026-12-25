# R4 result: FAULT DOMINATES (rule in PREREG.md, run once, 2026-12-24, 23:05)
Herwig 7 (68046, all W decays) against a mixture of the three Pythia 8 samples (67840 hadronic, 67992 one lepton, 67800 two leptons) with the measured W decay fractions. Top pairs, 50 to 300 GeV, |eta| < 1.3. In % of the mean response. Slopes of Pythia. "Faults" = kaons made beyond 2.94 cm (0.33) and a1 mesons beyond 3.59 cm (0.03), both found by the scan.

## b minus light: the quantity a flavour uncertainty is about
| Herwig minus Pythia | Total | Content | Faults | Rest |
|---|---|---|---|---|
| **55 terms** | **+0.45 +- 0.06** | +0.02 +- 0.04 | **+0.36 +- 0.01** | +0.07 +- 0.07 |
| Ten terms | +0.45 +- 0.06 | -0.06 +- 0.04 | +0.36 +- 0.01 | +0.14 +- 0.06 |
| 55 terms, 50-70 GeV | +0.19 +- 0.12 | -0.03 +- 0.06 | +0.08 +- 0.01 | +0.15 +- 0.12 |
| 70-100 GeV | +0.42 +- 0.13 | +0.11 +- 0.06 | +0.23 +- 0.01 | +0.08 +- 0.13 |
| 100-150 GeV | +0.56 +- 0.16 | +0.05 +- 0.06 | +0.57 +- 0.02 | -0.05 +- 0.15 |
| 150-300 GeV | +1.13 +- 0.20 | -0.23 +- 0.08 | +1.31 +- 0.06 | +0.05 +- 0.17 |

By the rule: FAULT DOMINATES with ten and with 55 terms. The rest is CONSISTENT WITH ZERO with 55 terms and OPEN with ten terms (2.3 errors).
Multijet events (63116, 63118): total +0.06 +- 0.13 = content -0.28 +- 0.08, faults +0.46 +- 0.04, rest -0.11 +- 0.13. There content and fault cancel.

## Single flavours, equal processes
| 55 terms | Total | Content | Faults | Rest |
|---|---|---|---|---|
| b | +0.04 +- 0.05 | -0.57 +- 0.02 | +0.36 +- 0.01 | +0.25 +- 0.05 |
| light | -0.41 +- 0.05 | -0.59 +- 0.03 | none | +0.18 +- 0.05 |

Prediction (b jets move little, light more): b from +0.25 to +0.25, light from +0.21 to +0.18. The process mismatch did not make the rest. The rest is alike for both flavours and cancels in b minus light.

## Control: Pythia against Pythia, different W decays (55 terms)
| | b, rest | light, rest | b minus light, rest |
|---|---|---|---|
| hadronic minus one lepton | +0.09 +- 0.07 | +0.11 +- 0.06 | -0.02 +- 0.09 |
| two leptons minus one lepton | -0.16 +- 0.08 | **-0.32 +- 0.10** | +0.16 +- 0.11 |
So the method leaves up to 0.3% for one flavour between two processes of the same program (R3 finds up to 0.45% between multijet and top-pair light jets). **The rest of a single flavour is therefore partly a limit of the method.** In b minus light it stays within 1.5 errors of zero.

## High momentum (records 63076 and 63078, multijet, read and run 2026-12-24, 23:20, same script)
| 55 terms, relative to light jets | Total | Content | Faults | Rest |
|---|---|---|---|---|
| b, 300-500 GeV | +2.92 +- 0.37 | -0.12 +- 0.13 | **+2.81 +- 0.24** | +0.24 +- 0.29 |
| b, 500-1000 GeV | +3.18 +- 0.55 | -0.15 +- 0.17 | **+2.89 +- 0.35** | +0.43 +- 0.41 |
| c, 300-500 GeV | +1.21 +- 0.25 | -0.21 +- 0.09 | **+1.32 +- 0.11** | +0.10 +- 0.22 |
| c, 500-1000 GeV | +1.15 +- 0.30 | +0.11 +- 0.11 | **+1.11 +- 0.14** | -0.07 +- 0.27 |

c jets were not named in the rule, so they are exploratory. c relative to light, 50 to 300 GeV: top pairs -0.10 +- 0.10 = -0.20 +0.19 -0.09 +- 0.09; multijet +0.10 +- 0.11 = -0.05 +0.23 -0.08 +- 0.10.
**From 50 to 1000 GeV, for b and for c, the rest relative to light jets (55 terms) is within 2 errors of zero in every step (largest: -0.32 +- 0.19, b in multijet events, 100 to 150 GeV), and the rise with momentum is the fault.** The light jets themselves: -0.42 +- 0.07 = content -0.52 +- 0.03, rest +0.10 +- 0.06 at 500 to 1000 GeV.

## What it means
In these public samples the b-to-light difference between the two programs, the part that would enter a flavour uncertainty, is essentially a simulation fault: +0.36 of +0.45%, and all of it above 100 GeV.
Not known: whether CMS uses these samples, or samples with the fault, for its uncertainty. CMS compares with the Z/photon + jet mixture, not with light jets in top pairs.
The reviewer's arithmetic from the older table (+0.41, content -0.05, faults +0.37, rest +0.11) had shown the direction before this run.


**Coupling.** The Herwig multijet samples run with a strong coupling of 0.1244, the Z + jet and top-pair samples with 0.118. For b jets this changes the response by -0.06 +- 0.05% (`../10_gluon_jets/RESULT_COUPLING.md`), so it does not matter here.

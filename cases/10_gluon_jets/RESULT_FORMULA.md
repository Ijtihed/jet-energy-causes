# Gluon and b jets with the reference that CMS uses (2026-12-25)

Plan: `PREREG_FORMULA.md`. This is a correction after a review, not a new test: totals and parts had been given relative to different zero points. Recomputed by `python -m jetscope.gluons`.

**Mixture** (jet opposite a Z boson, Pythia, 150 to 300 GeV): 23.7% gluon, 62.5% u, d, s, 8.9% c, 4.8% b.
**Reference** = sum of fraction times (Herwig minus Pythia): **-0.37 +- 0.09%**. Measured directly in Z + jet: -0.32 +- 0.13%. The two agree.

| Relative to the mixture, % | 50 to 100 GeV | 100 to 200 GeV | 200 to 300 GeV |
|---|---|---|---|
| Gluon jets | +0.25 +- 0.16 | **+0.11 +- 0.14** | +0.45 +- 0.27 |
| In use by CMS (Pythia 6.4, Herwig++ 2.3) | +1.44 | +1.11 | +0.92 |
| b jets in top pairs | +0.25 +- 0.11 | **+0.64 +- 0.13** | +1.60 +- 0.29 |
| the same, kaons simulated twice taken out | +0.19 | +0.05 | -0.16 |
| In use by CMS, size | 0.48 | 0.48 | 0.48 |

**With all copies removed** (kaons and the other hadrons that are simulated twice, found on 2026-12-25): multijet events -0.42 +- 0.26 (50 to 100 GeV), -0.44 +- 0.16, +0.30 +- 0.63, **-0.29 +- 0.30 (300 to 500)**, -0.23 +- 0.39 (500 to 1000). These are the numbers of the first version of the table; the second version is in case 19. The next line and the table above take out the kaons only. For top pairs the direct Z + jet reference is used in front (same coupling): +0.59 +- 0.15 as simulated and -0.05 +- 0.16 without copies, 100 to 200 GeV.

b jets in multijet events: 100 to 200 GeV +0.15 +- 0.17 (without the fault -0.38), 300 to 500 GeV +2.85 +- 0.37 (+0.12), 500 to 1000 GeV +3.13 +- 0.54 (+0.32).

**Why the gluon number is small: parts that cancel** (100 to 200 GeV, relative to the mixture): kaons -0.53 +- 0.04, protons and neutrons +0.40 +- 0.04, other content +0.37 +- 0.03, the fault in the reference -0.09, rest -0.04 +- 0.10. Sum +0.11.
"Kaons" means here: kaons in the place of charged pions, everything else fixed. With kaons in the place of the average particle the two largest parts are -0.26 and +0.25. The cancellation is there in both ways of counting, its size is not unique.

**With the LEP rates of kaons and protons in both programs** the gluon number changes by +0.1 +- 0.13, so it stays small. The earlier sentence "for gluon jets the difference is gone" was about gluon jets alone (-0.27 to +0.04), not about this quantity.

**The reviewer's estimate** (+0.46 +- 0.10, by hand) had left out c, b and the dependence on momentum. The criticism itself was right: total and parts must use the same reference.

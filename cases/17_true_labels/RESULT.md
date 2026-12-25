# E2 result: LABEL CONFIRMED for light-quark and for gluon jets (2026-12-25, run once)

Rule: `PREREG.md` (commit afb9204) with the amendment on the gluon radius (a69ccc1), both before any response of these jets was read. Output: `result.txt`; with the old radius of 0.25, no rule: `result_near.txt`.

**Question.** The Herwig 7 multijet files hold the parton list of the wrong event, so my gluon and light-quark numbers rested on a repair. In top pairs both programs store the right partons. Do jets with this true label agree?

| Herwig 7 minus Pythia 8, 100 to 200 GeV, % | Top pairs, true label | Multijet, repaired label, equal coupling | Difference | Verdict |
|---|---|---|---|---|
| u, d, s jets | -0.51 +- 0.12 | -0.58 +- 0.11 | +0.07 +- 0.17 | **LABEL CONFIRMED** |
| gluon jets | -0.21 +- 0.17 | -0.13 +- 0.09 | -0.08 +- 0.20 | **LABEL CONFIRMED** |

**The gluon number for the proposal** (fixed beforehand: quoted if the error is below 0.25): relative to the measured jet opposite the Z boson **+0.12 +- 0.21%** from top pairs. Multijet events at equal coupling: +0.20 +- 0.16%. In use at CMS (Herwig++ 2.3 minus Pythia 6.4): +1.11%.

| Other steps, alone, % | Top pairs, mean | Top pairs, median | Multijet, mean, equal coupling |
|---|---|---|---|
| u, d, s, 50 to 100 GeV | -0.60 +- 0.08 | -0.70 +- 0.08 | -1.36 +- 0.29 |
| u, d, s, 200 to 300 | -0.75 +- 0.30 | -1.10 +- 0.31 | -0.73 +- 0.27 |
| gluon, 50 to 100 | +0.04 +- 0.18 | +0.11 +- 0.20 | +0.02 +- 0.12 |
| gluon, 200 to 300 | +0.27 +- 0.37 | +0.13 +- 0.40 | +0.21 +- 0.26 |

(50 to 100 GeV, u, d, s: the two samples differ by 2.5 errors, +0.76 +- 0.30. In this step the multijet row is the weaker one: few light-quark jets, and E1 shows that the straight line fails there.)

**Checks.** W quark pairs found: 100.7% of the expected number in Herwig, 100.0% and 99.9% in Pythia. Extra parton in 74% of the events of all four samples. Shares among light jets: u, d, s ratio 1.03, gluon 0.95 with radius 1.0 (0.79 with 0.25, which failed the check and led to the amendment).

**Predictions.** u, d, s "-0.35, SUSPECT or UNCLEAR" (70%): **wrong**, it is -0.51 and confirmed. The auditor's number of -0.30 +- 0.12 (from an assumption about gluon shares) is not supported either. Gluon alone -0.4 +- 0.2, CONFIRMED (65%): right, value -0.21. Gluon relative to Z + jet -0.1: it is +0.12 +- 0.21.

**Limits.** The label is the parton of the hard process, before radiation. Jets near the extra gluon are there by chance in 4% (100 to 200 GeV) to 9% (50 to 100 GeV) of the cases. One process, |eta| < 1.3, 50 to 300 GeV.

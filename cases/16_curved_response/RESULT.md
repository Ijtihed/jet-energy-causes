# E1 result: THE LINE FAILS as a general rule; the three main numbers do not move (2026-12-25)

Rule: `PREREG.md` (commit 558ddaa, before any fit). Output: `result.txt`. Test of the tool with known content parts: passed in all 16 cases (`e1_result.py closure`).

**What was tested.** The table of causes computes the content part with straight lines. Here the response may be any function of the content (boosted trees, doubly robust, no jet judged by trees that have seen it).

**Verdict by the rule.** The three rows used in the proposal are fine, but only 17 of 22 rows are (19 were needed): **THE LINE FAILS**.

| Rows where the straight line is off | Line | Any function | Difference | Rest before | Rest after |
|---|---|---|---|---|---|
| u, d, s jets, multijet, 50 to 100 GeV | -0.32 | -0.59 | -0.27 +- 0.08 | -0.74 +- 0.28 | -0.47 |
| c jets, top pairs, 50 to 100 | -0.03 | -0.18 | -0.15 +- 0.06 | -0.29 +- 0.14 | -0.14 |
| c jets, multijet, 50 to 100 | +0.19 | -0.08 | -0.27 +- 0.07 | -0.20 +- 0.19 | +0.07 |
| gluon jets, 50 to 100 | +0.37 | +0.48 | +0.11 +- 0.05 | -0.01 +- 0.11 | -0.12 |
| gluon jets, 200 to 300 | +0.49 | +0.24 | -0.26 +- 0.09 | +0.06 +- 0.25 | +0.31 |

| Main rows | Line | Any function | Difference |
|---|---|---|---|
| gluon jets, 100 to 200 GeV | +0.24 | +0.18 | -0.06 +- 0.04 |
| b jets, top pairs, 100 to 200 | -0.03 | -0.08 | -0.06 +- 0.04 |
| b jets, multijet, 300 to 500 | +0.08 | +0.15 | +0.07 +- 0.11 |

(%, Herwig 7 minus Pythia 8, relative to the Z + jet mixture.)

**What it means.** Below 100 GeV part of what the table called "rest" is content after all: the response is not a straight line in the shares there. With all 56 terms the rest of light jets at 50 to 100 GeV falls to -0.38, of c jets in top pairs to -0.01. The rests above 100 GeV and the kaon fault are not affected.

**What changes.** As fixed beforehand: the table of causes gets the new content sum, the difference is a column of its own, and its size goes into the error of the rest.

**Predictions that failed.** "THE LINE HOLDS" (70%): wrong. "With 56 terms the rest of light jets at 50 to 100 GeV stays above 1.5 errors" (60%): wrong, it is -0.38 +- 0.28.

**Limits.** Same jets, same content terms as before: this tests the straight line, not the choice of terms (the 56-term run does, without a rule). It is still a calculation with the detector response of Pythia, not a simulation of changed jets.

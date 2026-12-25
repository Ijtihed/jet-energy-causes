# R5 result: with the fault NOT COVERED, without it COVERED

**Newer:** the numbers on the front page use the reference that CMS builds, flavour by flavour ([RESULT_FORMULA](../10_gluon_jets/RESULT_FORMULA.md)). The reference below is measured directly with the jet opposite a Z boson. The two agree (-0.37 +- 0.09 and -0.32 +- 0.13), and the rule below was judged with the direct one.

**With all copies removed (2026-12-25).** "Without" below takes out the kaons only (and a1 mesons in top pairs). Other hadrons are simulated twice too ([case 15](../15_thesis_question/RESULT.md)). And below the fault is taken out of the jets only, while the reference still holds a little of it (0.11%, from its b and c jets). With all copies out of both: top pairs +0.14 +- 0.14, -0.05 +- 0.16, -0.34 +- 0.28; multijet -0.47 +- 0.28, -0.49 +- 0.19, +0.25 +- 0.66, -0.34 +- 0.32, -0.28 +- 0.40. The verdict COVERED does not change. The front page uses these.

**R5b, the final table (2026-12-24, 23:40). Reference: the jet that balances a Z boson, 150 to 300 GeV: -0.324 +- 0.126 %** (24,829 Herwig and 12,680 Pythia jets from 15.4 million events each).

| b jets relative to Z + jet, % | Jet momentum, GeV | With the fault | Without | Fault |
|---|---|---|---|---|
| multijet | 50-100 | -0.37 +- 0.27 | -0.54 +- 0.28 | +0.16 +- 0.03 |
| | 100-200 | +0.10 +- 0.20 | -0.51 +- 0.19 | +0.62 +- 0.06 |
| | 200-300 | +2.28 +- 0.69 | +0.55 +- 0.65 | +1.73 +- 0.34 |
| | **300-500** | **+2.80 +- 0.38** | **-0.01 +- 0.32** | +2.81 +- 0.24 |
| | **500-1000** | **+3.08 +- 0.54** | **+0.19 +- 0.43** | +2.89 +- 0.35 |
| top pairs | 50-100 | +0.21 +- 0.14 | +0.05 +- 0.14 | +0.16 +- 0.01 |
| | 100-200 | +0.59 +- 0.15 | -0.09 +- 0.15 | +0.68 +- 0.02 |
| | 200-300 | +1.55 +- 0.30 | -0.30 +- 0.28 | +1.85 +- 0.12 |

Rule: NOT COVERED with the fault (6.1 errors above 0.48 at 300 to 500 GeV), COVERED without it.
How the reference was reached: 7.7 million events gave -0.491 +- 0.169, which missed my limit of 0.15 on the error. Reading went on to all 15.4 million Pythia events and as many Herwig events. The decision depended on the error only (amendment in PREREG.md). Check at 60 to 150 GeV: -0.365 +- 0.053 against -0.496 +- 0.153 before.
My prediction was -0.5: 1.4 errors away.
The three references (-0.66 photon + jet, -0.49 and -0.32 Z + jet) give the same verdicts.

---
# First version, with photon + jet as reference (rule in PREREG.md, run once, 2026-12-24, 23:25)
b jets, Herwig 7 minus Pythia 8, relative to the photon + jet mixture at 150 to 300 GeV. |eta| < 1.3, in % of the mean response. This is the quantity behind the CMS flavour uncertainty (arXiv:1607.03663, eqs. 25 to 27). The number in use for b jets is -0.48 at all momenta, from Pythia 6.4 and Herwig++ 2.3.

| Sample | Jet momentum, GeV | With the fault | Without | Fault |
|---|---|---|---|---|
| multijet | 50-100 | -0.03 +- 0.34 | -0.20 +- 0.34 | +0.16 +- 0.03 |
| | 100-200 | +0.44 +- 0.28 | -0.18 +- 0.28 | +0.62 +- 0.06 |
| | 200-300 | +2.62 +- 0.72 | +0.89 +- 0.68 | +1.73 +- 0.34 |
| | **300-500** | **+3.14 +- 0.43** | **+0.33 +- 0.38** | +2.81 +- 0.24 |
| | **500-1000** | **+3.42 +- 0.58** | **+0.53 +- 0.48** | +2.89 +- 0.35 |
| top pairs | 50-100 | +0.54 +- 0.24 | +0.39 +- 0.24 | +0.16 +- 0.01 |
| | 100-200 | +0.93 +- 0.25 | +0.25 +- 0.25 | +0.68 +- 0.02 |
| | 200-300 | +1.89 +- 0.36 | +0.04 +- 0.34 | +1.85 +- 0.12 |

- Largest excess over 0.48 with the fault: 6.2 errors (300 to 500 GeV). Without it no bin is more than 2 errors above 0.48. The rule looked at the multijet rows. The top-pair rows were fixed as an addition.
- Reference: photon + jet -0.66 +- 0.06 (53,392 Herwig and 130,375 Pythia jets).
- **The reference is the weak spot.** From 60 to 150 GeV photon + jet gives -0.95 +- 0.08 and Z + jet -0.50 +- 0.15, 2.7 errors apart. By the rule half of that (0.23) went into the error, and it dominates the errors below 200 GeV. Possible reasons, not tested: the share of gluon jets differs between the programs, and CMS uses one fixed mixture. The error is common to all rows: it moves them together and cannot make a rise with momentum.
- "Covered" is a weak statement where errors are 0.3 to 0.7.

## What may be said
If the b-jet number were renewed with samples like these, the fault would enter at up to six times the size in use. With the fault removed, the difference is no larger than the number in use, within errors.
Not said: that the number in use is right or wrong, that CMS plans to use such samples, or that this is a new uncertainty.
Consistency: an earlier reading of NanoAOD files with ten times more events gave b jets, Herwig over Pythia, +2.35 +- 0.16% at 300 to 400 and +2.75 +- 0.26% at 400 to 550 GeV (`agents_raw/F_data.md`); here +2.47 +- 0.36% at 300 to 500 GeV before the reference is subtracted.


**Coupling.** The Herwig multijet samples run with a strong coupling of 0.1244, the Z + jet and top-pair samples with 0.118. For b jets this changes the response by -0.06 +- 0.05% (`../10_gluon_jets/RESULT_COUPLING.md`), so it does not matter here.

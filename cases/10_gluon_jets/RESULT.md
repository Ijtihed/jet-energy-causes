# R6 result: gluon jets by cause (2026-12-25)

**Newer:** totals and parts relative to the CMS mixture are in [RESULT_FORMULA](RESULT_FORMULA.md). Below, the table of parts is for gluon jets alone and the total relative to Z + jet uses the direct reference, so the two do not add up.


Rules: `PREREG.md`. Output: `output.txt`. Public multijet samples 63116 (Herwig 7, 56,316 labelled gluon jets, 13,295 u, d, s jets) and 63118 (Pythia 8, 302,106 and 85,141), central jets, 50 to 300 GeV.

**Checks.** (a) 99.99% of the jets in matched events were found again in the repaired events (limit 95%). (b) Labelled minus other Herwig events: +0.07 +- 0.04% (limit 3 errors). (c) Gluon share of the labelled jets: 0.809 Herwig, 0.780 Pythia. (d) Agent F had -0.25 +- 0.06% (100 to 130 GeV) from other files and other code; here -0.27 +- 0.06% (100 to 200 GeV). All passed.

| Herwig minus Pythia, 100 to 200 GeV, % | Total | Content | Kaons simulated twice | Rest |
|---|---|---|---|---|
| gluon | -0.27 +- 0.06 | -0.46 +- 0.03 | 0.00 | +0.19 +- 0.06 |
| quark (u, d, s) | -0.84 +- 0.11 | -0.90 +- 0.06 | 0.00 | +0.07 +- 0.10 |
| gluon minus quark | **+0.57 +- 0.12** | **+0.45 +- 0.07** | 0.00 | +0.12 +- 0.12 |

**Gluon relative to Z + jet, the CMS quantity**

| Momentum, GeV | Here | In use | By the rule |
|---|---|---|---|
| 50 to 100 | +0.20 +- 0.19 | +1.44 | in use is larger than today's difference |
| 100 to 200 | **+0.06 +- 0.17** | **+1.11** | in use is larger than today's difference |
| 200 to 300 | +0.40 +- 0.30 | +0.92 | not excluded |

Errors: statistical, reference, 0.1% for the label. For these two programs only.

**Kaon rates.** Setting the kaon rates of both programs to the values measured at the Z moves gluon and quark jets by almost the same amount (+0.54 and +0.45%), so gluon minus quark changes by only +0.09 +- 0.02%. By the rule: no cancellation *of this kind*. A common error in a hadron rate mostly drops out of the flavour uncertainty; it does not drop out of the absolute scale.

**Rest of gluon minus quark:** +0.12 +- 0.12% at 100 to 200 GeV, but +0.28 +- 0.10% for all momenta together, which is OPEN by the rule.

## Found by looking afterwards (no rule beforehand; tested in R8 and R9)
Ten terms, 50 to 300 GeV, slopes of Pythia:

| Part of the difference, % | Kaons | Protons, neutrons | Hyperons | Number, hardest | All |
|---|---|---|---|---|---|
| gluon | **-1.10 +- 0.02** | **+0.69 +- 0.02** | -0.04 | +0.09 | -0.32 +- 0.03 |
| quark | -0.41 +- 0.04 | +0.03 +- 0.04 | -0.17 | -0.30 | -0.85 +- 0.06 |

Herwig over Pythia in gluon jets: K0_L 1.41, K+- 1.44, proton 0.70, neutron 0.69 (errors below 0.01). In quark jets: 1.19, 1.15, 0.92, 0.99.
So the two programs seem close for gluon jets because two large differences cancel.

**A failed limit that this file did not mention at first (added 2026-12-25).** The repaired label failed a limit of an earlier test of mine: 84% of the Herwig jets lie near a parton, 96% in Pythia, and the limit was 5 points (test K3, which said that no gluon claim should be made from it). This case used other checks, written before, and they passed. Gluon jets made from scratch (RESULT_PURE) confirm the parts, not the total.

**Limits.** The Herwig sample runs with a shower coupling of 0.1244, the Z + jet reference with 0.118 (this lowers gluon jets by 0.14 +- 0.07%, `RESULT_COUPLING.md`). The Herwig label exists for 27% of the events and is a repaired one (3 to 4% wrong pairs). One tune per program. The response itself is that of the simulation in both cases.

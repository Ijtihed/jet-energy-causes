# R8 result: CONFIRMED. The cancellation in gluon jets is there without any repaired label (2026-12-25)

Rules: `PREREG.md`. Output: `output.txt`. Generator only, 18,000 events per setting and process, about 19,000 pure gluon jets and 13,000 pure quark jets each, 50 to 300 GeV.

| Herwig 7 (coupling 0.118) over Pythia 8 | Predicted | Found |
|---|---|---|
| K+-, gluon jets | 1.33 to 1.53 | **1.466 +- 0.024** |
| protons, gluon jets | 0.62 to 0.77 | **0.694 +- 0.025** |
| K+-, quark jets | 1.05 to 1.25 | 1.196 +- 0.026 |
| protons, quark jets | 0.85 to 1.05 | 0.857 +- 0.036 (at the edge) |
| response of gluon jets from kaons | below -0.8% | **-1.01 +- 0.06%** |
| response of gluon jets from protons and neutrons | above +0.45% | **+0.72 +- 0.06%** |
| change of a ratio with the coupling | below 0.05 | 0.02 |

All pass. In the public multijet samples with the repaired label (R6) the two parts were -1.10 +- 0.02 and +0.69 +- 0.02%. So neither the label repair nor the coupling makes the effect.

**Coupling.** Between 0.118 and 0.1244 the total content part of gluon jets changes by -0.14 +- 0.07%, see `RESULT_COUPLING.md`.

**Limit.** Plain 2 to 2 production. The slopes of the response come from the Pythia multijet sample.

# G2 result: with the older programs my method gives the older numbers; the double simulation is in the 2015 samples too (2026-12-25)

Rules: `PREREG.md`, with two amendments on the parton label (commits b215bc5 and b20c238) and one on the number of events, all before any response of these samples was read; test C2 was written after C was seen. Outputs: `result.txt`, `result_c.txt`, `result_c2.txt`. Each run once.

## A and B: the gluon number
D = gluon jets minus light-quark jets, multijet events, percent of the response.

| D at 50 to 100 GeV | This method | CMS files | Verdict by the rule |
|---|---|---|---|
| B: Herwig++ (CUETHS1) minus Pythia 6 (Z2*) | **+1.99 +- 0.26** | +1.85 in use (Herwig++ 2.3 minus Pythia 6.4) | **POSITIVE CONTROL PASSED** |
| A: Herwig++ (CUETHS1) minus Pythia 8 (CUETP8M1) | **+2.08 +- 0.24** | +2.50, files of 2018 | **UNCLEAR** |
| Control: Pythia 8, flat minus falling spectrum | -0.02 +- 0.18 | 0 | fine |
| This project: Herwig 7 (CH3) minus Pythia 8 (CP5) | +1.42 +- 0.32 | | |

At 100 to 200 GeV: B +2.20 +- 0.63 (in use +1.38), A +2.36 +- 0.71 (2018: +2.13), this project **+0.49 +- 0.12**.

**Why A is UNCLEAR.** It agrees with the files of 2018 (first condition), but it is not more than 3 errors above this project's own value in the same step (second condition: 2.08 against 1.42 +- 0.32). That own value is high because of the light-quark jets in multijet events at 50 to 100 GeV, the weakest step of the project (test E2, true label, gives gluon minus light quark +0.64 +- 0.20 there). The verdict stays UNCLEAR.

**What the split says** (no rule). Gluon jets alone, 50 to 100 GeV, slopes of the Pythia of the pair:

| Part of the response, % | Kaons | Protons, neutrons | Other content | Rest | Total |
|---|---|---|---|---|---|
| Herwig++ minus Pythia 8 (2015) | **+0.88 +- 0.04** | -0.10 +- 0.04 | +0.98 +- 0.03 | +0.05 +- 0.10 | +1.81 +- 0.12 |
| Herwig 7 minus Pythia 8 (2016) | **-1.02 +- 0.03** | +0.70 +- 0.03 | +0.09 +- 0.02 | +0.11 +- 0.09 | -0.12 +- 0.10 |

The kaon part changed its sign. Herwig++ makes fewer kaons than Pythia, Herwig 7 makes more. So the large gluon number of the older programs is not an error of theirs or of this method, and the small one of today is not a sign that the programs now agree.

**Why +1.85 here and less in the table of causes** (added 25 December 2026 after a check). The table of case 19 lists +1.44 for gluon and −0.23 for light-quark jets in the same step, which makes +1.67. Both come from the same CMS file. The gluon number falls quickly with momentum. Here it is averaged over a falling spectrum (momentum to the power of −5), like this sample; the table takes it at the mean momentum of its own jets, which is higher. Against +1.67 the control would pass too (0.8 errors with the 0.3% of the rule).

**Tables that carry the name Herwig 7** (added 25 December 2026). Public code of the CMS jet group holds flavour tables of 2018 with this name (`miquork/jecsys3`, `rootfiles/flavor/Autumn18_V3_MC_Herwig7_*`). By the same formula they too give a larger gluon number than this project. A script next to them (`minitools/fullSimShapes.C`) calls the sample Herwig++. With Herwig++ my method gives a large gluon number, with Herwig 7 it does not, so I expect Herwig++ behind these tables. This is a question to the group, not a result. The tables are working files and not approved by CMS, so their numbers are not quoted here.

## C and C2: particles simulated twice
**C: UNCLEAR.** b jets in top pairs: response per unit of momentum in K0 made beyond 2.94 cm +0.981 +- 0.008 in Herwig++, but the Pythia 8 files of 2015 hold practically no such K0, so the difference has an error of 2.2.

**C2: PRESENT IN THE OLD SAMPLES** (control inside the same sample, rule written before the slopes near the beam were looked at).

| K0 made at | 1 to 2 cm | 2 to 2.9 cm | 2.94 to 4 cm | 4 to 8 cm |
|---|---|---|---|---|
| Herwig++ 2015, b jets | -0.023 +- 0.005 | **-0.030 +- 0.007** | **+0.937 +- 0.010** | +0.983 +- 0.013 |
| Herwig++ 2015, c jets | -0.014 +- 0.008 | -0.009 +- 0.014 | +0.954 +- 0.027 | +0.961 +- 0.023 |
| Herwig 7 2016, b jets | -0.041 +- 0.010 | -0.046 +- 0.013 | +0.872 +- 0.018 | +0.876 +- 0.029 |

Beyond the limit minus 1 to 2.9 cm: +0.96 +- 0.16 (b jets, Herwig++).

**b minus light jets in the old top pairs** (descriptive): -0.06 +- 0.06, +0.76 +- 0.08, +1.67 +- 0.17% at 50 to 100, 100 to 200, 200 to 300 GeV. The kaon copies alone make +0.17, +0.82, +2.0 of that. CMS correction files of 2018: +0.06, +0.53, +1.11. INFERENCE: these files contain the fault as well. They do not name their samples.

## Predictions
A: +2.3 and PROGRAMS EXPLAIN IT (70%): the value is right (+2.08), the verdict wrong. B: +1.7: it is +1.99 +- 0.26, passed. C: PRESENT (75%): wrong by the rule (UNCLEAR). C2: PRESENT (90%), slope before the limit below 0.1: right.

## Limits
Herwig++ 2.7 with CUETHS1 is not the version in use (2.3). The errors of the CMS files are not public; I took 0.3%. Above 100 GeV the old multijet samples hold few jets. The files of 2018 do not say with which Herwig they were made. More on this question, with documents: [COMPARISONS.md](../../COMPARISONS.md).

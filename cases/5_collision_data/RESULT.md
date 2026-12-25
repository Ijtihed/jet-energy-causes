# D1 result: NEITHER, provisional (rule in PREREG.md with amendments 1 and 2, judged once, 2026-12-24 22:22)
Visible K0_S (two-pion decays, 1 to 10 GeV, 0.5 to 4 cm from the beam) inside jets of 70 to 300 GeV, in events with another jet above 500 GeV. CMS JetHT data of 2016, 2.4 million events read, certified sections only.

| | Probe jets | K0_S per jet, relative to Pythia 8 |
|---|---|---|
| CMS collision data | 39,940 | **0.77 +- 0.05 (stat) +- 0.08 (assigned, 10%)** |
| Herwig 7, CMS settings | 72,544 | **1.40 +- 0.10** |
| Pythia 8 CP5 | 111,789 | 1 |

By the rule both programs are off: 2.6 errors for Pythia, 4.7 for Herwig. The data lie on the far side of Pythia, away from Herwig.

Checks
- Lifetime: 0.70, 0.79, 0.84, 0.59 (errors 0.05 to 0.07), probability **0.047, just below the limit of 0.05. By the rule the verdict is therefore provisional.** The last bin (long flight) is lowest, which is what a lower tracking efficiency in data would do.
- Radius 4 to 20 cm: 0.73 +- 0.04. Few vertices 0.75 +- 0.05, many 0.81 +- 0.09. Early files 0.76 +- 0.06, late 0.78 +- 0.06. Mass peak: 497.4 MeV in data, 497.7 in simulation, width 4.8 in both. Pythia halves 1.00 +- 0.07.
- Herwig over Pythia repeats G1 (1.38) in other samples.

Lambda: 1.12 +- 0.30 in data, 0.90 +- 0.32 in Herwig, relative to Pythia. No statement.

**What can be said.** For Herwig's kaon content to be right, CMS would have to find K0_S in data with only 55% of the efficiency it has in simulation. The checks give no sign of a loss that large. So the extra kaons of the CMS Herwig settings are not supported by collision data, in line with the Z-pole comparison (B2).
**What cannot be said.** That Pythia has too many kaons. A 23% deficit could be partly or fully tracking. This needs the standard CMS efficiency corrections or a control sample. A task for the traineeship.
Comparison at detector level by one person with public data. Not a CMS result.

## How many jets are there for the real measurement? (counted for the plan, 25 December 2026)
The plan compares gluon jets with quark jets. Quark jets are found opposite a Z boson. Counted in the first 12,025,712 of 45,235,604 events of record 30522 (DoubleMuon, Run 2016G, certified sections): Z of more than 30 GeV, leading jet with |eta| below 1.3, back to back with the Z.

| Jet momentum | Jets |
|---|---|
| 70 to 100 GeV | 11,438 |
| 100 to 200 GeV | 8,803 |
| 200 to 300 GeV | 1,274 |
| together | 21,515 |

Scaled to all events of 30522 and 30555 (Run 2016H, 48,912,812 events) this is about 168,000 jets, four times the 39,940 of the first look. Its error of about 6% would become 3%. The count used the small NanoAOD files; the lists of kaons are in the MiniAOD files of the same data. This is a count, not a measurement: whether the tracking can be controlled to that level is open.

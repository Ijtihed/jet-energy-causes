# D1. Visible K0_S (and Lambda) in jets: CMS collision data against Pythia 8 and Herwig 7

Written 2026-12-24 (commit e48ba8a at 18:46), before any candidate in collision data was compared with simulation. Seen: number of candidates per event in 1,500 data events (2.3 K0_S, 0.74 Lambda), and G1: visible K0_S per jet are 38% more frequent in the CMS Herwig sample than in Pythia.

## Question
Which kaon content do jets in CMS collision data support: that of Pythia 8 CP5 or that of the CMS Herwig 7 settings, which also overshoot the Z data by about 30% (B2)?

## Samples
- Data: JetHT, Run 2016G, MiniAOD, record 30508. Certified luminosity sections only (`data/golden2016.json`, record 14220). As many events as can be read in about an hour (about 1 million), files in list order.
- Pythia 8 CP5: multijet HT 1000 to 1500, record 63078, and HT 700 to 1000, record 63139. Herwig 7 CH3: records 63076 and 63137. About 50,000 events each. The two HT ranges are combined with their cross-section weights (from the records), the same for both programs.

## Selection, the same everywhere, on reconstructed objects only
- Leading jet above 500 GeV, |eta| < 2.4. Such events are always kept by the unprescaled trigger HLT_PFJet450, so no trigger information is needed. The leading jet itself is not used.
- Probe jets: all other jets with pT 70 to 300 GeV, |eta| < 1.3, jet identification (neutral hadron and photon fractions below 0.9, charged hadron fraction above 0), no other jet above 30 GeV within 0.8.
- Candidates: from the stored lists, within 0.4 of the jet axis, pT 1 to 10 GeV, decay point 0.5 to 4 cm from the beam line for the main result (the 2016 tracker had known data-simulation differences further out, arXiv:2201.05578 sec. 7), extrapolated back to the first vertex within 0.5 cm along the beam. Mass window and sidebands as in G1.

## Observable
Visible K0_S per probe jet, Y, reweighted to the jet pT spectrum of the data in bins 70, 100, 150, 200, 300. R_data = Y(data) / Y(Pythia), R_H = Y(Herwig) / Y(Pythia). Errors: 40 blocks of events.

## Decision
Position f = (R_data - 1) / (R_H - 1): 0 means Pythia is right, 1 means Herwig.
Systematic error assigned beforehand on R_data: 10% (size of the data-simulation agreement for K0_S found by CMS in Z events, arXiv:2201.05578).
- DATA PREFER PYTHIA if R_data is closer to 1 and Herwig is off by more than 2 total errors. DATA PREFER HERWIG the other way round. NEITHER if both are off by more than 2. OPEN if neither is off by more than 2.

## Checks (reported in any case; if one fails the verdict is called provisional)
1. Lifetime: R_data in four bins of proper decay length (mass x radius / pT) must be flat within 2 errors (chi2 probability above 5%).
2. Radius 4 to 20 cm against 0.5 to 4 cm.
3. Few against many vertices.
4. Early against late files.
5. Mass peak position and width in data against simulation.
6. Pythia split in halves gives R = 1 within 2 errors.

## Lambda
Same observable, descriptive only (G1: Lambda does not predict protons and neutrons; the programs differ by 9%).

## What it cannot say
Nothing about neutrons, protons or kaons above 10 GeV. It is a comparison at detector level, not a corrected cross section. It is not a CMS result.

## Amendment 1 (2026-12-24 19:03, after a dry run on Pythia HT 700 to 1000 alone: 213 probe jets from 86,374 events; no data and no Herwig yield seen)
The HT 700 to 1000 samples pass the hard-jet cut in 1% of the events and add about a tenth. HT 1500 to 2000 is added for both programs (same weights by cross section), and HT 1000 to 1500 is read to 120,000 events. HT above 2000 stays out (about 3%, INFERENCE from the cross sections).

## Amendment 2 (2026-12-24, after the dry run on Pythia only: null 1.12 +- 0.12 for K0_S, 0.0235 per jet; no data and no Herwig yield seen)
The statistical error would be about as large as the systematic one. All samples are enlarged, for this reason alone: Pythia 63078 to 600,000 events and 63094 to 120,000, Herwig 63076 and 63092 to the same numbers or their end, data to 3 million events. The rule does not change. The verdict is computed once, after all reads have ended.

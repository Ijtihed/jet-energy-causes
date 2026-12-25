# B2. CMS's Herwig 7 and Pythia 8 settings against electron-positron data, and the order of the settings

Written 2026-12-24 before any run (commit 3291bcb at 18:14).

## What raised the questions
- B1: 21% of b jets hold a b baryon in the CMS Herwig 7 top-pair sample, 5% in Pythia 8. Measured in Z decays: 8.4 +- 1.1%.
- Agent N: the CMS Herwig sample has more kaons in jets than Pythia, while ATLAS (Herwig 7.1.6) and LEP comparisons of default Herwig 7 have fewer.
- Read in the published configurations (`literature/src/fragments`): the block `hw_7p1SettingsFor7p2` reads the Herwig file `snippets/Tune-Q2.in`, which sets AlphaQCD:AlphaIn to 0.1244. In the multijet requests JME-RunIISummer20UL16wmLHEGEN-01292 and -01295 this block comes after `herwig7CH3AlphaS` (0.118). In the top-pair request TOP-RunIISummer20UL16wmLHEGEN-00129 it comes before.

## Test 1: which value is used?
Read both orders with the Herwig 7.2.2 of CMSSW_10_6_30_patch1 and ask for the final value with `get`.
- ORDER MATTERS if the multijet order ends at 0.1244 and the top order at 0.118.
- Otherwise the suspicion is dropped and said so.
Which public records were made with which order is then read from the provenance stored in the records, not assumed.

## Test 2: b baryons at the Z pole
e+e- to hadrons at 91.2 GeV, at least 20,000 events per setting, Herwig 7.2.2: (T) settings of the top request, (M) of the multijet request, (D) Herwig default. Pythia 8 with CP5. Only final-state shower and hadronisation matter here.
f = weakly decaying b baryons / all weakly decaying b hadrons in Z to b b events.
- SETTINGS MISS THE MEASUREMENT if f is outside 0.084 +- 0.022 (two measured errors) by more than 3 statistical errors.
- LHC ENVIRONMENT if f at the Z agrees with 0.084 within that range for Herwig T. Then the 21% comes from something that happens only in proton collisions, and the reweighting of B1 to the Z value must be presented as an assumption.

## Test 3: strange and baryon content at the Z pole (descriptive)
Mean number per event and share of the energy: pi+-, K+-, K0_S, p, n, Lambda, Xi, and the ratio to measured averages (PDG hadron multiplicities at the Z, as stored in the Rivet analysis PDG_HADRON_MULTIPLICITIES). No verdict, a table.

## Test 4 (written 2026-12-24, commit 11d47cc at 18:30, after tests 1 to 3 were seen): where do the extra strange hadrons come from?
Seen: with the CMS settings Herwig 7.2.2 makes 1.28 times the measured charged kaons and 1.36 times the measured K0 at the Z; its own default 1.03 and 1.10. Read in the files of 7.2.2: default PwtSquark 0.292 together with PartonSplitter:Split uds, SplitPwtSquark 0.824 (gluons split into strange pairs too). The snippet Tune-Q2.in sets PwtSquark to 0.737 and leaves the gluon splitting alone.
Suspicion: the tune was fitted for a program in which gluons split only into u and d, so strangeness is now made twice.
Test: settings T plus `PartonSplitter:Split ud` (name X).
- CONFIRMED if both kaon rates come within 10% of the measured value and the b-baryon fraction changes by less than 3 points.
- REJECTED if either kaon rate stays above 1.2 times the measured value.
Otherwise PARTLY.

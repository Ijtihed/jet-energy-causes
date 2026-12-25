# C1. Same events, affected against corrected hand-over: is the hand-over code the cause?

Written 2026-12-24 15:41, before any event was simulated by us. Real CMSSW from the public CERN software area (cvmfs), not a reimplementation.

## Provenance, checked first
FACT, from the CERN Open Data records 63137, 63076, 63139, 63078, 68046, 67992: the detector simulation step (SIM) of all six samples ran in **CMSSW_10_6_17_patch1**, global tag 106X_mcRun2_asymptotic_v13. Generation ran in other releases (Herwig: 10_6_30_patch1 and 10_6_24; Pythia: 10_6_19_patch3 and 10_6_18).
FACT, from the tagged source files: 10_6_17_patch1 follows a decay product only if it has status 2. From 10_6_31_patch1 on, the official fix is a setting, `g4SimHits.Generator.FixOfFinalStateRadiation`, which also follows status above 3. Default: off.

## C1a. Controlled events
One hand-made event per case, read from a HepMC file: a B0 (status 2, pT 60 GeV, eta 0.3) flies from the origin to radius r and decays to K0 (pT about 20 GeV, status S) + pi+ + pi-. The K0 becomes, at the same point, one K0_S or K0_L with status 1. No vertex smearing.
Grid: S = 2, 11; child K0_S, K0_L; r = 1.0, 2.0, 2.8, 3.0, 4.0, 8.0 cm.
Controls: K+ (status 1) in place of the K0; a K0 with status 11 made at the origin; a D0 (status 2) between B0 and K0.
Code: (P) 10_6_17_patch1 as it is, the production version; (F0) a later 10_6 release, setting off; (F1) the same release, setting on; (R) 10_6_17_patch1 rebuilt with only the status condition changed, as the setting does.
Read out: the list of simulated tracks (type, momentum, parent, start), and the energy left in the calorimeters over 20 repeats per case.
N = summed momentum of neutral kaons that enter the detector (each decay chain counted once) / momentum of the one kaon in the generator event.
- **Mechanism verified** if N = 2.00 +- 0.02 in P and F0 exactly for S = 11 and r above 2.9 cm, and N = 1.00 +- 0.02 in all other cells and in every cell of F1 and R.
- **Refuted** if N = 1.00 in P for S = 11 and r above 2.9 cm.
- Anything else is reported cell by cell.

## C1b. Identical Herwig 7 events
Herwig 7 multijet events made with the published settings of record 63137 (hadroniser fragment, tune CH3), or, if its MadGraph input cannot be run here, Herwig's own hard process with the same tune (said openly). Kept: events with a generator jet, pT above 100 GeV, |eta| < 1.3, that holds a K0 made between 2.9 and 15 cm with at least 5% of the jet pT. The filter uses generator information only and is the same for both arms.
Both arms: same release, same events, same random seeds, no pileup, standard simulation and reconstruction. Only the setting differs: off, on.
Per jet: x_out as in K1b; Delta = response(off) - response(on).
- Slope of Delta against x_out, all b and c jets of these events. **Causal** if it lies between 0.7 and 1.1 and at least 5 standard deviations from zero, and jets without a far K0 have mean Delta within 2 standard deviations of zero.
- With the setting on, the Herwig slope at 2.9 to 15 cm must fall to within 0.2 of the Pythia value of K1b (-0.07).
- **Not the cause** if the slope of Delta is below 0.2 with an error below 0.1.
Size: at least 200 affected jets, fixed before the results are read. Errors: bootstrap over events.

## What C1 cannot show
No pileup, one release family, one tune. The setting follows every status above 3, not only 11: C1a says whether other particles change too, by listing all differences between F0 and F1. It says nothing on how CMS uses these samples.

## Amendment 1 (2026-12-24 16:17, before any C1b detector simulation)
HT slice 1000 to 1500 GeV (record 63076) in place of 700 to 1000 (63137). The published generator fragments of the two differ only in the MadGraph input file (checked with diff). Reason: 1.76% of the public events of 63076 hold an affected b or c jet, against 1.09% in 63137, so fewer events must be made. Jets counted in the slope: b or c, generator pT 100 to 1000 GeV, |eta| < 1.3, as in K1b. Flavour: a b (else c) hadron within dR 0.4 of the generator jet, the same in both arms. Response: corrected particle-flow jet (charged-hadron subtraction, L1FastL2L3 from the same global tag) nearest within dR 0.2, divided by the generator jet pT. MiniAOD is not made, because its trigger step has no input here.

## Amendment 2 (2026-12-24 16:30, before any C1b detector simulation except one technical test event)
To save generator time, MadGraph events are kept for the shower only if they hold a final-state b or c quark. This loses affected jets from gluons that split in the shower. It uses generator input only and is the same for both arms, so it cannot create a difference between them. Three jobs of 3000 events without this filter are kept as a check and are added to the sample.
Also: each kept MadGraph event is showered up to three times with different Herwig seeds. The bootstrap then resamples MadGraph events, not showers, so copies of one hard process stay together.

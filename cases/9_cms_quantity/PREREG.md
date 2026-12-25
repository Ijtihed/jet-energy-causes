# R5. b jets in the quantity CMS uses, with and without the fault

Written 2026-12-24 (time: see commit), before any photon + jet or Z + jet response was read for this purpose.

**Why.** R4 compares b jets with light jets of the same events. CMS compares each flavour with the Z/photon + jet mixture at 200 GeV (arXiv:1607.03663, eqs. 25 to 27). The number in use for b jets, `FlavorPureBottom`, is -0.48% from 50 to 500 GeV. It comes from Pythia 6.4 against Herwig++ 2.3 and is the same in the 8 TeV and the 2026 tables (`agents_raw/B_physics.md`, sec. 3.3). It is very probably behind "JEC flavor bottom", 0.19 GeV, the largest item in the CMS top mass (arXiv:2302.01967, Fig. 7). The question for the group: if this number is renewed with Herwig 7 and Pythia 8, what comes in, and how much of it is the fault?

**Reference.** D_ref = Herwig 7 minus Pythia 8 mean response, in % of the mean response, of the jet that balances the photon: photon + jet NanoAOD records 36931 (Herwig 7 CH3) and 36933 (Pythia 8 CP5). Highest-pT generator jet that is at least 0.4 away from the hardest final photon, dphi(photon, jet) above 2.7, |eta| < 1.3, generated pT 150 to 300 GeV, cells 150-200 and 200-300 weighted equally. Matched within 0.2, response 0.3 to 2, as for all other samples. No flavour label is used, so no gluon label is needed.
Check: Z + jet records 35667 and 35671, jet that balances the Z (leptons removed the same way), 60 to 150 GeV against photon + jet in the same range. If they differ by more than 2 errors, half the difference is added to the error of D_ref.

**b jets.** D_b in multijet events: records 63116/63118 for 50 to 300 GeV and 63076/63078 for 300 to 1000 GeV. Total and fault part as in R4 (55 terms; slope difference times mean share of far kaons). Bins 50-100, 100-200, 200-300, 300-500, 500-1000. b jets in top pairs next to it for 50 to 300 GeV.
- With the fault: B = D_b - D_ref. Without: B0 = D_b - fault - D_ref. Errors from event blocks, added in squares with the error of D_ref.

**Rules.**
- WITH THE FAULT NOT COVERED if |B| exceeds 0.48 by more than 3 errors in at least one bin.
- WITHOUT IT COVERED if |B0| is below 0.48 plus 2 errors in every bin.
- Anything else is reported as it is. All bins are shown.

**Known before.** The size of the fault in multijet events and the rise of b jets with momentum (K1b), F's stitched table for b jets (Herwig over Pythia +2.35% at 300 to 400 GeV), and its Z + jet minus multijet value of +0.10 +- 0.10%. Not known: D_ref at 150 to 300 GeV and the values at 300 to 1000 GeV with 55 terms.
**Not claimed whatever comes out:** that the number in use is wrong, or that this is a new CMS uncertainty.

## R5b (written 2026-12-24 after R5 was seen, before more Z + jet events are read)
R5 showed that photon + jet and Z + jet differ by 2.7 errors from 60 to 150 GeV, and this dominates the errors. Likely reason, INFERENCE: photon + jet has more u quarks and fewer gluons than Z + jet. CMS uses the Z + jet mixture at 200 GeV. So the reference is now measured there directly: records 35667 (Herwig 7) and 35671 (Pythia 8), the jet that balances Z to ee or mumu, 150 to 300 GeV, cells 150-200 and 200-300 weighted equally, as many events as can be read in about 15 minutes (aim: 8 million per sample).
- This value replaces photon + jet in the main table, whatever it is, if its error is below 0.15. R5 stays in the record, and both tables are shown.
- Leptons: dressed generator leptons above 10 GeV (the smaller table `GenDressedLepton`) instead of all particles. Z to tautau events are left out this way. Check: 60 to 150 GeV must agree with the R5 value -0.50 +- 0.15 within 2 errors.
- Same two rules, same script otherwise.
- Prediction, INFERENCE from the flavour table of agent F and the CMS mixture (20% g, 60% ud, 10% s, 5% c, 5% b): D_ref about -0.5.

Amendment (2026-12-24, after the first 7.7 million events): D_ref = -0.491 +- 0.169, so the limit of 0.15 on the error is missed. Reading goes on to 16 million events per sample, or all there are, and the script is run once more. The decision to go on depends on the error, not on the value. The first value stays in the record.

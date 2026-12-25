# R9. Kaons and protons in gluon jets: which program agrees with the LEP measurement?

Written 2026-12-25 (time: see commit), before any three-jet selection is run. Known at this point: R6 (Herwig over Pythia in LHC gluon jets: kaons 1.41 to 1.44, protons 0.69), the published LEP numbers below, and that DELPHI wrote about Herwig 5.8 (1994) that it "underestimates both the kaon and the proton production in gluon jets". R8 is running, nothing from it was read.

**Measurement.** DELPHI, "Identified charged particles in quark and gluon jets", Eur. Phys. J. C17 (2000) 207, arXiv:hep-ex/0106063, Tables 3 to 5. Three-jet events at the Z (Durham, y_cut = 0.015), "Y events": both angles between the leading jet and the two others in 150 +- 15 degrees; only jets 2 and 3 are used. Mean numbers per gluon jet: all charged 8.573 +- 0.026 +- 0.086, K+- 0.841 +- 0.010 +- 0.015, p 0.485 +- 0.009 +- 0.008. Per quark jet (duscb): 7.077 +- 0.031 +- 0.071, 0.737 +- 0.012 +- 0.013, 0.332 +- 0.010 +- 0.004. Ratio of gluon to quark, divided by the same ratio for all charged particles: K 0.942 +- 0.019 +- 0.016, p 1.205 +- 0.041 +- 0.025. OPAL, as quoted in Table 5: K 0.948 +- 0.017 +- 0.028, p 1.100 +- 0.024 +- 0.027.

**Simulation.** e+e- to hadrons at 91.2 GeV: Herwig 7 with the CMS settings in the order of the top request (Td, coupling 0.118) and Pythia 8 CP5 (Pd). K0_S and Lambda decay, as in the measurement. Same jet algorithm, cut and angles, jets above 5 GeV with at least two particles, angles add up to more than 355 degrees.
- Gluon jet: in events with b or c hadrons, the one of jets 2 and 3 with the larger angle to the nearest heavy hadron (the "angle assignment" of the paper), if the other one or jet 1 contains the heavy hadrons.
- Quark jets: from all events, mean of jets 2 and 3 = half quark, half gluon, so quark = 2 x mean - gluon.

**Reported for both programs, over the measurement:** K+- per charged particle and p per charged particle in gluon jets and in quark jets; the two double ratios.
**Rule.** A program is CONTRADICTED IN GLUON JETS for a particle if its fraction per charged particle in gluon jets differs from DELPHI by more than 3 errors (all errors, plus 3% for the simplified selection) and by more than 10%. Otherwise COMPATIBLE.
**Check of the method:** all charged particles per gluon and quark jet within 10% of the measured numbers for both programs. If not, only the ratios are used and this is said.

**What follows.** If one program is contradicted for a particle, its share in gluon jets at the LHC can be set to the measured fraction (as S1 did with the Z rates), and the gluon part of the flavour difference is recomputed. This transfer from 24 GeV gluon jets to 100 GeV is an assumption and is labelled so.

## Amendment (2026-12-25, after the first reading with 50,000 events per program)
First reading: Herwig kaons in gluon jets 1.402 +- 0.055 of the measured fraction (CONTRADICTED), protons 0.844 +- 0.054 (2.9 errors, so COMPATIBLE by the rule); Pythia 0.989 +- 0.052 and 1.086 +- 0.062 (COMPATIBLE). The largest error for protons is the number of simulated events. So 200,000 more events per program are made (seeds 31 to 34), all are used, and the reading with 250,000 events is the final one, whatever it says. No further extension.

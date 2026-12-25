# H4. The swap test: is "neutral kaons in the place of pions" a real effect of the size in the table?

Written 2026-12-25 (time: see commit), before any event of this test was generated or simulated. Reason: a reader pointed out that the parts of the table (kaons -0.50, neutrons and hyperons +0.51 for gluon jets) come from a fit to how the response varies from jet to jet. A fit shows what goes together, not what causes what. My independent checks cover only the totals.

**Idea.** The same generated events go through the CMS detector simulation three times. The only change is the kind of particle that is handed to Geant4, at the line of `SimG4Core/Generators/src/Generator.cc` that creates it:
- **base:** nothing changed,
- **K:** every K0_L and K0_S that the generator left undecayed is handed over as a charged pion with the same momentum,
- **N:** every neutron, antineutron and hyperon (Lambda, Sigma+-, Xi, Omega) is handed over as a charged pion with the same momentum.
The charge of the pion is + or - by the number of the particle. Nothing else in the event changes: the momentum, the number of particles and the hardest particle stay.

**Events.** Pythia 8 CP5, gg to gg at 13 TeV, pTHat 80 to 300 GeV (as in the jets made from scratch, case 10), beam spot and conditions of 2016, CMSSW_10_6_30_patch1 for generation, CMSSW_10_6_49 for simulation and reconstruction, no pileup. Selection with generator information only: at least one jet (ak4, no neutrinos) of 100 to 200 GeV, |eta| < 1.3, in which neutral kaons, or neutrons and hyperons, carry at least 15% of the momentum. The first 480 such events.

**Jets.** All generator jets of 100 to 200 GeV, |eta| < 1.3 of these events, reconstructed jet (standard corrections) within 0.2 in every arm, response between 0.3 and 2 in every arm. x = share of the jet momentum per kind of particle within 0.4.

**Prediction of the table.** The slopes of the table of causes for gluon jets in top pairs (public Pythia sample, ten content terms, `causes.fit`, the row in the proposal): K0_L -0.337, K0_S -0.264, neutrons -0.377, hyperons -0.242 per unit of momentum share, in the place of charged pions. So for jet i the swap K should change the response by P_i = 0.337 x(K0_L) + 0.264 x(K0_S), the swap N by P_i = 0.377 x(n) + 0.242 x(hyperons).

**Measured number.** D_i = response with swap minus response of base. A = sum(P_i D_i) / sum(P_i^2). A = 1 if the table is right, 0 if the fitted slope has nothing to do with the particles. Error: 1000 random draws of events with replacement.

**Rule, for K and N separately.**
- CONFIRMED: |A - 1| below 2 errors, and the error below 0.25, and A more than 4 errors from 0.
- WRONG SIZE: |A - 1| of 3 errors or more.
- UNCLEAR: everything else.
**Checks.** (a) In the output of the simulation no K0_L or K0_S (K), or neutron and hyperon (N), among the particles handed over; in base as many as in the generator. (b) With the changed program and no swap asked for, the first block gives the same simulated energy as the unchanged CMSSW with the same random numbers. (c) Mean D of jets in which the swapped kind carries less than 1%: zero within 3 errors.
**Also reported, no rule:** A for jets with a share below and above 15%; A with the slopes of gluon jets in multijet events; K0_L and K0_S one by one.

**What it does not test.** Pileup. Other content (+0.41), which has no partner that can be swapped so easily. Whether Geant4 treats kaons and neutrons as nature does. Whether the shares in the programs are right.

**My predictions.** K: CONFIRMED 70%, A = 0.95. N: CONFIRMED 65%, A = 0.95. Most likely trouble: the fitted slopes hold something of other properties of jets with many kaons.

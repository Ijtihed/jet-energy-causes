# S1. How much of the light-jet response difference comes from kaons that the Z data rule out?

Written 2026-12-24 (commit 65165de at 18:34). Seen before: the total difference in multijet light jets (-0.50 +- 0.05%, K4), the true shares by species in K4, and in top-pair light jets the parts of the linear split (K0_L -0.38, K0_S -0.31%). So the direction is foreseen. Not seen: the calculation below.

- Jets: multijet, no b or c hadron, generated pT 70 to 300, |eta| < 1.3; Herwig 63116, Pythia 63118. Bins 70, 100, 150, 300, equal weights. 40 blocks.
- Slopes of the response on shares: K0_L, K0_S, n, p, hyperons, K+-, photon, e+mu, with momentum cells as constants, learned in Pythia, repeated with slopes from Herwig.
- Scale factors at the Z (B2 test 3, measured / simulated): Herwig K+- 1/1.28, K0 1/1.35; Pythia K+- 1/0.96, K0 1/1.02. Applied to the kaon shares in jets. All other species are scaled together so that the shares keep their sum.
- Response change of each program = sum of slope times change of share. D0 = plain difference, D1 = with both changes.
- EXPLAINS MOST if D1 - D0 is at least 4 errors from zero and |D1| < |D0| / 2. EXPLAINS PART if only the first holds. NO otherwise.
- Second line, descriptive: baryons scaled as well (n and p with the measured proton rate, hyperons with Lambda).

What it assumes: the excess at the Z carries over to jets in proton collisions as a common factor. Check on that: the ratio Herwig / Pythia of the kaon shares in jets should be near 1.28/0.96 = 1.33 (K+-) and 1.35/1.02 = 1.32 (K0). If it is off by more than 0.10, the transfer is questionable and said so.
It is a statement about simulation settings against e+e- data. It does not show that the reweighted jets describe LHC jets.

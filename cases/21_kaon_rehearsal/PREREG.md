# H2. Can the kaon measurement of weeks 8 to 12 work? A rehearsal in simulation

Written 2026-12-25 (time: see commit), before any efficiency for gluon and quark jets apart, or any visible ratio, was looked at. Known: true ratios (Pythia 0.92, Herwig 1.00 for mixed jets; 0.85 and 1.04 for pure ones in top pairs), visible K0_S per multijet jet (G1).

**Question.** Kaon momentum share in gluon-rich jets over the share in quark-rich jets. How well can collision data measure it, and how much would that shrink the kaon part of the gluon row?

**Samples.** The stored MiniAOD tables with candidates and true K0_S: multijet 63116 (Herwig) and 63118 (Pythia); top pairs 68046 and 67992.
**Jets.** |eta| < 1.3, 100 to 200 GeV generated momentum, no b hadron (stands for a b veto; Herwig b jets hold copied kaons).
- G, gluon-rich: all such jets of multijet events.
- Q, quark-rich: stands for the jet opposite a Z boson. Gluon, u/d/s and c jets of top pairs with true labels, weighted with the flavours opposite a Z (tables/mixture.json, 100 to 200 GeV, b left out).
**Visible.** Candidates of the stored K0_S list within 0.4 of the jet, 0.5 to 20 cm from the beam, 1 to 20 GeV, mass within 15 MeV, sidebands subtracted. Observable S = summed candidate momentum over jet momentum, per jet. R = S(G) / S(Q).

**1. Does the efficiency cancel?** Found fraction = visible over true K0_S momentum. E = found fraction in G over found fraction in Q, for each program.
**2. Rehearsal.** Herwig is pretend data. R(visible, Herwig) times the correction R(true, Pythia) / R(visible, Pythia) against R(true, Herwig). And the other way round.
**3. Stress.** The candidates of the pretend data are given a wrong efficiency that the correction does not know: (a) 20% lower everywhere; (b) falling with the flight distance, 30% lower at 20 cm; (c) a tilt with the kaon momentum, (pT / 4 GeV) to the power of +0.1 and -0.1; (d) lower in full jets: 1% lower for every charged particle above 25 (at least half stays). The shift of R is the tracking error of that kind. Tracking error of the plan = (b), (c), (d) added in quadrature. INFERENCE: these sizes are larger than what CMS reports for its 2016 tracker (data against simulation for K0_S mostly within 10%, arXiv:2201.05578).
**4. Events.** Statistical error of R for the jets that exist: Q 68,900 jets of 100 to 200 GeV (count in case 5, both muon records), G without limit.
**5. Flavour mixture.** Gluon fraction of G and of Q wrong by 0.05 each: shift of the pure ratio.
**6. Worth.** Error of the pure ratio, carried through the slopes, as an error of the kaon part of the gluon row (0.50% apart now).

**Rule.**
- DECIDES between the programs if the total error of R (3 and 4 in quadrature) is below a third of the distance between the programs in R, and the rehearsal closes in both directions within 2 errors.
- SHRINKS the uncertainty if the error of 6 (statistics, tracking, mixture) is below 0.25%, half of what the programs are apart.
- If one fails, the plan says so and names what would be needed.
**Prediction.** E within 5% of 1; DECIDES 60%, SHRINKS 50%.

## Second design (written after the first result, before the second was run)

**What the first run showed.** The efficiency does not cancel: found fraction in G over found fraction in Q = 1.22 +- 0.04 (Herwig) and 1.31 +- 0.07 (Pythia). My prediction (within 5% of 1) was wrong. The rehearsal "closed" within 2 errors, but its error (0.055) is larger than a third of the distance between the programs (0.032), so that test was too blunt to say much. One mistake in the program: the gluon fraction of the Herwig multijet jets counted events without a label (-1) as "not a gluon" (0.19); it has to be taken among labelled jets.

**Change.** Every candidate is weighted with 1 / efficiency at its own momentum, efficiency taken from the other program: found K0_S over true K0_S within 0.4 of the jet, in steps of kaon momentum (1, 1.5, 2, 3, 4, 6, 9, 13, 20 GeV), all jets together. The observable counts only kaons of 1 to 20 GeV, in truth and in data. A second rehearsal takes the quark-rich jets from multijet events by their labels (many more jets).
**Looked at:** (a) efficiency of G jets over u/d/s jets at the same kaon momentum; (b) the true ratio for 1 to 20 GeV in both programs; (c) both rehearsals in both directions; (d) the same wrong efficiencies and the same number of events as before; (e) share of the kaon momentum outside 1 to 20 GeV.
**Rule, stricter.** DECIDES if tracking error, events and the error of the better rehearsal, in quadrature, are below a third of the distance between the programs for this observable, and the rehearsal closes in both directions within 2 errors. SHRINKS as before (below 0.25%), now with the error of the rehearsal added.
**Prediction.** Closes 75%, DECIDES 50%, SHRINKS 40%.

## Third design (written after the second result; the true shares are known, no found share has been compared with a truth yet)

**What the second run showed.** Between 1 and 20 GeV, where a tracker finds K0_S, both programs give the same ratio G over Q: 1.23 and 1.23. The whole distance (1.00 against 0.91 for all K0_S) sits in kaons above 20 GeV. DOES NOT DECIDE, DOES NOT SHRINK. A look at the true shares (h2_explore.py, exploration) shows why: in this range Herwig makes about 45% more kaons in gluon jets and in quark jets alike, so a ratio throws away what is different. A second fault: a third of my u/d/s jets from W bosons start from a strange quark (W to c s); opposite a Z boson there are far fewer.

**Change.** No ratio. The observable is the amount itself: momentum share of K0_S of 1 to 20 GeV per jet, 100 to 200 GeV,
- K(G) in gluon-rich multijet jets,
- K(Q) in quark-rich jets, now with the share of strange quarks opposite a Z boson counted in the public Z sample (record 35671),
- K(G) - K(Q), which is what the gluon row of the table needs (it is relative to a Z boson).
Efficiency from the other program, in steps of kaon momentum and in three steps of the number of charged particles in the jet (below 15, 15 to 24, 25 and more).
**Errors.** Rehearsal: the larger deviation of the two directions. Tracking: 10% for all together (data against simulation, arXiv:2201.05578 as above) and (b), (c), (d). Events: 68,900 jets in Q; for G those of the simulation.
**Rule.** K(G) DECIDES if all errors in quadrature are below a third of the distance between the programs. The same for K(Q).
**No rule, a calculation** (true shares are known): which part of the 0.4 to 0.5% on the gluon row comes from kaons of 1 to 20 GeV, which part from harder ones, and with what error the first part would be measured.
**Prediction.** K(G) DECIDES 75%, K(Q) DECIDES 65%.

## Fourth design, the last one whatever comes out (written after the third result)

**What the third run showed.** The amount itself: programs 47% apart in G and in Q; the rehearsal comes back to the truth within 2.1% (G) and 5.7% (Q); with the tracking errors fixed above the total is 16.7% and 18.2%, a third of the distance is 15.7%. DOES NOT DECIDE, by a small margin (2.8 errors instead of 3). Correction to what I wrote before: strange quarks are 21% of the light-quark jets opposite a Z boson and 28% in my W sample, not "far fewer".
**And a second look** (h2_settings.py, truth only, jets made from scratch): the 47% belong to the Herwig settings of 2016, which LEP already excludes. With one line corrected (S) or the settings of 2024 (N) gluon jets differ from Pythia by 15 to 18% between 1 and 20 GeV, quark jets by 5 to 12%. The difference that stays is above 20 GeV: gluon over quark jets 0.44 in Pythia, 0.72 (S), 0.68 (N), 0.64 (T). That difference is what the gluon row depends on.

**Design.** Kaons of 20 to 60 GeV, decays 0.5 to 40 cm from the beam, jets of 100 to 200 GeV, efficiency from the other program in two steps of kaon momentum (20 to 28, 28 to 60) and three of charged particles. Observable: K(G) / K(Q); the efficiency at the same kaon momentum cancels.
**Expected values.** For the mixtures G and Q: from the pure values of T, S, N, P above 20 GeV with the gluon fractions 0.67 and 0.22.
**Errors.** As before: rehearsal (larger deviation or its error, whichever is larger), tracking (b: 30% lower at 40 cm; c; d) on the ratio, events with 68,900 jets.
**Rule.** DECIDES if the total error is below a third of the distance between Pythia and the nearer one of S and N. If not: how many jets in Q would be needed.
**Prediction.** DECIDES 15%. I expect it to need several times more quark-rich jets.

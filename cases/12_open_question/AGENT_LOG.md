# R3 hunt. Log (predictions are written before each test is run)

Start 2026-12-24 22:52 local (PC clock; VM clock is the same). Numbers in % of the mean response, Herwig minus Pythia (H - P), unless said otherwise.
"Rest" = what the 55-term linear split leaves, mean of both slope sets, second kaon removed. tt = 68046 (H), 67992 (P); mj = 63116 (H), 63118 (P).

## 0. Facts from the public records (read first, no prediction)
- 68046 is TT **inclusive** (all decay channels). 67992 is TTTo**SemiLeptonic**. So the two top samples are not the same process: H has all-hadronic (about 46%) and two-lepton (about 10%) events, P has none. Event surroundings (number of jets, tracks at the main vertex, leptons, taus) differ whatever the generator does.
- Same release for SIM, DIGI, RECO (10_6_17_patch1), same MiniAOD release (10_6_25), same global tags (v13, v17), same premixed pileup library title. HLT release differs in 63116 (8_0_36_UL_patch1 against 8_0_33_UL), which does not enter offline jets.
- The mean-of-slopes argument in R2 ("exact if the dependence is quadratic") holds only if both samples also have the same spread (covariance) of the features. A change of spread is not covered. So "bending excluded" is not complete.

## 1. Causes and what each predicts
| # | Cause | tt b, tt light, tt c, mj b, mj light, mj c | charged / neutral / photon | other observable | cheapest test that kills it |
|---|---|---|---|---|---|
| C1 | Method: 55 linear terms do not describe the response well enough, leaves a rest between ANY two samples with different content | any size, varies with the term list | any | Pythia against Pythia (mj against tt, gluon against quark) leaves a rest of 0.1 or more | T1, T2 |
| C2 | Method: change of spread (quadratic terms, products) | all | all | rest moves when squares and products are added | T3 |
| C3 | Method: pT and eta inside the cells (cells are wide, eta not in the fit) | all, more where spectra differ (tt) | all alike | rest moves with fine pT, eta terms | T4 |
| C4 | tt only: different process (inclusive against semileptonic): number of jets, vertex quality, taus | tt b, tt light, tt c alike, mj zero | charged first | rest changes with jets per event; H inclusive split by number of jets differs | T5 |
| C5 | Vertex choice: wrong main vertex removes all charged energy of the jet | all jets of one event alike | charged only, only in a tail of jets with nearly no charged energy | rate of jets with charged energy below 20% of expected | T6 |
| C6 | Tail against core: rare losses (dead cells, bad jets, response cut, matching) | any | any | rest vanishes for a truncated mean | T6 |
| C7 | Energy from outside the jet (underlying event, out-of-cone), constant in GeV | all alike in GeV, so falls as 1/pT | charged + photon + neutral in event mixture | rest times pT constant | T7 |
| C8 | Generator hand-over: other particles with status 11 or other stable lists (hyperons, K0S, tau, B, D decays, muons) | b more than light | charged or neutral | particles final in one, decayed in the other; slope differences | T8 |
| C9 | Charge or antiparticle content: p against pbar, K+ against K- (table uses absolute id) | light, gluon different | neutral / charged | needs a new reading | T9 |
| C10 | Vertex position (beam spot) or pileup profile not the same | all four alike | charged | z of the vertex, number of vertices | T10 (network) |
| C11 | Flavour label: "light" = no b or c hadron; H and P make different g to bb/cc and different quark/gluon mix | light (mj) | all | rest for quark and gluon labelled jets apart | T2, T11 |
| C12 | Rounding of stored numbers (half precision pt of particles) | none or equal | | sum of shares H against P | T8 |
| C13 | Gen jet made from other particles than those in the table (leptons, status selection) | tt b (leptons) | muon, electron | sum of shares against 1; rest without lepton jets | T8 |
| C14 | Statistics or common shift: errors underestimated (block errors) | random | random | halves of the files | T12 |

Production commands read from the records (22:53): beam spot (Realistic25ns13TeV2016Collision), geometry (DB:Extended), era, pileup input (same PREMIX dataset), procModifiers and conditions are word for word the same for all four samples in SIM, DIGI, RECO, MiniAOD. So C10 has no support in the configuration. (My first feature job died: the column is called gen_isolation, not isolation.)

## 2. Predictions, written 22:54 before any number below was computed
"55" = ten + fine + five terms, 8 pT cells, second kaon removed, as in R2. Errors from 40 blocks.

**T0 reproduction.** My own code must give the six known values (tt b +0.28, tt light +0.23, tt c +0.02, mj b +0.06, mj light +0.17, mj c +0.12) within 0.02. If not, stop and repair.

**T1 (C1) same generator, other process.** Rest with 55 terms for mj minus tt: Pythia - Pythia and Herwig - Herwig, light, b, c. If the method is sound: |rest| below 0.10 or within 2 errors for all. If the method is at fault: some rest of 0.10 or more above 3 errors. Then a rest of 0.18 says nothing about the generators by itself. Expectation: light fails.

**T2 (C1, C11) gluon against quark** (label parton_flavour 21 against 1 to 3) within Pythia mj, Pythia tt, and the same in Herwig. Leak = rest / content part. H - P has rest/content of about -0.17/0.75 = -0.23. Method at fault if the leak is -0.15 or more negative (same sign as H - P) above 3 errors. Method sound for this direction if |leak| < 0.05.

**T3 (C2) squares and products.** Add squares of the ten + shape terms and products of the main ones. Predict if C2: mj light falls from 0.17 to below 0.08, tt light and tt b fall by more than 0.08. Excluded if all three move by less than 0.04.

**T4 (C3) pT and eta inside the cells.** Add per cell a pT slope, and |eta| in 13 bins. C3 predicts a move of more than 0.05. Excluded if all six move by less than 0.03.

**T2b (C1, C2) "Pythia dressed as Herwig".** Weight Pythia jets with a classifier of the 55 terms + squares + products so that they look like Herwig jets. (i) linear rest of dressed Pythia against Pythia = fault of the linear method for exactly this change of content; (ii) direct difference H minus dressed Pythia = rest without any linear assumption. C1/C2 is the cause if (i) is above +0.10 and (ii) below 0.07 for mj light. Excluded as the main cause if (i) is below 0.05 and (ii) stays above 0.12.

**T5 (C4) process in the top samples.** Rest of tt with jets of H split by number of central jets above 50 GeV in the event, and with this number + tau share added as terms. C4 predicts a move of tt light and tt b of more than 0.08 while mj does not move. Excluded if below 0.03.

**T6 (C5, C6) tails.** Rest of the indicators "response < 0.6", "response > 1.4", "reco charged below 20% of generated charged share", and rest of the response clipped to 0.7 to 1.3. C5 predicts: the rest is gone (below 0.05) after clipping, and the rate of jets without charged energy differs by about 0.3 points. Excluded if clipping leaves more than 70% of the rest.

**T7 (C7) constant energy.** Rest in cells of pT for mj light and tt. C7 predicts rest x pT constant (four times larger at 60 than at 240 GeV). Multiplicative causes predict a flat rest.

**T8 (C8, C12, C13) hand-over and bookkeeping.** Mean of the sum of all shares, lepton share, share per hyperon type final in each program; rest without jets with a lepton or tau above 5%. C13 predicts |sum H - sum P| of about 0.1 to 0.2 points at equal content, and rest falls without lepton jets. C12 predicts nothing visible.

**T11 (C11).** Rest H - P for mj light, gluon-labelled and quark-labelled jets apart. If C11: both below 0.08, and the rest comes from the mixture. Excluded if both stay above 0.12.

**T12 (C14).** Rest from odd and even file pieces apart. Agreement within 2.5 errors expected.

(22:57: second crash of the feature job, a name clash of the numpy save call with a column called file. Repaired. No numbers seen yet.)

## 3. Results, first round (22:58)
- **T0 passed.** New code: tt b +0.279, tt light +0.234, tt c +0.018, mj b +0.060, mj light +0.170, mj c +0.116. All within 0.01 of the known values.
- **T1 method check FAILED for the method, as expected for light.** Rest where NO generator difference exists, mj minus tt, 55 terms: Pythia light **+0.460 +- 0.046**, Herwig light **+0.403 +- 0.037**, Pythia b +0.159 +- 0.088, Herwig b -0.072 +- 0.098, Pythia c **+0.549 +- 0.117**, Herwig c **+0.547 +- 0.113**. The charged part carries most of it for light (+0.42, +0.27), like the H - P rest in tt. So a rest of 0.2 can appear without any generator difference. But mj and tt also differ in pT and eta spectrum and in event surroundings, so this is not yet proof that content is badly described.
- **T2 gluon minus quark, 55 terms:** Pythia mj +0.035 +- 0.055 (content -2.87, leak -0.01: sound), Pythia tt -0.225 +- 0.098 (content -2.26, leak +0.10; opposite sign; charged alone -0.63 +- 0.11). With ten terms the leak is much larger (-0.29, -0.56). Rule: method not at fault in this direction for mj. In tt the sign is opposite to the H - P rest.
- **T11 not possible that way:** parton_flavour is 0 for every Herwig jet (the CMS parton label does not work with Herwig status codes). A side fact, no effect on the response.

Predictions for the second round, written 22:59, on top of T3 to T8 and T12 above:
- T4x: T1 pairs with pT and eta terms. If pT/eta inside cells make the T1 rest, light falls from 0.46 to below 0.2.
- T3b: 21 ring terms (share of charged, neutral, photon in five rings, sum of squares, number). Same rule as T3.
- T5x: T1 pairs with number of central jets and tau share. If surroundings make it, light falls by more than 0.1.

## 4. Results, second round (22:59 to 23:00)
Rest H - P, 55 terms, then with additions:

| | 55 | +pT, eta | +jets per event, tau | +rings | +squares, products | +everything |
|---|---|---|---|---|---|---|
| tt b | +0.279 | +0.280 | +0.265 | +0.268 | +0.234 | **+0.231 +- 0.048** |
| tt light | +0.234 | +0.235 | +0.221 | +0.232 | +0.232 | **+0.182 +- 0.054** |
| tt c | +0.018 | +0.015 | +0.023 | +0.048 | +0.100 | +0.111 +- 0.109 |
| mj b | +0.060 | +0.056 | +0.068 | +0.055 | +0.030 | +0.036 +- 0.132 |
| mj light | +0.170 | +0.168 | +0.164 | +0.176 | +0.119 | **+0.088 +- 0.025** |
| mj c | +0.116 | +0.119 | +0.109 | +0.158 | +0.198 | +0.184 +- 0.105 |

- **T4 (C3): excluded.** pT and eta inside cells move nothing (below 0.004).
- **T3 (C2): between the two thresholds.** mj light 0.170 to 0.119, with everything 0.088: half of the light multijet rest was bad description. tt b 0.28 to 0.23. Not enough for the rule "supported", not "excluded". The rest still falls when the description gets better, so it has not converged.
- **T5 (C4): excluded by the rule** as far as jets per event and tau share go (moves 0.014, 0.013).
- **T6 (C5, C6): excluded.** Clipping the response to 0.7 to 1.3 keeps 90 to 103% of the rest; jets with no charged energy: +0.03 +- 0.04, +0.03 +- 0.05, mj light +0.013 +- 0.012 points. It is a shift of the core.
- **T7 (C7): excluded for mj light.** Rest in % is flat: 0.19, 0.18, 0.17, 0.16 (50-70, 70-100, 100-150, 150-300 GeV), errors 0.04 to 0.07; in GeV it grows from 0.11 to 0.28. A constant energy would fall by a factor of about 3.5.
- **T8 (C8, C13): no lepton and no tau jets: rest stays** (tt b +0.255, tt light +0.249, mj light +0.171). Every hyperon is final in both programs, K0S and Lambda too. Sum of shares H - P: tt b +0.08, tt light +0.12, mj light +0.02 points. (C12) nothing seen.
- **T12: halves agree** (tt b 0.36, 0.20; tt light 0.18, 0.29; mj light 0.17, 0.17).
- **T1 pairs stay:** Pythia light mj - tt +0.45 to +0.49 with every addition, Herwig light +0.38 to +0.43 (using slopes of tt where the mean is unstable). Not content, not pT, not eta, not tau.

## 5. Third round, predictions written 23:05
- **T13 (where does the mj - tt rest come from).** Hypothesis: energy subtraction: tt events have more activity, so rho is higher and more is subtracted. Predict: rest of the raw response (before corrections) for P-P light and c falls from about +0.5 to below +0.15, and the rest of the correction factor carries it. If the raw rest stays above 0.3 the hypothesis is dead.
- **T14 (C1, C2) flexible description.** 600 random bent functions (ramps of random mixtures of 4 features) on top of "everything". If the method is the cause: mj light below 0.06 and tt light, tt b below 0.12. If it stays above 0.08 (mj light) and 0.17 (tt b): the rest is not a matter of curvature in these features.
- **T15 (C1) finer species.** Momentum steps for each species apart (K+-, p, K0L, K0S, n, Lambda, Sigma+, Sigma-, Xi/Omega), numbers of particles per momentum step, rings per species, B and D hadron share and decay radius. If a missing species-momentum mixture is the cause: move of more than 0.05 for mj light and 0.08 for tt b.
- **T2b** as written in section 2, with the same flexible functions in the classifier.

- **T13 result (23:01):** P-P light mj - tt: corrected +0.460, raw +0.318 +- 0.047, correction factor +0.146 +- 0.012. P-P c: +0.55, raw +0.41, factor +0.14. H-H light: +0.40, raw +0.24, factor +0.17. So the energy subtraction (tt events are more active) makes about 0.15 of it in both programs, for b, c and light alike (0.10 to 0.17). The rule for "it is only the subtraction" fails (raw above 0.3): 0.25 to 0.4 more, in the charged energy, is left and is the same in both programs. Partly explained, cause of the remainder unknown.
- Added to round 3 (23:04): T16, distance to the next jet (6 bins) as a term in the mj - tt pairs and in H - P. If neighbours make the raw rest, P-P light raw falls below 0.15.
- **T16 result (23:02):** distance to the next jet does not make the mj - tt rest, it even grows (P-P light raw 0.32 to 0.50, H-H 0.24 to 0.37). H - P tt light 0.234 to 0.220. Excluded.
- **T15 result (23:02):** species with their own momentum steps: mj light **0.170 to 0.122** (with B, D 0.117; with squares and products too **0.076 +- 0.025**, raw response 0.052 +- 0.025). tt light 0.234 to 0.184 (0.168 +- 0.054 with all). tt b does not move: 0.279 to 0.293 (0.270 +- 0.049 with all). By the rule (move above 0.05 for mj light: 0.048 to 0.094) the light multijet rest is at least half an effect of the description. For tt b: excluded (move below 0.03 in every version).
- Still open: T14 and T2b. Memory: the first version would need more than 4 GB for mj light, so I rewrote it to work in pieces before running (23:05).

## 6. Results of T14 and T2b (23:05 to 23:07)
| | linear 55 | T14 flexible, 848 terms | T2b (i) dressed P - P, linear 55 | T2b (ii) H - dressed P (55 terms / flexible) |
|---|---|---|---|---|
| mj light | +0.170 | **+0.071 +- 0.026** (raw +0.048 +- 0.025) | **+0.084 +- 0.029** | +0.084 +- 0.028 (raw +0.055 +- 0.029) |
| tt light | +0.234 | +0.162 +- 0.055 | +0.064 +- 0.065 | +0.161 +- 0.066 / +0.175 +- 0.062 |
| tt b | +0.279 | +0.252 +- 0.049 | +0.039 +- 0.059 | +0.205 +- 0.061 / +0.241 +- 0.058 |

- Pythia jets weighted so that they carry Herwig's particle content, compared with plain Pythia: the 55-term method "finds" +0.084 +- 0.029 for mj light although no generator difference exists. By the rules: C1/C2 for mj light is not "the whole cause" ((ii) is 0.084, between 0.07 and 0.12) but makes about half. Two different methods (flexible fit, weighting) agree on what is left: +0.07 to +0.08 +- 0.03 (2.7 to 3 errors).
- For tt b the method is not the cause: (i) +0.04 +- 0.06, and +0.20 to +0.25 +- 0.06 stays with every method.
- T1 again: without generator difference mj - tt rests of 0.3 to 0.5 exist in both programs. So the tt comparison must be cleaned of the process difference (inclusive against semileptonic) before anything is said about the generators.

## 7. Fourth round, predictions written 23:09
- **T19 (C4, the direct test).** Read a Pythia all-hadronic top sample (same tune, same release) and compare it with the Pythia semileptonic one. No generator difference at all. If the process makes the tt rest, hadronic minus semileptonic must be about +0.45 (b) and +0.3 (light), because about 55 to 60% of the H jets come from all-hadronic events. Excluded as the main cause if |rest| is below 0.12 for b. Then build an inclusive Pythia sample and repeat H - P with it.
- **T17 (C10).** Transverse position of short-lived resonances (rho, omega, K*) = position of the collision. H and P must have the same mean and spread within 10 micrometres. If not, the beam spot differs.
- **T18 (C1).** P-P and H-H mj - tt rest inside pT ranges (slopes free per range). If slopes that depend on pT make the rest of 0.46, it falls below 0.2 in the ranges.
- **T14 for tt c, mj b, mj c.** No rule, only to complete the table of six with the flexible description.

## 8. Results 23:10
- **T17: excluded (C10).** Collision point: 16% point of the transverse distance 1917.1 (P mj), 1917.0 (H mj), 1920.4 (P tt), 1918.7 (H tt) micrometres. Beam spot the same within 2 micrometres.
- **T18: P-P mj - tt rest stays inside every pT range** (+0.61, +0.62, +0.39, +0.41 at 50-70, 70-100, 100-150, 150-300; H-H +0.53, +0.55, +0.47, +0.31). Not slopes that depend on pT.
- **T14, other three:** tt c +0.095 +- 0.107, mj b +0.124 +- 0.143, mj c +0.224 +- 0.110. All six values positive; flexible description.
- **T20, prediction written 23:12.** Tau leptons decaying to hadrons are counted as light jets in tt (7 to 10% of their momentum) and are not in mj. If they make the P-P light rest (0.46), it falls below 0.2 when jets with tau or lepton are left out. Also H - P tt light with the flexible description without them.
- **T20 result (23:11): excluded.** Without tau and lepton jets the P-P light rest is +0.41 to +0.44, H - P tt light +0.18 to +0.25. (4.6% of the light jets in P tt are taus, 2.7% in H tt.)
- The network reading of 67840 (Pythia all-hadronic top, 200,000 events, about 1.2 GB) runs, 2 processes, about 18 minutes.

**T21, prediction written 23:14. Where is the rest?** Fit the flexible description on Pythia only, take response minus fit for every jet, compare H and P in 4 to 6 bins of 18 variables (pt, eta, phi, distance to next jet, jets per event, lepton share, tau, K0S, K0L, Lambda, K+-, photon share, number of charged, hardest, width, B share, D share, largest decay radius of a D, number of D). Jets with a second kaon removed. If the cause is tied to one kind of jet or place: one variable has chi2 probability below 1e-4 (54 comparisons, so 0.005 false ones expected). If all are flat: a global shift, which speaks for an event-wide or sample-wide cause.
- **T21 result (23:13): the tt rest is flat.** tt b: overall +0.23, no variable of 19 has p below 0.016 (photon share 0.017, D radius 0.05). tt light: +0.18, 17 variables, lowest p 0.049. mj light: +0.06, 16 variables, lowest p 0.0013 (distance to next jet: +0.32 +- 0.09 below 0.6, about 0 to 0.1 elsewhere). 52 comparisons: about 0.07 expected at p = 0.0013. By the rule: no special kind of jet; in tt it is a shift of all jets alike, b and light. So the cause in tt should be **event-wide or sample-wide**, not in the jet.

**New cause C15, thought of at 23:15 after T13, T1 and T21 (so it is guided by data already seen, and must be tested with new quantities).** Charged energy is removed when a track is assigned to another vertex. Tracks from b hadron decays can form or feed a second vertex close to the main one, which then also takes tracks from other jets of the same event. This would act on all jets in events with b hadrons. It would explain the pattern of T1: mj - tt rest large for light (+0.32, +0.24 raw) and c (+0.41, +0.39 raw) where only the tt event has b hadrons, near zero for b jets (+0.06, -0.16 raw) where both events have them. H - P in tt would come from a different rate of such vertices (b hadron decays differ).
- **T22:** P-P mj - tt for quark-labelled and gluon-labelled jets apart (no tau). An event-wide cause predicts both between +0.2 and +0.6. A quark/gluon cause predicts that at least one is below 0.1.
- **T23:** within mj, light jets in events with a b jet minus light jets in events without. C15 predicts -0.2 to -0.5 (raw and charged). Excluded if above -0.10 with an error of about 0.1, or if the sum of H and P is compatible with zero within 1.5 errors.
- **T24 (network, direct):** charged energy near jets that was assigned to another vertex within 2 mm of the main one, H against P in tt, mj against tt in P.

## 9. Results 23:15
- **T22:** P-P mj - tt, quark jets +0.23 +- 0.08 (55 terms +0.28 +- 0.07), gluon jets +0.42 +- 0.08. Both between 0.2 and 0.6: as an event-wide cause predicts.
- **T23: prediction of C15 confirmed with new numbers.** Same program, same process (multijet), light jets in events that also contain a b jet, minus light jets in events without one, same content:
  Pythia raw **-0.29 +- 0.10**, charged **-0.43 +- 0.09** (-0.46 with species steps); Herwig raw **-0.29 +- 0.14**, charged **-0.30 +- 0.11**. Together charged -0.38 +- 0.07.
  Control with a c jet instead of a b jet: Pythia charged +0.04 +- 0.06, Herwig -0.01 +- 0.08. Nothing.
  So events with b hadrons lose about 0.4% of charged energy in their OTHER jets. This is real in both programs and has nothing to do with a generator difference. What is still open: the mechanism, and whether it makes H - P in tt.
- T21 for P-P: the rest is not flat in distance to next jet (largest when a jet is within 0.6: +1.05) and in width (+0.18 to +1.16).

**T24, prediction written 23:20.** Mechanism: tracks that were used in the fit of another vertex are removed from the jet (charged hadron subtraction, in MiniAOD: pvRefKey not 0 and assignment quality 6 or 7). Quantity: removed charged pT within 0.4 of the jet with |dz to the main vertex| below 2 mm, divided by the generated jet pT, compared at equal content.
 - P mj light, with b jet minus without: **+0.3 to +0.45** (in %). If below +0.10: this mechanism is wrong.
 - P light, mj minus tt: **-0.2 to -0.4**.
 - H - P: tt b **-0.12 to -0.30**, tt light **-0.10 to -0.25**, mj light within +-0.05. If tt b is between -0.05 and +0.05, this does not make the H - P rest.
 Reading: vertices and charged candidates of the same events as in the tables, about 40,000 events per sample, 1.5 GB in all. The reading of 67840 is paused for this (never more than two network processes).

(23:19: the charged candidate reading is 16 kB per event, twice my estimate, and slow because another session reads at the same time: about 100 s per two pieces of 4000 events. Planned 40 pieces = 2.6 GB. I will judge T24 with what is there at about 23:40; pieces are read in turn for the four samples, so no choice is involved. 67840 stopped after 17 pieces, about 66,000 events; T19 is run on these. Threshold for T19 unchanged; its error for b will be about 0.08.)

## 10. T19 result (23:21, 19 pieces, about 76,000 all-hadronic Pythia events; another session was filling scope/67840 with the same sample at the same time, my feature job used that folder)
| Pythia all-hadronic minus Pythia semileptonic (no generator difference) | 55 terms | with species, rings, pT, eta | raw | charged |
|---|---|---|---|---|
| b | +0.086 +- 0.070 | +0.099 +- 0.070 | +0.134 +- 0.065 | +0.140 +- 0.056 |
| light | +0.135 +- 0.063 | +0.100 +- 0.073 | +0.199 +- 0.064 | **+0.296 +- 0.057** |
| c | -0.086 +- 0.123 | -0.088 +- 0.122 | -0.062 +- 0.119 | +0.066 +- 0.133 |

H (inclusive) minus P all-hadronic: b +0.206 +- 0.071, light +0.123 +- 0.061 (species: +0.072 +- 0.061), c +0.122 +- 0.107.
- Rule for b: 0.086 is below 0.12, so the process is **excluded as the main cause** for b; it can give 0.04 to 0.05 of the 0.28.
- For light jets it is **a part**: about 0.6 x 0.135 = 0.08 of 0.23, and the charged part differs by 5 errors between two Pythia top samples. Again an event-wide effect on charged energy without a generator difference.

**T26, prediction written 23:24.** If displaced b decays make the loss: in tt events the charged response of LIGHT jets depends on how far along the beam the b hadrons of the same event decay. Variable: largest |L sinh(eta)| over the b jets of the event, L from the radius of the first charm hadron, corrected for the beam spot. C15 predicts charged response of light jets lower by 0.2 or more for distances above 2 mm than below 0.5 mm, in H and in P. Weakened if the difference (H and P averaged) is between -0.1 and +0.1.
- **T26 result (23:26):** charged response of light jets in tt, b decays far along the beam minus near: Pythia -0.13 +- 0.14, Herwig -0.26 +- 0.13, average **-0.20 +- 0.09** (2.1 errors, sign and size as predicted, not significant alone; raw -0.17 +- 0.09). With the transverse distance instead: +0.01 +- 0.18, -0.10 +- 0.16, nothing. Side fact: b hadrons in Herwig decay a little closer (mean 6.14 against 6.53 mm; above 2 mm along the beam 51.4% against 53.1%). Even if the effect is real this makes only 0.2 x 0.017 = 0.003% between H and P. So decay distance does not make H - P.
- (The VM line was busy for 4 minutes at 23:21 to 23:25, one call lost.)

## 11. T24, first look (23:26) with 3 + 3 + 2 + 2 pieces (12,000, 12,000, 8,000, 8,000 events). Final judgement when more is read.
Events with a second vertex within 0.5 mm of the main one: tt H 12.7 +- 0.3%, tt P 13.8 +- 0.3%, multijet H 5.1 +- 0.25%, P 5.5 +- 0.25%. Top events really have extra vertices next to the main one.
Charged pT removed from the jet because the track belongs to another vertex within 2 mm, in % of the generated jet pT, at equal content:
| Pair | Predicted | Measured |
|---|---|---|
| P mj light, with b jet minus without | +0.3 to +0.45 | +0.21 +- 0.12 (H: +0.24 +- 0.22) |
| P light, mj minus tt | -0.2 to -0.4 | **-0.255 +- 0.036** |
| H - P tt b | -0.12 to -0.30 | -0.129 +- 0.079 |
| H - P tt light | -0.10 to -0.25 | -0.095 +- 0.060 |
| H - P mj light | within 0.05 of 0 | -0.008 +- 0.023 |
All five have the predicted sign and rough size; the mj - tt one is settled (7 errors). H - P in tt needs more events.

**T27, an independent and stronger test, prediction written 23:30.** Read only the vertices (200 bytes per event) for ALL events of the tables, mark every event by the distance to the nearest other vertex, and use the response of the tables, not the candidates.
 (a) Jets in events with another vertex within 0.5 mm have a lower charged response than jets in events with none within 2 mm: by 1% or more. If the difference is below 0.3%, the mechanism is wrong.
 (b) H has fewer such events than P in tt (seen: 12.7 against 13.8), equal in multijet within 0.3 points.
 (c) H - P rest in tt only from events with no other vertex within 2 mm: if this is the cause, tt b falls from +0.28 to below +0.15 and tt light from +0.23 (0.17 with the fine description) to below +0.10. If tt b stays above +0.20 the mechanism is not the main cause of H - P. (Chance vertices from pileup are equal in both programs, so the cut removes the same share of them.)
 (d) P-P mj - tt light in such events: raw rest falls from +0.32 to below +0.15.

## 12. T27 result on all top events (23:29): the loss is large and real, but it makes only a part of H - P
(a) **Confirmed, far above the threshold.** P tt, events with another vertex within 0.5 mm minus events with none within 2 mm, equal content: b jets **-6.42 +- 0.12%** (charged -5.93), light jets **-2.33 +- 0.15%** (charged -2.34). With another vertex at 0.5 to 2 mm: b -1.01 +- 0.07, light -0.40 +- 0.10.
(b) **Confirmed.** Events with such a vertex within 0.5 mm: H 12.83 +- 0.09%, P 13.59 +- 0.09% (difference -0.77 +- 0.12 points, 6 errors). Number of vertices equal (18.009, 18.018 +- 0.016), z spread equal: no pileup difference (C10 excluded again).
   The rate alone makes only 0.0077 x 6.4 = +0.05% (b) and +0.02% (light).
(c) H - P in tt only from events with no other vertex within 2 mm (55 terms / species):
| | all events | clean events | events with one within 0.5 mm | 0.5 to 2 mm |
|---|---|---|---|---|
| tt b | +0.282 +- 0.049 / +0.292 | **+0.157 +- 0.066 / +0.151** | +0.45 +- 0.17 | +0.28 +- 0.09 |
| tt light | +0.226 +- 0.051 / +0.160 | **+0.115 +- 0.075 / +0.050** | +0.34 +- 0.19 | +0.32 +- 0.10 |
   By the rule neither "cause" (b below 0.15) nor "not the main cause" (above 0.20): the rest falls by about 0.13 +- 0.045 (b) and 0.11 +- 0.055 (light) when split vertices are taken out. **Partial cause.** What stays in clean events (0.15, 0.05) is about what mj light has (0.07 +- 0.03).

**T28, predictions written 23:33 (attempts to break it).**
 (a) Mirror check: a vertex 2 to 5 mm away should be harmless (chance pileup). The H - P rest in events with the nearest vertex at 2 to 5 mm and in events with nothing within 5 mm must agree within 2 errors, both below the "all events" value. If the rest keeps falling with the distance far beyond 2 mm, the cut does something else than I think.
 (b) mj light H - P: the same cut must NOT change it (few b hadrons, equal rates): move below 0.05.
 (c) P-P mj - tt light in clean events: raw rest falls from 0.32 to below 0.15.
 (d) T24 with more events: response plus the removed charged pT: H - P in tt falls by 0.08 to 0.20 (b).
 (e) P all-hadronic - semileptonic light, charged (+0.30 +- 0.06, no generator difference): falls below 0.15 in clean events.
- **Source code check (23:32, public CMSSW repository).** CMSSW_10_6_25 `CommonTools/ParticleFlow/src/PFPileUpAlgo.cc`: a charged hadron is thrown out whenever its best vertex is not the first one, with no guard for vertices that are close. In 12_4_0 and 13_0_0 the same file has a guard (first two other vertices, |dz| below 0.2 cm: kept), and in 10_6_25 only the PUPPI configuration has it. So CMS knows the loss from split vertices and has repaired it in later releases; the 2016 legacy CHS jets used here do not have the repair. **The loss itself is not a discovery.** What would be new is only that it differs between Herwig and Pythia.

## 13. T28 (a) result (23:33)
H - P rest in tt by distance of the nearest other vertex (species description; every column is its own fit):
| | below 0.5 mm | 0.5-1 | 1-2 | 2-5 | above 5 mm | all events | above 2 mm | all minus above 2 mm |
|---|---|---|---|---|---|---|---|---|
| tt b | +0.54 +- 0.17 | +0.34 +- 0.14 | +0.17 +- 0.11 | +0.08 +- 0.10 | +0.23 +- 0.09 | +0.291 +- 0.048 | +0.147 +- 0.065 | **+0.144 +- 0.048** |
| tt light | +0.26 +- 0.19 | +0.24 +- 0.16 | +0.27 +- 0.14 | +0.10 +- 0.10 | +0.02 +- 0.11 | +0.168 +- 0.052 | +0.061 +- 0.072 | **+0.106 +- 0.056** |
With the flexible description (548 terms): tt b +0.265 to **+0.133 +- 0.065** (change 0.132 +- 0.047), tt light +0.182 to **+0.060 +- 0.076** (change 0.122 +- 0.057).
- (a) **passed:** 2-5 mm and above 5 mm agree (b -0.15 +- 0.14, light +0.08 +- 0.15), both below "all events". The rest is largest where the vertex is closest.
- The change is 2.8 and 2.1 errors; the two flavours together +0.128 +- 0.036 (3.5 errors, counting b and light jets as independent).
- What is left in clean events (b +0.13 +- 0.07, light +0.06 +- 0.08) agrees with mj light in all events (+0.07 +- 0.03).

## 14. T28 (e): P all-hadronic minus P semileptonic in clean events (23:35), no generator difference
| | all events | clean events | difference | charged, all / clean |
|---|---|---|---|---|
| light | +0.100 +- 0.073 | **+0.001 +- 0.092** | +0.100 +- 0.064 | +0.240 +- 0.064 / +0.235 +- 0.063 |
| b | +0.099 +- 0.070 | **-0.028 +- 0.083** | +0.127 +- 0.061 | +0.144 +- 0.054 / -0.014 +- 0.079 |
- **My written prediction (charged part of light below 0.15) FAILED:** it stays at 0.235. The total does go to zero, for b in the charged part as well. For light jets charged +0.24 and photon +0.21 stay together with a zero total, so another part of the jet (electrons and muons, only present in the semileptonic sample) must balance them. The charged part alone was a bad choice for light jets here, but I note the failure.
- The tracks at the main vertex: all-hadronic 130.6, H inclusive 118.7, P semileptonic 114.5 (degrees of freedom). Rate of vertices within 0.5 mm: 13.21 +- 0.13, 12.83 +- 0.09, 13.59 +- 0.09%. Multijet H 5.13 +- 0.06, P 5.09 +- 0.06: equal, as predicted in (b) of T27.
- **Consequence.** The split-vertex loss also differs between two Pythia top samples, by about as much as between H and P. So a good part of it in H - P comes from comparing an inclusive with a semileptonic sample, not from the generator.

**T29, prediction written 23:38.** Build an inclusive Pythia top sample: all-hadronic 0.457, semileptonic 0.438, two leptons 0.105 per event (scope/67800, if that is the two-lepton sample). H - P(inclusive): if process and split vertices together are the cause, tt b falls to below 0.20 and tt light below 0.10 in all events, and both agree with mj light (0.07) in clean events within 1.5 errors. If tt b stays above 0.22 in all events, the process does not matter much.

## 15. T29 and T28 (c) results (23:40)
H (inclusive) minus P **inclusive** (all-hadronic 71,000, semileptonic 158,000, two-lepton 46,000 events, weighted by branching fraction):
| | all events, 55 terms | all events, species | clean events (2 mm), 55 | clean, species | all minus clean |
|---|---|---|---|---|---|
| tt b | +0.264 +- 0.045 | **+0.274 +- 0.046** | +0.209 +- 0.057 | **+0.198 +- 0.060** | +0.076 +- 0.049 |
| tt light | +0.182 +- 0.046 | **+0.113 +- 0.046** | +0.120 +- 0.065 | **+0.061 +- 0.061** | +0.052 +- 0.045 |
| tt c | +0.089 +- 0.090 | +0.101 +- 0.091 | +0.084 +- 0.121 | +0.067 +- 0.116 | +0.035 +- 0.090 |
- For tt b my rule says (above 0.22 in all events): **the process does not matter much, and the b rest is NOT explained** by process plus split vertices. For tt light the rest goes down to what mj light has.
- With the right Pythia mixture the split-vertex part of H - P shrinks to +0.076 +- 0.049 (b) and +0.052 +- 0.045 (light). So most of the "partial cause" seen in T27/T28 was the unequal process of the two samples. Correcting my statement in section 13.
- **T28 (c) passed:** P-P mj - tt light: raw +0.373 to **+0.135 +- 0.062** in clean events, change of the response +0.280 +- 0.047 (6 errors). The rest that the method left between two Pythia samples (T1) is mostly split vertices (0.28) plus energy subtraction (0.15), a real detector effect and not a failure of the content fit.

**T30, prediction written 23:43 (last exploratory test).** b jets only. T21 showed +1.2 +- 0.4 for b jets whose charm hadron comes from beyond 2.5 cm. If decays far out (other particles than K0 handled wrongly in Herwig, cause C8) carry the b rest, H - P(inclusive) falls by more than 0.08 when jets with a charm radius above 2.0 cm or a second kaon are left out. Also: jets without a lepton (lepton decays of b). And T28 (b): mj light in clean events must move by less than 0.05.

## 16. T30 and T28 (b) results (23:41)
- **T30:** tt b against inclusive Pythia: all +0.274 +- 0.046; without second kaons and with charm radius below 2 cm +0.242 +- 0.048 (move 0.03, threshold 0.08): **far decays are excluded as the main cause.** No lepton, no tau: +0.290 +- 0.061. Clean events and charm radius below 2 cm: +0.184 +- 0.061. Flexible description: all +0.253 +- 0.048, clean +0.202 +- 0.060. So about +0.2 for b jets in tt resists everything I tried.
- A hint seen on the way, not predicted, 3 errors, about 5% of the b jets: jets with a charm radius above 2 cm keep +0.96 +- 0.28 after the second kaon is taken out, in the photon energy (+0.70 +- 0.23). It could mean that photons from decays far out are doubled in Herwig like the kaons. It would make 0.03 of the 0.27.
- **T28 (b) passed:** mj light H - P, clean minus all: all minus clean = -0.033 +- 0.023, opposite in sign to tt and within the 0.05 allowed. mj light in clean events +0.091 +- 0.031, all events of this subset +0.057 +- 0.028.
- Waiting for more T24 pieces (8 of 28 at 23:41). It will be judged once, at about 23:52, with what is there.

## 17. T24, final judgement (23:52): 56,000 (tt H), 54,000 (tt P), 12,000 + 12,000 (multijet) events
Charged pT removed because the track belongs to another vertex within 2 mm, % of generated jet pT, equal content:
| Pair | Predicted | First look (23:26) | **Final** | |
|---|---|---|---|---|
| P mj light, with b jet minus without | +0.3 to +0.45 | +0.21 +- 0.12 | +0.15 +- 0.09 (H +0.43 +- 0.24) | above the "wrong mechanism" line of 0.10, below the predicted size |
| P light, mj minus tt | -0.2 to -0.4 | -0.255 +- 0.036 | **-0.213 +- 0.019** | confirmed |
| H - P tt b | -0.12 to -0.30 | -0.129 +- 0.079 | **-0.044 +- 0.037** | **prediction failed** |
| H - P tt light | -0.10 to -0.25 | -0.095 +- 0.060 | **-0.048 +- 0.025** | **prediction failed** |
| H - P mj light | within 0.05 of 0 | -0.008 +- 0.023 | +0.023 +- 0.022 | confirmed |
By the rule written before (tt b between -0.05 and +0.05): **split vertices do not make the H - P rest.** They give at most about 0.05 of it. The first look was a fluctuation upwards, and the 0.13 +- 0.05 of T27 and T28 was partly one too (T29 with matched process already gave 0.076 +- 0.049). They do make most of the multijet minus top difference inside one generator.

(23:54 end. Report written. In section 15 the sentence about T27/T28 stands; section 17 is the last word on split vertices.)

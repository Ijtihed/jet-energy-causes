# Every experiment, with its verdict

The front page shows the tests that carry the result. This list has all of them, also those that failed, stayed unclear or were stopped. "Rule first" means that the metric and the limits were committed before the result was read.

| Test | Question | Verdict |
|---|---|---|
| K1 | Are kaons counted twice? Seen in reconstructed kaon pairs | **UNCLEAR.** 0.70 ± 0.14 in Herwig, but 0.51 ± 0.11 in the control where nothing was expected |
| K1b | The same, seen in the jet energy | Confirmed: step of 0.925 ± 0.017 at 2.9 cm, charged kaons show none. Repeated blind by an agent |
| K1c | The same in top pairs | Confirmed: 0.853 ± 0.025. 2.4 errors below K1b, reason not tested |
| C1a, C1b, C1c, C1d | Is it the CMSSW code? | Yes: hand-made events (160 of 160 as predicted), the same Herwig events with one setting changed ([case 2](cases/2_kaon/RESULT_C1B.md)), newer releases (200 of 200 hand-made cells; real 2024 events were tested with 4 kaons only). The same setting also removes the copies of other hadrons, slope 1.17 ± 0.08, higher than my prediction of 0.9 ([C1d](cases/2_kaon/RESULT_C1D.md)) |
| **K5, K5b** | Does it explain the open question of the CMS thesis? | Kaons only (K5): **PART OF IT**, 77 ± 6%. With the other hadrons that are simulated twice (K5b): explains it by the rule, 85 ± 6%, and 84 ± 5% in a second set of jets. About 0.9 of 6 points stay ([case 15](cases/15_thesis_question/RESULT.md)) |
| K3 | Calibrate each flavour separately with Herwig as pretend data | **STOPPED** before any result: the repaired gluon label did not reach the quality my rule asked for (84% of jets near a parton in Herwig, 96% in Pythia, limit 5 points). The rule said: no gluon claim from this label. R6 used it later with other checks |
| K3b | Do separate corrections carry over from Z + jet to top pairs? | **INCONCLUSIVE.** With public data the noise is larger than the gain |
| K4 | Do three quantities explain all jets? | Said "enough" for b jets. **WITHDRAWN**: an accident of putting unlike baryons in one group |
| E0 | How good is the straight-line estimate? | Right to 5 to 10% of its size when one share is pushed. The table of causes carries an error for it (half the change with the slopes of Herwig, and the full size of the curved part) |
| **E1** | Are straight lines good enough? | **THE LINE FAILS**: 17 of 22 rows, 19 were needed. Four of the five rows that fail are below 100 GeV, the fifth is gluon jets of 200 to 300 GeV. The three main rows move by 0.07% at most ([case 16](cases/16_curved_response/RESULT.md)). Two predictions failed |
| **E2** | Does the repaired parton label give the same numbers as true labels? | **LABEL CONFIRMED** for u, d, s and for gluon jets of 100 to 200 GeV ([case 17](cases/17_true_labels/RESULT.md)). One of my predictions was wrong |
| **G2** | Does the method give the number in use when it gets the older programs? | Herwig++ against Pythia 6: **POSITIVE CONTROL PASSED** (+1.99 ± 0.26 against +1.85). Herwig++ against Pythia 8 of 2015, against the CMS files of 2018: value right, verdict **UNCLEAR**. Double simulation in the samples of 2015: first test **UNCLEAR**, second **PRESENT** ([case 18](cases/18_older_programs/RESULT.md)) |
| **H1** | The same numbers from other files (NanoAOD), read by another program? | **AGREES.** Chi-square 5.5 for eleven numbers, probability 0.90 ([case 20](cases/20_other_files/RESULT.md)) |
| **H2** | Can LHC data decide the kaon question? Rehearsal in simulation, four designs | Ratio for 1 to 20 GeV: **DOES NOT DECIDE**, both programs give the same. Amount: **DOES NOT DECIDE**, 2.8 errors where 3 were required. Ratio for hard kaons: **DOES NOT DECIDE** with the jets there are, about 810,000 needed. First prediction (efficiency cancels) **FAILED** ([case 21](cases/21_kaon_rehearsal/RESULT.md)) |
| H3 | Which programs are in the CMS files of 2018? | A calculation without a rule: they fit Herwig++, not Herwig 7 ([comparisons](COMPARISONS.md)) |
| V2 | The table of causes, second version | No rule. Second program agrees in 280 values. Medians close to the thesis, no statistical agreement claimed (chi-square 97.7 for 28 rows) ([case 19](cases/19_table_of_causes/RESULT.md)) |
| V3 | Do event weights matter? | No, below 0.01% (case 19) |
| G1 | Do visible kaons and Lambda tell the invisible content? | Kaons yes, only just. **Neutrons no** |
| S1 | Do too many kaons explain light jets? | Most of it ([case 4](cases/4_kaon_rates/RESULT.md)) |
| B1, B2 | Does the b-baryon rate matter? What do both programs give at LEP? | Yes, +0.47 ± 0.02% ([case 3](cases/3_b_baryons/RESULT.md)). One of its own checks was **not met** in top pairs (response of baryon jets differs between the programs by 3.4 errors). A second test, in multijet events, did not see the mismatch. At LEP: gluons that split into strange pairs as the full cause of the extra strange mesons: **REJECTED** (about a third of the excess). Order of settings changes the coupling ([case 7](cases/7_cold_read/RESULT.md)) |
| D1 | Which program has the right kaon rate in collision data? | By the rule **NEITHER, provisional**. It speaks against Herwig. Pythia stays open, because the tracking is not corrected ([case 5](cases/5_collision_data/RESULT.md)) |
| R1 | Does the pileup subtraction make the rest in b jets? | **NO** |
| R2 | Does the packing of particles in the jet make it? | **NO** |
| R3 | An agent with 31 tests on the same rest | Main prediction **FAILED**, a real detector effect found ([case 12](cases/12_open_question/RESULT.md)) |
| S2 | First budget of all jet types | Explored without a rule, replaced by R4 ([case 1](cases/1_budget/RESULT.md)) |
| R4 | b against light jets with the same top decays | The fault dominates ([case 8](cases/8_b_minus_light/RESULT.md)) |
| R5, R11 | The quantity CMS uses, b jets | With the fault not covered by the number in use, without it covered ([case 9](cases/9_cms_quantity/RESULT.md)) |
| R6, R8 | Gluon jets | My first rule came out **NEGATIVE**, and the unexplained part of gluon against quark jets was **OPEN** (+0.28 ± 0.10% over all momenta, first version of the table); the cancellation was then predicted and confirmed in pure gluon jets ([case 10](cases/10_gluon_jets/RESULT.md)) |
| R7 | Does the wrong coupling matter? | Not for b against light jets. First **UNDECIDED**, then more events were made, without a written rule for that step ([test](cases/10_gluon_jets/RESULT_COUPLING.md)) |
| R9 | Gluon jets at LEP | CMS settings of Herwig contradicted, Pythia not ([case 11](cases/11_lep_gluon_jets/RESULT.md)) |
| R10 | Where do the extra kaons come from? | One line. Two of its predictions for gluon against quark jets **FAILED**; its size for b jets is **UNDECIDED** against a limit of 0.1% ([case 14](cases/14_strange_setting/RESULT.md)) |
| T1, T1b, T1b-2 | Can agents find planted faults? | Known kinds: agent 30 of 32, script 25. Unlisted kinds: agent 8 of 8, one reading 7, script 0. **Too easy**, found by an audit: loud faults between halves of one sample ([benchmark](benchmark/README.md)) |
| **X1** | Does an agent that is not told the kinds of faults do as well as a program that knows them, on real pairs of programs? | Agent 13 of 13 hidden changes and no false claim, program 11 and one, one reading 6 and none. **NO DIFFERENCE SHOWN** between agent and program (p = 0.50, 12 pairs). By the rule the agent is **USABLE** on real pairs, one reading is **NOT RELIABLE ENOUGH YET** ([small test](benchmark/small_test/RESULT.md)) |
| T2, T2b | A real difference without names | Found by the agent, and by one reading ([case 6](cases/6_blind_case/RESULT.md)). My first claim that an agent was needed is withdrawn |
| T3 | Two agents read two settings files | Both found the changed coupling ([case 7](cases/7_cold_read/RESULT.md)) |

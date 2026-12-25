# Can LHC data decide the kaon question? Four designs, tested in simulation (2026-12-25)

**Why.** My plan for weeks 8 to 12 was a ratio: kaons in gluon jets over kaons in quark jets, from CMS open data. A reader asked for a convincing design: impure samples of quark and gluon jets, tracking, kaons that are not found, a realistic error. So I played it through. One program is the pretend data, the other one gives the correction. **The plan as it stood would have failed.**

Each design had its rule before it was run ([PREREG.md](PREREG.md)); designs 2 to 4 were written after the result of the one before. Jets of 100 to 200 GeV without b hadrons.
- **G, gluon-rich:** all jets of multijet events. Two thirds are gluon jets.
- **Q, quark-rich:** quark and gluon jets of top pairs with true labels, mixed as opposite a Z boson: 22% gluon, 54% u or d, 13% s, 10% c.
- **Kaons:** K0S in the stored list of CMS, mass window, side bands taken off.

| Design | What came out | Verdict |
|---|---|---|
| 1. Ratio G over Q, correction for all kaons together | The efficiency does not cancel. Kaons are found 1.22 (Herwig) and 1.31 times (Pythia) as often in G as in Q, because they are softer there. **I had predicted that it cancels within 5%** | rule passed, but the test was too blunt to mean much |
| 2. The same with the efficiency in steps of kaon momentum, kaons of 1 to 20 GeV | **Both programs give the same ratio,** 1.24 ± 0.01 and 1.25 ± 0.02. In this range Herwig makes 47% more kaons in both kinds of jets, so a ratio throws away what is different | **DOES NOT DECIDE** |
| 3. The amount itself, kaons of 1 to 20 GeV | The programs are 47% apart. The rehearsal gives the truth back within 2.1% in G and 5.7% in Q. With the assumed tracking errors 16.7% in G and 18.2% in Q: 2.8 and 2.6 errors | **DOES NOT DECIDE,** just below the limit of 3 |
| 4. Ratio G over Q for hard kaons, 20 to 60 GeV | Here the programs differ in what the gluon row depends on, 18% in the mixtures. Tracking cancels (1.5%). But 68,900 jets give an error of 20%. About 810,000 quark-rich jets are needed | **DOES NOT DECIDE** with the Z → μμ events of 2016 |

(In the output of design 2 the quark mixture still had the strange quarks of W decays, 28% of the light quarks. Opposite a Z boson it is 20%. The numbers here are with 20%. Nothing changes in the verdict.)

## What is different in the programs
![Two questions](../../figures/fig_question.png)

*a: share of the jet momentum in K0S of 1 to 20 GeV, jets made from scratch. b: ratio expected for the real mixtures. `python -m jetscope.kaons`*

| K0S, jets made from scratch | Pythia 8 | Herwig, CMS 2016 | Herwig, CMS 2024 | Herwig, one line corrected |
|---|---|---|---|---|
| 1 to 20 GeV, gluon jets, % of the momentum | 2.83 ± 0.05 | 4.12 ± 0.04 | 3.33 ± 0.05 | 3.25 ± 0.06 |
| 1 to 20 GeV, gluon over quark jets | 1.64 ± 0.05 | 1.58 ± 0.03 | 1.72 ± 0.03 | 1.79 ± 0.06 |
| above 20 GeV, gluon over quark jets | **0.44 ± 0.02** | 0.64 ± 0.02 | 0.68 ± 0.03 | 0.72 ± 0.05 |

So there are two questions, not one.
1. **How many kaons are there in LHC jets?** The Herwig settings that LEP excludes make 4.1%, the three that agree with LEP 2.8 to 3.3%. This asks whether the rate of LEP holds at the LHC. It can be measured in the summer, to about 17%. It cannot separate the three that agree with LEP.
2. **How are hard kaons shared between gluon and quark jets?** This keeps the gluon row half a percent apart. It needs twelve times more quark-rich jets than the public Z → μμ events hold. Electrons and photon + jet can give more; I have not counted them.

## The errors of design 3
| Error on the amount | G | Q | What could make it smaller |
|---|---|---|---|
| Efficiency for all kaons, assumed | 10% | 10% | the standard track corrections of CMS |
| Loss that grows with the flight distance, assumed 30% at 20 cm | 11% | 11% | **the data themselves:** the lifetime of the kaon is known, so the distribution of distances shows the loss |
| Loss that depends on momentum, assumed | 8% | 8% | the same in steps of momentum |
| Rehearsal | 2.1% | 5.7% | more simulated events |
| Number of events | 2.4% | 3.8% | G: more events exist. Q: electrons |

The assumed sizes are larger than what CMS reports for its 2016 tracker (data against simulation mostly within 10%, arXiv:2201.05578). They were fixed before the result.

**A third thing I had wrong:** 28% of the light quarks from W decays in these jets are strange quarks (W to c s). They carry twice the kaons of u and d. The earlier version of the plan had a ratio of 0.92 and 1.00 for real mixtures that ignored this. It is withdrawn.

**Limits.** Simulation only. No background to Z events, no trigger, no pileup difference between data and simulation. Decays of particles outside the jet that point into it are in the side bands only on average. The count of 68,900 jets is an extrapolation from 12.0 million events ([case 5](../5_collision_data/RESULT.md)).

Files: `h2_result.py` (design 1), `h2_second.py`, `h2_third.py`, `h2_fourth.py`, `h2_explore.py`, `h2_settings.py` (looking, no rule), `h2_strange_share.py`, `h2_export.py`, outputs next to them. They read the stored jets of the working project, which are too large for this folder; `python -m jetscope.kaons` calculates designs 2 to 4 from sums.

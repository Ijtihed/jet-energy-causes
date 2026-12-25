# Why do simulations disagree about jet energy? A table of causes

**Project proposal for HIP-2027-063, Agentic AI: jet physics at the LHC.** Demonstration, plan, and the evidence for each statement here: https://github.com/Ijtihed/jet-energy-causes

**In short.** CMS takes the flavour part of the jet energy uncertainty from the difference between two simulation programs, Pythia and Herwig. I propose to find the causes one by one: AI agents search, a new simulation or a measurement decides. A first version, on public data, found that some particles are simulated twice in Herwig samples. Hand-made events show the same up to CMSSW 15_0. The goal is a validated attribution and, where possible, a smaller uncertainty.

## The problem
For b jets this uncertainty is the largest single item in one CMS top-mass measurement, 0.19 GeV (arXiv:2302.01967). It says how far two programs are apart, not how well the jet energy is known. I took it apart in public CMS simulation of 2016, by the CMS formula: each number is relative to the jet opposite a Z boson. "In use" is Herwig++ 2.3 minus Pythia 6.4.

| Herwig minus Pythia, jet response | In use | Herwig 7, Pythia 8 | What is inside |
|---|---|---|---|
| **b jets,** 300 to 500 GeV, multijet events | −0.49% | +2.80 ± 0.38% | A fault: some particles are simulated twice. After its estimated effect is taken out: −0.21 ± 0.35% |
| **b jets,** 100 to 200 GeV, top pairs | −0.48% | +0.59 ± 0.15% | The same fault, +0.6%. Under it kaons +0.5%, neutrons and hyperons −1.0%, other +0.4%, rest +0.1% |
| **Gluon jets,** 100 to 200 GeV, top pairs | +1.11% | +0.12 ± 0.21% | Parts cancel: neutral kaons −0.5%, neutrons and hyperons +0.5%, other +0.4%, small parts −0.3% |

The first number is large because of a fault. In the last one several parts partly cancel. Light-quark jets differ by −0.18 ± 0.18% (in use −0.23%). These are means, as in the CMS formula. With the median the first number is +1.41 ± 0.31%.

![Figure](figures/fig_strip.png)
*Public CMS simulation of 2016 (a, c), my own events (b, d). a: circles are top pairs, squares multijet events. b: each point is one b or c jet, simulated with the setting off and on. Far kaon: neutral, made more than 2.9 cm from the beam. c: gluon jets of 100 to 200 GeV by cause; parts count in place of charged pions. d: rates per charged particle in three-jet events at the Z, simulation over DELPHI data; corrected: one Herwig line changed.*

**The fault is still in the code.** In the Herwig samples I tested, neutral kaons and a few other hadrons that are stored as intermediate (status 11) go through the detector simulation twice if made more than 2.9 cm from the beam. CMS developers repaired such double counting in 2022 (CMSSW pull request 39427). A change in 2023 opened it again in the settings I tested (40820, open issue 50253): in hand-made events I see it in releases 13_0, 14_0 and 15_0, among them the release of the 2024 Herwig multijet sample. The code is unchanged in 17_0. I have not looked into a Run 3 production sample, and found no public note that it hits Herwig samples or what it does to jet energy. My first question: what of this does CMS know?

## The project, and what it can gain
**I propose to split the difference into contributions that can each be tested,** for u/d, s, c, b and gluon jets, in steps of momentum. A fault gets repaired. A contribution from particle rates is held against measurements. How the error of a measurement, its use in LHC jets, the detector and the correlations become one uncertainty is the research question.

| Three causes, estimated | Programs apart | What is measured | Its error, in jet energy |
|---|---|---|---|
| b jets: number of b baryons | 0.47% | Z decays: 8.4 ± 1.1%. Herwig 21%, Pythia 5% | 0.03% |
| Gluon jets: neutral kaons | 0.50% | LEP, charged kaons: Herwig 1.41 ± 0.05 of the measured rate, Pythia 1.03 ± 0.04 | 0.07% |
| Gluon jets: neutrons, hyperons | 0.51% | LEP: protons and Λ. Neutrons: none found | 0.09%, if like protons |

**Estimates, not reductions.** If the rate at the Z held at the LHC, the error of its measurement alone would be worth 0.03% in b jets; a share of 12% there would move the number by 0.11%. For gluon jets LEP is not enough. With one Herwig line corrected, both agree with the charged kaons of LEP, but at 100 to 200 GeV the half percent stays. A rehearsal in simulation changed my plan: a ratio of gluon to quark jets shows nothing where a tracker finds kaons. Their amount should be measurable to about 17% with assumed tracking errors. This tests whether settings that agree with LEP also fit LHC jets: Pythia and the Herwig of 2016 are 47% apart (2.8 errors). It does not choose between today's programs, which are 13 to 16% apart. Hard kaons might, but my method for them did not pass: the ambitious part. ATLAS explained its difference by baryons, calibrated Herwig to Pythia, and its flavour uncertainty "was reduced to a negligible level" (arXiv:2407.15627).

## Why it is realistic
- **A first version exists:** 28 rows for b, c, gluon and light-quark jets (u, d, s together), from public data. In the fitted model the unexplained part is compatible with zero in all rows together (probability 0.84), in one row only within 0.2 to 0.7%.
- **It gives a known number back.** With the older programs +1.99 ± 0.26%, in use +1.85% (gluon minus light-quark jets).
- **It accounts for most of an open rise.** In a CMS thesis (A. Potrebko, Riga 2025) the response rises more in Herwig when the b hadron flies far, for an unknown reason. In my version of that analysis the fault makes 85 ± 6% of it.
- **Causes can be tested, not only fitted.** I simulated the same events again with one CMSSW setting changed, and the fault was gone (figure, b). Then I exchanged particles: neutral kaons, or neutrons and hyperons, entered the simulated detector as charged pions. In new Pythia events the response changed by 0.88 ± 0.09 and 1.01 ± 0.07 times the predicted amount in gluon jets rich in them, by 1.04 ± 0.11 and 0.86 ± 0.14 in light-quark jets not chosen by content. The kaons that Herwig makes in excess of LEP come from one line in its CMS settings of 2016 (figure, d).

## What the AI agents do
A fixed program found the kaons that are simulated twice. Agents (Claude) did what needs many sources at once:

| Problem | What an agent did | What decided |
|---|---|---|
| Herwig files list wrong partons. Which jets are gluon jets? | Worked out the pattern and restored a quarter of the events | 0.2% wrong in test files, 3 to 4% expected in the real ones. The gluon row above does not need it |
| Why too many kaons? | Read the history of Herwig and found two settings that were changed apart | New events. Its own repair removed a third, the other setting nearly all |
| Is the fault only about kaons? | Repeated the test without knowing the result, and saw other hadrons copied too | The same events, one setting changed |

**A small blind test.** A random generator hid 13 changes in 12 pairs of samples. An agent that was not told the kinds found all 13, with no false claim, a program that knew them 11, one AI reading 6. Twelve pairs are too few to rank them.

**How I check.** Tests had a rule before the result; some were amended, the table and first looks had none. A second program gives the same table from the same sums. A third read 7.6 million events in other files: all eleven differences are statistically compatible, and the gluon row becomes +0.33 ± 0.14%. Failures stay in the record. Tables alone cannot tell a detector fault from an unrecorded property (proved in Lean 4), so a new simulation or a measurement decides, never an AI. The proved model of the fault agrees with real CMSSW in 360 of 360 cases. **The best test is yours:** hide something in a sample.

## Plan, June to August 2027

| Weeks | Work | Result you can use | If it does not work |
|---|---|---|---|
| 1 to 3 | Your blind test. The first table on samples you choose. Are Run 3 Herwig samples affected by the double counting? If yes: a small sample simulated again with the repair | Test score, list of affected samples, size of the effect | No access yet: public samples of 2015 and 2016, and my own events in current releases |
| 3 to 8 | The full table: all flavours, s apart from u and d. Each large part tested by changing that one thing. With you: how a cause becomes an uncertainty with correlations | The table, and a tested package | Samples too small: fewer steps in momentum |
| Week 8 | **Decision with you:** which open part comes next | One page: sizes, errors | |
| 8 to 12 | Do LEP rates hold at the LHC? In CMS open data: the amount of neutral kaons in multijet and Z + jet events. b baryons from published LHCb data | An error for carrying LEP rates to the LHC | Tracking not under control by week 10: published rates only (ATLAS, LHCb, LEP) |
| 12 to 13 | Compare the table with your flavour response from data. Effect on the top-mass work. Handover | Short note, package, JitJet example if wanted | |

The first eight weeks are useful even if the rest fails. What lasts is a tested package for every new sample. `PLAN.md` has the steps and the ambitious plan. It continues work of your group: A. Pirttikoski's thesis (2021) wanted its study of b-hadron rates repeated with Herwig 7, and your pfnano note "needs a second generator".

## What I bring and what I want to learn
I am a mathematics master's student at Aalto. My courses include Monte Carlo particle transport, computational physics, numerical methods, finite elements and parallel programming. I work in Linux with C++ and Python, also on supercomputers. I set the question, the rules of evidence and the limits. AI agents wrote most of the code and did most of the searching, under my direction. What I miss most is physics judgement: when you call an effect real, and how the global fit uses the flavour uncertainty. So once a week I would like to explain one row of the table to you, without the AI.

## Limits
Public samples of 2016, one tune per program, central jets. A calorimeter error that both programs share does not show. The fault is taken out by calculation; the same-events tests used other events, without pileup. An uncorrected first look at kaons in LHC data finds fewer than both programs and does not choose between them. CMS files of 2018 give larger gluon numbers, closer to Herwig++ than to Herwig 7 (`COMPARISONS.md`). Which one is it? I claim no change of the top mass.

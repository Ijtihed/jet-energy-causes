# Why do simulations disagree about jet energy? A table of causes

**Project proposal for HIP-2027-063, Agentic AI: jet physics at the LHC.** Demonstration, plan, and the evidence for each statement here: https://github.com/Ijtihed/jet-energy-causes

**In short.** CMS counts the difference between two simulation programs as uncertainty, whatever its causes are. I propose to find the causes one by one: AI agents search, a new simulation or a measurement decides. A first version, on public data, found that some particles are simulated twice in Herwig samples, and that current CMS software still does it. It also shows the possible gain: where a measured rate holds at the LHC, a cause of half a percent shrinks to about 0.1%.

## The problem
CMS takes the flavour part of the jet energy uncertainty from the difference between Pythia and Herwig. For b jets it is the largest single item in the CMS top-mass measurement, 0.19 GeV (arXiv:2302.01967). But a difference says how far two programs are apart, not how well the jet energy is known. I took it apart in public CMS simulation of 2016, by the CMS formula: each number is relative to the jet opposite a Z boson. "In use" is Herwig++ 2.3 minus Pythia 6.4.

| Herwig minus Pythia, jet response | In use | Herwig 7, Pythia 8 | What is inside |
|---|---|---|---|
| **b jets,** 300 to 500 GeV, multijet events | −0.49% | +2.80 ± 0.38% | A fault: some particles are simulated twice. Without it −0.21 ± 0.35% |
| **b jets,** 100 to 200 GeV, top pairs | −0.48% | +0.59 ± 0.15% | The same fault, +0.6%. Under it neutral kaons +0.5%, neutrons and hyperons −1.0%, other +0.4% |
| **Gluon jets,** 100 to 200 GeV, top pairs | +1.11% | +0.12 ± 0.21% | Parts cancel: neutral kaons −0.5%, neutrons and hyperons +0.5%, other +0.4% |

The first number is large because of a fault, the last one is small because differences cancel. Light-quark jets differ by −0.18 ± 0.18% (in use −0.23%). These are means, as in the CMS formula. With the median the first number is +1.41 ± 0.31%. **If CMS renewed its uncertainty in the old way, both would go into it.**

![Figure](figures/fig_strip.png)
*Public CMS simulation of 2016 (a, c), my own events (b, d). a: circles are top pairs, squares multijet events. b: each point is one b or c jet, simulated with the setting off and on. Far kaon: neutral, made more than 2.9 cm from the beam. c: gluon jets of 100 to 200 GeV by cause; parts count in place of charged pions. d: rates per charged particle in three-jet events at the Z, simulation over DELPHI data; corrected: one Herwig line changed.*

**The fault is still there.** In Herwig samples, neutral kaons and a few other hadrons made more than 2.9 cm from the beam go through the detector simulation twice. CMS developers repaired such double counting in 2022 (CMSSW pull request 39427). A change in 2023 opened it again (40820, open issue 50253). In hand-made events I see it in releases 13_0, 14_0 and 15_0, among them the release of the 2024 Herwig multijet sample. The code is still the same in 17_0. I found no public note that it hits Herwig samples, or what it does to jet energy. My first question to you: what of this does CMS know?

## The project, and what it can gain
**I propose to split the difference into causes that can each be tested,** for u/d, s, c, b and gluon jets, in steps of momentum. A fault gets repaired. A hadron rate that is measured gets the error of its measurement. A rate that nobody has measured becomes a measurement to make. What stays unexplained stays an uncertainty.

| Three causes, worked out | Programs apart | What is measured | Its error, in jet energy |
|---|---|---|---|
| b jets: number of b baryons | 0.47% | Z decays: 8.4 ± 1.1%. Herwig 21%, Pythia 5% | 0.03% |
| Gluon jets: neutral kaons | 0.50% | LEP, charged kaons: Herwig 1.41 ± 0.05 of the measured rate, Pythia 1.03 ± 0.04 | 0.07% |
| Gluon jets: neutrons, hyperons | 0.51% | LEP: protons and Λ. Neutrons: never | 0.09%, if known as well as protons |

**What this shows.** If the rate at the Z holds at the LHC, b baryons shrink from half a percent to 0.03%; if their share is 12% there, to 0.11%. For gluon jets LEP is not enough. With one Herwig line corrected, both programs agree with LEP on kaons, but in gluon jets of 100 to 200 GeV the half percent stays. LHC jets must decide. A rehearsal in simulation changed my plan: a ratio of gluon to quark jets shows nothing where a tracker finds kaons. The amount of kaons can be measured to about 17%; Pythia and the Herwig of 2016 are 47% apart, just under the three errors I ask for. This tests the LEP rate. The gluon row needs hard kaons and about 810,000 quark-rich jets, twelve times the public Z → μμ events of 2016: the ambitious part. ATLAS explained its difference by baryons, calibrated Herwig to Pythia, and its flavour uncertainty "was reduced to a negligible level" (arXiv:2407.15627). In CMS gluon jets kaons matter as much.

## Why it is realistic
- **A first version exists:** 28 rows, all flavours, from public data, on one ten-core computer. The part that nobody has explained is compatible with zero in all rows together (probability 0.84), in a single row only within 0.2 to 0.7%.
- **It gives a known number back.** With the older programs +1.99 ± 0.26%, in use +1.85% (gluon minus light-quark jets).
- **It answers most of an open question.** A CMS thesis (A. Potrebko, Riga 2025) renewed the uncertainty with today's programs. Open: why does the response rise more in Herwig when the b hadron flies far? The fault makes 85 ± 6% of it.
- **Causes can be tested.** I simulated the same events again with one CMSSW setting changed, and the fault was gone (figure, b). The extra kaons come from one line in the Herwig settings of 2016. Corrected, they agree with LEP (figure, d).

## What the AI agents do
A fixed program found the kaons that are simulated twice. Agents (Claude) did what needs many sources at once:

| Problem | What an agent did | What decided |
|---|---|---|
| Herwig files list wrong partons. Which jets are gluon jets? | Worked out the pattern and restored a quarter of the events | 0.2% wrong in test files, 3 to 4% expected in the real ones. The gluon row above uses true labels |
| Why too many kaons? | Read the history of Herwig and found two settings that were changed apart | New events. Its own repair removed a third, the other setting nearly all |
| Is the fault only about kaons? | Repeated the test without knowing the result, and saw other hadrons copied too | The same events, one setting changed |

**A small blind test.** A random generator hid 13 changes in 12 pairs of Herwig and Pythia samples. An agent that was not told the kinds found all 13, with no false claim, a program that knew them 11, one AI reading 6. Twelve pairs are too few to rank them. In the summer the same loop runs on your samples.

**How I check.** Each test had its rule before its result (the table had none). A second program gives the same table from the same sums. A third read 7.6 million events in another file format: eleven of eleven numbers agree. The gluon row becomes +0.33 ± 0.14%. Failed predictions stay in the record. Tables alone cannot tell a detector fault from a property that nobody wrote down (proved in Lean 4), so a new simulation or a measurement decides, never an AI. The proved model of the double simulation agrees with real CMSSW in all 360 hand-made cases. **The best test is yours:** hide something in a sample.

## Plan, June to August 2027

| Weeks | Work | Result you can use | If it does not work |
|---|---|---|---|
| 1 to 3 | Your blind test. The first table on samples you choose. Are Run 3 Herwig samples affected by the double counting? If yes: a small sample simulated again with the repair | Test score, list of affected samples, size of the effect | No access yet: public samples of 2015 and 2016, and my own events in current releases |
| 3 to 8 | The full table: all flavours, s apart from u and d. With you: how a cause becomes an uncertainty with correlations | The table, and a tested package | Samples too small: fewer steps in momentum |
| Week 8 | **Decision with you:** which open part comes next | One page: sizes, errors | |
| 8 to 12 | Do LEP rates hold at the LHC? One measurement in CMS open data: the amount of neutral kaons in multijet and Z + jet events. b baryons from published LHCb data. DELPHI if time is left | An error for carrying LEP rates to the LHC | Tracking not under control by week 10: published rates only (ATLAS, LHCb, LEP) |
| 12 to 13 | Compare the table with your flavour response from data. Effect on the top-mass work. Handover | Short note, package, JitJet example if wanted | |

The first eight weeks are useful even if the rest fails. What lasts is a tested package for every new sample. `PLAN.md` has the steps and the ambitious plan. It continues work of your group: A. Pirttikoski's thesis (2021) wanted its study of b-hadron rates repeated with Herwig 7, your pfnano note "needs a second generator", and your talk of August 2026 names DELPHI open data.

## What I bring and what I want to learn
I am a mathematics master's student at Aalto with a background in computing. I work in Linux with C++ and Python, also on supercomputers. I set the question, the rules of evidence and the limits. AI agents wrote most of the code and did most of the searching, under my direction. What I miss most is physics judgement: when you call an effect real, and how the global fit uses the flavour uncertainty. So once a week I would like to explain one row of the table to you, without the AI.

## Limits
Public samples of 2016, one tune per program, central jets. An error of the calorimeter model that both programs share does not show in the table. The fault is taken out by calculation; the same-events test used other events. A first look at kaons in LHC data speaks against Herwig and leaves Pythia open (tracking not corrected). CMS files of 2018 give larger gluon numbers. They fit Herwig++ and not Herwig 7 (`COMPARISONS.md`). Is that right? I claim no change of the top mass.

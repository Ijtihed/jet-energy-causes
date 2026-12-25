# Why do simulations disagree about jet energy?

**Student:** Ijtihed Kilani, MSc Mathematics, Aalto University

**Position:** HIP-2027-063, Agentic AI: jet physics at the LHC, June to August 2027

**Code, data and evidence:** https://github.com/Ijtihed/jet-energy-causes

## Motivation

CMS compares two simulation programs, Pythia and Herwig, to see how well it knows the energy of a jet. They differ slightly for light-quark, b-quark and gluon jets, and CMS takes this difference as an uncertainty (arXiv:1607.03663). In one top-mass measurement the b-jet part is the largest single item, 0.19 GeV (arXiv:2302.01967).

A difference only says how far apart two programs are. It does not say why. The reason could be a software fault, a wrong setting, or a particle rate that has not been measured well enough. Each of these needs a different fix.

I want to find the reasons one by one and test each of them. AI agents do the searching. A new simulation or a measurement decides. I have already built a first version with public CMS data.

## What I found so far

All numbers are Herwig 7 minus Pythia 8 in public CMS simulation of 2016, calculated with the CMS formula. The numbers in use come from the older programs Herwig++ 2.3 and Pythia 6.4.

| Jets | In use | What I find | What is behind it |
|---|---|---|---|
| **b,** 300 to 500 GeV | −0.49% | +2.80 ± 0.38% | A fault. After its estimated effect is taken out, −0.21 ± 0.35% is left |
| **Gluon,** 100 to 200 GeV | +1.11% | +0.12 ± 0.21% | Larger parts that partly cancel: neutral kaons −0.5%, neutrons and hyperons +0.5%, other content +0.4%, small parts −0.3% |

**A fault in the simulation.** In the Herwig samples I tested, some particles go through the detector simulation twice. Most of them are neutral kaons made more than 2.9 cm from the beam. This makes b jets look too energetic. I simulated the same events again with one CMSSW setting changed, and the effect was gone. CMS developers repaired this kind of double counting in 2022 (pull request 39427). A change in 2023 opened it again in the settings I tested (40820, open issue 50253). My hand-made events still show it in CMSSW 15_0. I have not checked a Run 3 sample, so my first question to you is what CMS already knows about this.

**An open question in a CMS thesis.** A. Potrebko (Riga, 2025) saw that the b-jet response rises more in Herwig when the b hadron flies further, and left the reason open. In my version of that analysis the fault accounts for 85 ± 6% of this rise.

**One wrong setting.** The CMS Herwig settings of 2016 make 1.41 ± 0.05 times as many charged kaons in gluon jets as LEP measured. One line causes it. With that line corrected the number is 1.09 ± 0.04.

**A direct test of the parts.** The split into parts comes from a fit, so I tested the two largest ones directly. I took new Pythia events, turned one kind of particle into charged pions, and simulated the detector again. The measured change divided by the predicted change should be 1. For neutral kaons I get 0.88 ± 0.09 in gluon jets and 1.04 ± 0.11 in light-quark jets. For neutrons and hyperons I get 1.01 ± 0.07 and 0.86 ± 0.14.

![Figure](figures/fig_three.png)
*a: b jets with (orange) and without (white) the particles simulated twice. Circles: top pairs, squares: multijet events. b: the same jets with one setting off and on. c: inside the small gluon difference. Public CMS simulation (a, c), my own events (b).*

## What I want to do

The goal is a table of causes that CMS can use. For each type of jet it says what makes the programs differ, by how much, and which test shows it. These are the three results I am aiming for.

**Clean samples.** I want to find out which Run 3 Herwig samples have the double simulation, and how much it matters there. If one is affected, I will simulate a small part of it again with the repair.

**A full table of causes.** It covers all jet flavours in steps of momentum. I will test every large part by changing only that one thing.

**A first answer about kaons.** In gluon jets, neutral kaons pull the two programs half a percent apart. LEP cannot settle this. Once the wrong setting is corrected, both programs are close to LEP on kaons and still differ in LHC jets. So I want to measure the amount of neutral kaons in CMS open data. In a rehearsal with simulation the error was about 17%, with assumed tracking errors. That can test whether settings that fit LEP also fit LHC jets. It cannot choose between today's programs. For that I do not have a working method yet.

**What this could gain.** A cause that is known can be measured. For example, the programs disagree about how often a b quark becomes a baryon, and this moves b jets by 0.47%. The rate is measured in Z decays, and the error of that measurement is worth only 0.03%. This helps only if the same rate holds in LHC jets, so it is an estimate and not a result. ATLAS explained its own difference by baryons, and its flavour uncertainty "was reduced to a negligible level" (arXiv:2407.15627).

## How I use AI agents

The agents read code, version histories and data, and suggest causes. They do not decide. One agent read the history of Herwig and found the two settings behind the extra kaons. New simulations then showed which one matters. Another agent repeated the kaon test without knowing the result, and noticed that other particles are simulated twice as well.

I also ran a small blind test. A random generator hid 13 changes in 12 pairs of samples. The agent found all 13 and made no false claim. A program that knew what to look for found 11. Twelve pairs are too few to say which is better. The best test is yours: hide something in a sample.

## How I check the results

- Each test gets its rule before its result. Some rules were amended later, and every change is marked. Tests that failed stay in the repository. The table itself and my first looks had no rule.
- A second program gives the same table from the same sums. A third one read 7.6 million events from other files, and all eleven differences are statistically compatible.
- My model of the fault is proved in Lean 4 and agrees with real CMSSW in 360 of 360 cases.
- With the older programs my method gives +1.99 ± 0.26% for gluon minus light-quark jets. The number in use is +1.85%.

**What I cannot show yet.** I used one year of simulation and one tune per program. An error in the detector simulation that both programs share would not show up. CMS files of 2018 give a larger gluon number than mine. They look closer to Herwig++ than to Herwig 7, and I would like to ask you which one it is.

## Plan

| Weeks | Planned work | If it does not work |
|---|---|---|
| 1 to 3 | Your blind test. A first table on samples you choose. Check of the Run 3 Herwig samples | No access yet: public samples, and my own events in current releases |
| 3 to 8 | The full table, with a direct test of each large part. With you: how a cause becomes an uncertainty | Samples too small: fewer steps in momentum |
| 8 to 12 | We decide in week 8 what comes next. My suggestion is the amount of kaons in CMS open data | Tracking not under control by week 10: published rates only |
| 12 to 13 | Comparison with your flavour response from data. Short note and handover | |

The first eight weeks are useful even if the rest fails.

## Expected contributions

The main contribution is an explanation for an uncertainty that is so far only a difference between two programs. The second is a tested package that makes the same table for any new pair of samples. The project succeeds if the causes are right, even if no uncertainty gets smaller. It continues work of your group. A. Pirttikoski's thesis (2021) wanted its study of b-hadron rates repeated with Herwig 7, and your pfnano note "needs a second generator".

## About me

I am an MSc student in mathematics at Aalto. My courses include Monte Carlo particle transport, computational physics, numerical methods, finite elements and parallel programming. I work in Linux with C++ and Python, also on supercomputers. In this project I set the question, the rules of evidence and the limits. AI agents wrote most of the code and did most of the searching, under my direction.

What I want to learn from you is physics judgement: when you call an effect real, and when you do not. Once a week I would like to explain one row of the table to you, without the AI.

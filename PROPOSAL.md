# Why do simulations disagree about jet energy?

Project proposal for HIP-2027-063, Agentic AI: jet physics at the LHC

Ijtihed Kilani, MSc Mathematics, Aalto University

Code and data: https://github.com/Ijtihed/jet-energy-causes

## Motivation

CMS uses two simulation programs, Pythia and Herwig, to estimate how well it knows the energy of a jet. They do not fully agree, and CMS takes their difference as an uncertainty (arXiv:1607.03663). In one top-mass measurement the b-jet part is the largest single item, 0.19 GeV (arXiv:2302.01967).

The difference tells us how far apart the programs are, but not why. It could come from a bug, a wrong setting, or a particle rate that has not been measured well enough. I want to find these reasons and test them one at a time, with AI agents doing most of the searching.

## What I have so far

I started with the public CMS simulation of 2016 and compared Herwig 7 (tune CH3) with Pythia 8 (tune CP5). The clearest result is in b jets. In multijet events, for transverse momenta of 300 to 500 GeV, the mean response in Herwig is 2.80 ± 0.38% higher than in Pythia, relative to jets opposite a Z boson. The difference of the medians is 1.41 ± 0.31%. The number in use at CMS is −0.49%. It comes from older versions of both programs and a different definition of b jets.

Most of this comes from a fault. Some particles, mainly neutral kaons made more than 2.9 cm from the beam, are simulated twice by Geant4. To test this I generated new Herwig events and simulated them twice without pileup, with one CMSSW setting changed. With the change the effect disappeared. If I subtract its estimated effect from the public samples, −0.21 ± 0.35% is left.

![Figure](figures/fig_three.png)
*b jets in multijet events (a), the test with one setting changed (b), and gluon jets of 100 to 200 GeV (c).*

This kind of double counting is known. CMS developers fixed it in 2022 (pull request 39427), and a change in 2023 brought it back in the settings I tested (40820, open issue 50253). What I add is its effect on the difference between Herwig and Pythia. My own test events still show it in CMSSW 15_0. The next step is to look at Run 3 samples, and I would like to ask you how much of this CMS already knows. The fault also matters for an open question in A. Potrebko's thesis (Riga, 2025), where the b-jet response rises more in Herwig when the b hadron flies further. In my version of that analysis it accounts for 85 ± 6% of this rise.

Gluon jets are different. Between 100 and 200 GeV the programs differ by only +0.12 ± 0.21%, but that is because larger effects cancel. In a fit, with charged pions as the reference, neutral kaons contribute −0.50% and neutrons and hyperons +0.51%. CMS files of 2018 give a larger total and do not say which Herwig they used, so I would like to ask you about that too. I also repeated the DELPHI selection of gluon jets at LEP in simulation. There the CMS Herwig settings of 2016 make 1.41 ± 0.05 times as many charged kaons as measured. With one line changed it is 1.09 ± 0.04.

I tested the effects of kaons and neutrons directly. I replaced the particles with charged pions in new simulated events and ran the detector simulation again. In gluon jets the response changed by 0.88 ± 0.09 times the predicted amount for kaons, and 1.01 ± 0.07 times for neutrons and hyperons. In light-quark jets I got 1.04 ± 0.11 and 0.86 ± 0.14. This tests how the simulated detector responds to these particles. How many of them there are is a question for data.

## What I want to do

I want to turn this into a table of causes that CMS can use. For each type of jet it would say what makes the programs differ, by how much, and how we know.

The first step is to check the Run 3 Herwig samples for the double simulation. The second is the full table, where every large effect is tested by changing only that one thing.

The third step is a measurement. Kaons in gluon jets keep the programs half a percent apart, and LEP cannot settle this, because both programs can come close to the LEP data and still disagree at the LHC. I would like to measure the amount of kaons in CMS open data. I rehearsed this in simulation and expect an error of about 17%, with tracking errors that I had to assume. That would be a first test of whether settings that fit LEP also work at the LHC. Choosing between today's programs would be the step after that.

Once a cause is known it can often be measured, and then the uncertainty does not have to be the whole difference. ATLAS explained its own difference by baryons, and its flavour uncertainty "was reduced to a negligible level" (arXiv:2407.15627). This is where the project could lead.

## How I use AI agents

The agents read code, version histories and data, and suggest causes. A cause only counts once a new simulation or a measurement confirms it. For example, one agent read the history of Herwig and found the two settings behind the extra kaons, and new simulations showed which one mattered.

To see how far I can trust this, I let a random generator hide 13 changes in 12 pairs of samples. The agent found all 13 and made no false claim. A program that knew the list of possible changes found 11. Twelve pairs are too few to rank them, so next I would like you to hide something in a sample yourself.

For most tests I fixed what counts as a success before looking at the result, and every test is in the repository with its outcome. A second program, written separately, gives the same table from the same stored sums. My model of the fault is proved in Lean 4 and matches real CMSSW in all 360 cases I tried. With the older programs my method gives +1.99 ± 0.26% for gluon minus light-quark jets, where CMS uses +1.85%.

## Plan

| Weeks | Planned work |
|---|---|
| 1 to 3 | You hide something in a sample and I look for it. First table on samples you choose. Check of the Run 3 Herwig samples. |
| 3 to 8 | Full table of causes, with a direct test of each large effect. |
| 8 to 12 | Feasibility study and, if it works, a first kaon measurement in CMS open data. We decide together in week 8. |
| 12 to 13 | Comparison with your flavour response from data. Short note and handover. |

If access to CMS samples takes time, I start with public ones. If the tracking errors are too large in week 10, I use published kaon rates. The first eight weeks are useful either way.

The project also continues work in your group. A. Pirttikoski's thesis (2021) wanted its study of b-hadron rates repeated with Herwig 7, and your pfnano note "needs a second generator".

## Limits

This is public CMS data. More could be known inside CMS, but I wanted to follow the instructions by showing results in existing work.

## About me

I am an MSc student in mathematics at Aalto. I have taken courses in Monte Carlo particle transport, computational physics, numerical methods, finite elements and parallel programming, and I work in Linux with C++ and Python, also on supercomputers. In this project I set the question and the rules, and AI agents wrote most of the code under my direction.

What I would most like to learn from you is when to call an effect real. Once a week I would like to explain one row of the table to you without the AI.

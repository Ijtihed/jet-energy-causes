# Why do simulations disagree about jet energy?

Project proposal for HIP-2027-063, Agentic AI: jet physics at the LHC

Ijtihed Kilani, MSc Mathematics, Aalto University

Code and data: https://github.com/Ijtihed/jet-energy-causes

## Motivation

CMS uses two simulation programs, Pythia and Herwig, to estimate how well it knows the energy of a jet. They do not fully agree, and CMS takes the difference between them as an uncertainty (arXiv:1607.03663). In one top-mass measurement the b-jet part is the largest single item, 0.19 GeV (arXiv:2302.01967).

The difference tells us how far apart the programs are, but not why. It could come from a bug, a wrong setting, or a particle rate that has not been measured well enough. I want to find these reasons and test them one at a time, with AI agents doing most of the searching.

## What I have so far

I started with the public CMS simulation of 2016 and compared Herwig 7 with Pythia 8. The clearest result is in b jets. Between 300 and 500 GeV the response in Herwig is 2.80 ± 0.38% higher than in Pythia. The number in use at CMS, which comes from older versions of both programs, is −0.49%.

Most of this comes from a fault. Some particles, mainly neutral kaons made more than 2.9 cm from the beam, go through the detector simulation twice. When I simulated the same events again with one CMSSW setting changed, the effect disappeared. If I take its estimated effect out of the public samples, −0.21 ± 0.35% is left.

![Figure](figures/fig_three.png)
*b jets in multijet events (a), the same events simulated with one setting off and on (b), and gluon jets of 100 to 200 GeV split into parts (c).*

CMS developers fixed this kind of double counting in 2022 (pull request 39427), but a change in 2023 brought it back in the settings I tested (40820, open issue 50253). My own test events still show it in CMSSW 15_0. I could not check a Run 3 sample, so the first thing I would like to ask you is how much of this CMS already knows. The fault also matters for an open question in A. Potrebko's thesis (Riga, 2025), where the b-jet response rises more in Herwig when the b hadron flies further. In my version of that analysis it accounts for 85 ± 6% of this rise.

Gluon jets are different. Between 100 and 200 GeV the programs differ by only +0.12 ± 0.21%, but that is because larger effects cancel. Herwig has more neutral kaons, which lowers its response by about half a percent, and fewer neutrons and hyperons, which raises it by about the same. I also found that the CMS Herwig settings of 2016 make 1.41 ± 0.05 times as many charged kaons in gluon jets as LEP measured, and that one line causes it.

These effects come from a fit, so I tested the two largest ones directly. I replaced the particles with charged pions in new simulated events and ran the detector simulation again. In gluon jets the response changed by 0.88 ± 0.09 times the predicted amount for kaons, and 1.01 ± 0.07 times for neutrons and hyperons. In light-quark jets I got 1.04 ± 0.11 and 0.86 ± 0.14.

## What I want to do

I want to turn this into a table of causes that CMS can use. For each type of jet it would say what makes the programs differ, by how much, and how we know.

The first step is to check the Run 3 Herwig samples for the double simulation. The second is the full table, where every large effect is tested by changing only that one thing.

The third step is harder. Kaons in gluon jets keep the programs half a percent apart, and LEP cannot settle this, because both programs can come close to the LEP data and still disagree at the LHC. I would like to measure the amount of kaons in CMS open data. I rehearsed this in simulation and expect an error of about 17%, with tracking errors that I had to assume. That would be a first test of whether settings that fit LEP also work at the LHC. It is not enough to choose between today's programs.

Once a cause is known it can often be measured, and then the uncertainty does not have to be the whole difference. ATLAS explained its own difference by baryons, and its flavour uncertainty "was reduced to a negligible level" (arXiv:2407.15627). I cannot promise that here, but it is where this could lead.

## How I use AI agents

The agents read code, version histories and data, and suggest causes. A cause only counts once a new simulation or a measurement confirms it. For example, one agent went through the history of Herwig and found the two settings behind the extra kaons, and new simulations then showed which one mattered.

To see how far I can trust this, I let a random generator hide 13 changes in 12 pairs of samples. The agent found all 13 and made no false claim. This was a small test, so I would like you to hide something in a sample yourself.

For most tests I fixed what counts as a success before looking at the result, and the tests that failed are in the repository too. A second program gives the same table. My model of the fault is proved in Lean 4 and matches real CMSSW in all 360 cases I tried. With the older programs my method gives +1.99 ± 0.26% for gluon minus light-quark jets, where CMS uses +1.85%.

## Plan

| Weeks | Planned work |
|---|---|
| 1 to 3 | You hide something in a sample and I look for it. First table on samples you choose. Check of the Run 3 Herwig samples. |
| 3 to 8 | Full table of causes, with a direct test of each large effect. |
| 8 to 12 | Kaons in CMS open data. We decide together in week 8 if this is the right next step. |
| 12 to 13 | Comparison with your flavour response from data. Short note and handover. |

If access to CMS samples takes time, I can do the first weeks with public ones. If the tracking errors are still too large in week 10, I will use published kaon rates instead. The first eight weeks are useful either way.

The project also continues work in your group. A. Pirttikoski's thesis (2021) wanted its study of b-hadron rates repeated with Herwig 7, and your pfnano note "needs a second generator".

## Limits

This is public CMS data. More could be known inside CMS, but I wanted to follow the instructions by showing results in existing work.

## About me

I am an MSc student in mathematics at Aalto. I have taken courses in Monte Carlo particle transport, computational physics, numerical methods, finite elements and parallel programming, and I work in Linux with C++ and Python, also on supercomputers. In this project I set the question and the rules, and AI agents wrote most of the code under my direction.

What I would most like to learn from you is when to call an effect real. Once a week I would like to explain one row of the table to you without the AI.

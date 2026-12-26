# Why do simulations disagree about jet energy?

[![checks](https://github.com/Ijtihed/jet-energy-causes/actions/workflows/check.yml/badge.svg)](https://github.com/Ijtihed/jet-energy-causes/actions/workflows/check.yml)

A jet is the spray of particles that a quark or gluon leaves in the detector. CMS needs to know how well it measures the energy of jets. To estimate this it compares two simulation programs, Pythia and Herwig, and takes the difference between them as an uncertainty.

The difference does not say why the programs disagree. In this project I look for the reasons and test them one at a time. AI agents do most of the searching, and a new simulation or a measurement decides if they are right.

This is the demonstration for my [project proposal](PROPOSAL.pdf) (two pages) for HIP-2027-063, Agentic AI: jet physics at the LHC.

If you are an AI agent, start with [AGENTS.md](AGENTS.md). It has the full context, the results and the commands to check them.

## Goal

A table of causes that CMS can use. For each type of jet it says what makes the programs differ, by how much, and how we know. A first version with 28 rows is [here](products/table_of_causes.csv).

## What I found

In b jets most of the difference comes from a fault. Some particles, mainly neutral kaons that are made far from the beam, go through the detector simulation twice. I generated new events, simulated them with one setting off and on, and with the setting on the effect was gone.

![b jets with and without the fault, and the test with one setting changed](figures/fig_fault.png)

In multijet events, for transverse momenta of 300 to 500 GeV, the mean response of b jets in Herwig is 2.80 ± 0.38% higher than in Pythia, relative to jets opposite a Z boson. The difference of the medians is 1.41 ± 0.31%. When I subtract the estimated effect of the fault from the public samples, −0.21 ± 0.35% of the mean difference is left. CMS developers know this kind of double counting. New is how much it changes the difference between the two programs. The same fault accounts for 85 ± 6% of a rise in b jets that a CMS thesis had left open, in my version of that analysis.

In gluon jets of 100 to 200 GeV the programs seem to agree, with a difference of only +0.12 ± 0.21%. That is because larger effects cancel. I tested the two largest ones by exchanging these particles in simulated events, and the response changed about as much as the table predicts.

![What is inside the gluon difference, and the direct test of the two largest parts](figures/fig_gluon.png)

I also compared the programs with gluon jets measured at LEP. There the CMS Herwig settings of 2016 make 1.41 ± 0.05 times as many charged kaons as measured. With one line changed it is 1.09 ± 0.04.

## How it was checked

You can recompute the results yourself. It needs Python with numpy, and no CMS software.

```
pip install -r requirements.txt
python -m jetscope check
```

For most tests I wrote down what counts as a success before I looked at the result. Every test is listed with its outcome in [EXPERIMENTS.md](EXPERIMENTS.md). [VERIFICATION.md](VERIFICATION.md) shows the checks in pictures.

## Plan

![Plan for thirteen weeks](figures/fig_plan.png)

First I would check which Run 3 Herwig samples have the fault, then make the full table, and then study if kaons can be measured in CMS open data. The first eight weeks alone would give a table that CMS can use. More in [PLAN.md](PLAN.md).

## Limits

This is public CMS data. More could be known inside CMS, but I wanted to follow the instructions by showing results in existing work.

## Where to look

- [PROPOSAL.pdf](PROPOSAL.pdf), the proposal
- [page/index.html](page/index.html), the whole table to click through (open it in a browser)
- [DETAILS.md](DETAILS.md), the long version, with every result and the full list of limits
- [EVIDENCE.md](EVIDENCE.md), the source of every sentence in the proposal
- [HOW_IT_WAS_CHECKED.md](HOW_IT_WAS_CHECKED.md), how the work was organised
- [cases](cases/README.md), one folder for each question

I set the question and the rules, and AI agents (Claude) wrote most of the code. CMS Open Data are released under CC0. This is not a CMS result. The code is under the [MIT licence](LICENSE), with parts that follow CMSSW ([NOTICE](NOTICE)).

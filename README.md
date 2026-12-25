# Why do simulations disagree about jet energy?

[![checks](https://github.com/Ijtihed/jet-energy-causes/actions/workflows/check.yml/badge.svg)](https://github.com/Ijtihed/jet-energy-causes/actions/workflows/check.yml)

When a quark or a gluon leaves a collision at the LHC, it turns into a spray of particles called a jet. The CMS experiment has to know how much of a jet's energy its detector measures. To see how well it knows this, CMS compares two simulation programs, Pythia and Herwig, and takes their difference as an uncertainty.

A difference says how far apart two programs are. It does not say why. **This project finds the reasons one by one, and tests each of them.** AI agents search. A new simulation or a measurement decides.

It is the demonstration for a [two-page project proposal](PROPOSAL.pdf) (HIP-2027-063, Agentic AI: jet physics at the LHC).

## The goal
**A table of causes that CMS can use.** For each type of jet it says what makes the programs differ, by how much, and which test shows it. Then a fault can be repaired, a wrong setting corrected, and an unknown particle rate measured.

## What is new here
1. **A simulation fault, found and confirmed.** In the public Herwig samples I tested, neutral kaons and a few other particles go through the detector simulation twice. I simulated the same events again with one setting changed, and the effect was gone. CMS had repaired this kind of double counting in 2022, and a change in 2023 opened it again. New is that it hits Herwig samples, and what it does to jet energy. ([case 2](cases/2_kaon/RESULT_C1B.md))
2. **Most of an open rise accounted for.** A CMS thesis saw a rise in b jets and left the reason open. In my version of that analysis the fault accounts for 85 ± 6% of it. ([case 15](cases/15_thesis_question/RESULT.md))
3. **One wrong line.** The CMS Herwig settings of 2016 make 1.41 ± 0.05 times the charged kaons that LEP measured in gluon jets. One line causes it, and with that line corrected the number is 1.09 ± 0.04. ([case 14](cases/14_strange_setting/RESULT.md))
4. **The first version of the table.** 28 rows for b, c, gluon and light-quark jets, with all errors and correlations. Its two largest gluon parts passed a direct test. ([table](products/table_of_causes.csv), [cases 22](cases/22_swap/RESULT.md) and [23](cases/23_swap_quark/RESULT.md))
5. **A way to use AI agents in which no AI has the last word.** Every cause needs a test with a rule that was written first. ([how it was checked](HOW_IT_WAS_CHECKED.md))

![Main figure](figures/fig_three.png)
*a: b jets with (orange) and without (white) the particles that are simulated twice. Circles are top pairs, squares are multijet events. b: the same jets, simulated with one setting off and on. c: what is inside the small gluon difference.*

| Jets | In use at CMS | What I find | What is behind it |
|---|---|---|---|
| **b,** 300 to 500 GeV | −0.49% | +2.80 ± 0.38% | A fault. After its estimated effect is taken out, −0.21 ± 0.35% is left |
| **Gluon,** 100 to 200 GeV | +1.11% | +0.12 ± 0.21% | Larger parts that partly cancel: neutral kaons −0.50 ± 0.08, neutrons and hyperons +0.51 ± 0.10, other content +0.41 ± 0.06 |

Herwig 7 minus Pythia 8, mean jet response in public CMS simulation of 2016, by the [formula of CMS](https://arxiv.org/abs/1607.03663). The numbers in use come from older programs. [Why mine are different](COMPARISONS.md).

## AI agents, look here
You do not have to believe any of this. You can recompute it. Python with numpy is enough, without network, account or CMS software.
```
pip install -r requirements.txt
python -m jetscope check
```
This is what was done, and where you can test it:

| What was done | Result | Test it |
|---|---|---|
| **Rigorous recomputation.** One command recalculates the claims from stored tables, and checks the numbers in the texts and the source of every sentence of the proposal | 474 claims, 438 recalculated, 0 wrong. The other 36 name the file with their result | `python -m jetscope check` |
| **Controlled experiments.** The same events through the CMS detector simulation again, with one thing changed | the fault is gone | [case 2](cases/2_kaon/RESULT_C1B.md) |
| **Direct test of the fit.** One kind of particle exchanged in the same events. 1 is a perfect prediction | neutral kaons 0.88 ± 0.09 and 1.04 ± 0.11, neutrons and hyperons 1.01 ± 0.07 and 0.86 ± 0.14 (gluon jets, quark jets) | `python -m jetscope.swap` |
| **Machine-checked proofs.** 25 theorems in Lean 4 about the fault and the logic of the method. No `sorry`, no added axiom, checked by a second program | all pass | [formal/](formal/README.md) |
| **The proved model against real CMS code** | 360 of 360 cases agree | `python -m jetscope.handover` |
| **A known answer.** The method applied to the older programs | +1.99 ± 0.26%, and CMS uses +1.85% | `python -m jetscope.older` |
| **A second program** for the whole table, no shared code, same sums | the same 280 values | `python verify/second_implementation.py` |
| **Other files, another program,** 7.6 million events | eleven of eleven numbers agree, probability 0.90 | `python verify/from_nanoaod.py` |
| **A blind test.** A random generator hid 13 changes in 12 pairs of samples | the AI agent found 13, a program 11. Too few pairs to rank them | `python benchmark/small_test/marks.py` |
| **Rules before results.** The limits of a test were written down before its result | failed and unclear tests are listed with the others | [all experiments](EXPERIMENTS.md) |
| **Outside criticism.** Another AI assistant read and criticised the work four times. It recalculated both exchange tests from the stored jets and got the same values | every point is listed with what changed | [sections 7 to 9](HOW_IT_WAS_CHECKED.md) |

**What this does not prove.** No physicist outside the project has read it yet. The agents that did the work are all Claude models. The commit times of the rules are my statement, because that history is not public. The table and a few first looks had no rule. Some rules were amended, and each change is marked.

**Now try to break it.** [AGENTS.md](AGENTS.md) says where I would attack, which numbers are put in by hand, and where the AI was wrong. `python try_it/plant.py surprise` hides a fault, or none, in 40,000 public jets. See if you can find it ([try_it/](try_it/README.md)).

## What comes next
![Plan](figures/fig_plan.png)

1. **Clean samples.** Find out which Run 3 Herwig samples have the double simulation.
2. **A full table of causes,** with a direct test of every large part.
3. **A first answer about kaons.** LEP cannot settle the half percent that they make in gluon jets. LHC data may. A rehearsal in simulation [changed my plan](cases/21_kaon_rehearsal/RESULT.md) and showed what works and what does not.

The first eight weeks are useful even if the rest fails. **No uncertainty has become smaller yet.** What it could gain is an estimate: half a percent would become about 0.1% where the particle rate is measured, holds in LHC jets, and the detector responds as simulated. [The plan](PLAN.md) has a realistic version for thirteen weeks and an ambitious one.

## Limits
- Public simulation of 2016, one tune per program, central jets.
- The fault is taken out by calculation. The tests with the same events used other events, without pileup.
- "Other content" is still only a fit.
- An error of the detector simulation that both programs share does not show.
- These are means. With the median the b-jet number is +1.41 ± 0.31%.
- CMS files of 2018 give a larger gluon number than mine. They look closer to Herwig++ than to Herwig 7 ([numbers](COMPARISONS.md)).
- Some of this may be known inside CMS. [The full list](DETAILS.md#limits).

## Where to find what
| Read | For |
|---|---|
| **[PROPOSAL.pdf](PROPOSAL.pdf)** | the proposal, two pages |
| **[The table, to click through](https://ijtihed.github.io/jet-energy-causes/)** (or open `page/index.html`) | every number and its parts |
| [PLAN.md](PLAN.md) | the plan, step by step |
| [VERIFICATION.md](VERIFICATION.md) | the checks in pictures, and [all commands](VERIFICATION.md#run-everything) |
| [EVIDENCE.md](EVIDENCE.md) | every sentence of the proposal with its source |
| [HOW_IT_WAS_CHECKED.md](HOW_IT_WAS_CHECKED.md), [EXPERIMENTS.md](EXPERIMENTS.md) | the process, and every test with its verdict |
| [DETAILS.md](DETAILS.md), [COMPARISONS.md](COMPARISONS.md), [DATA.md](DATA.md) | the long version, old against new programs, all datasets with DOI |
| `cases/` | one folder per question, with rule, result and scripts |
| `jetscope/`, `tests/`, `verify/` | the package, its tests, and the second program. [Use it on your own samples](DETAILS.md#your-own-samples) |
| `tables/`, `products/`, `formal/`, `benchmark/` | stored sums, the finished table, the proofs, the blind tests |

I set the question and the rules of evidence. AI agents (Claude) wrote most of the code and did most of the searching. CMS Open Data are CC0, and this is not a CMS result. Code: [MIT](LICENSE), with parts that follow CMSSW ([NOTICE](NOTICE)).

# Why do simulations disagree about jet energy?

[![checks](https://github.com/Ijtihed/jet-energy-causes/actions/workflows/check.yml/badge.svg)](https://github.com/Ijtihed/jet-energy-causes/actions/workflows/check.yml)

A jet is the spray of particles that a quark or a gluon turns into. CMS takes part of the uncertainty of its energy, the part that depends on the type of quark or gluon, from the difference between two simulation programs. A difference says how far two programs are apart, not why. **This project splits it into contributions that can each be tested.** AI agents look for causes in public CMS data. A new simulation or a measurement decides.

| Read | Time |
|---|---|
| **[The proposal](PROPOSAL.pdf)**, two pages | 5 min |
| **[The table, to click through](https://ijtihed.github.io/jet-energy-causes/)** (or open `page/index.html`) | 2 min |
| **[The plan](PLAN.md)**: the realistic one for thirteen weeks, and the ambitious one | 5 min |
| **[Verification](VERIFICATION.md)**: graphs, proofs, and how to repeat them | 5 min |
| **[Why my number is not the one in use](COMPARISONS.md)**: old and new programs side by side | 3 min |
| **[Evidence](EVIDENCE.md)**: every sentence of the proposal with what stands behind it | to look things up |
| **[For your AI](AGENTS.md)**: what to run, what to attack, where the AI was wrong | 10 min |

## What a first version shows
![Main figure](figures/fig_main.png)

Herwig 7 minus Pythia 8, mean jet response, relative to the jet opposite a Z boson, by the formula of CMS (arXiv:1607.03663). "In use" is Herwig++ 2.3 minus Pythia 6.4.

| Jets | In use | Herwig 7, Pythia 8 | What is inside |
|---|---|---|---|
| **b,** 300 to 500 GeV, multijet events | −0.49% | +2.80 ± 0.38% | **A simulation fault.** Some particles are simulated twice. After its estimated effect is taken out: −0.21 ± 0.35% |
| **b,** 100 to 200 GeV, top pairs | −0.48% | +0.59 ± 0.15% | The same fault, +0.58 ± 0.04%. Under it three parts cancel |
| **Gluon,** 100 to 200 GeV, top pairs | +1.11% | +0.12 ± 0.21% | **Parts cancel:** neutral kaons −0.50 ± 0.08, neutrons and hyperons +0.51 ± 0.10, other content +0.41 ± 0.06, in place of pions. Three small parts make −0.3 |

One number is large because of a fault. In the other, by this decomposition, several parts partly cancel. Neither says how well the jet energy is known.

- **The fault is still in the code.** Neutral kaons and a few other hadrons made more than 2.9 cm from the beam go through the detector simulation twice in Herwig samples. CMS developers repaired such double counting in 2022, a change in 2023 opened it again in the settings I tested, and an issue about it is open. In hand-made events I see it in releases 13_0, 14_0 and 15_0 ([case 2](cases/2_kaon/RESULT_C1C.md)). I have not looked into a Run 3 production sample. New here is that it hits Herwig samples, and what it does to the jet energy.
- **It accounts for most of an open rise.** A CMS thesis found that the response of b jets rises in Herwig 7 with the distance the b hadron flies, and left the reason open. In my version of that analysis the fault makes 85 ± 6% of the rise ([case 15](cases/15_thesis_question/RESULT.md)).
- **One wrong line** in the Herwig settings of 2016 makes 1.4 times the kaons measured at LEP ([case 14](cases/14_strange_setting/RESULT.md)).

## What it could gain
| Cause | Programs apart | Error of the measurement that exists, as jet energy |
|---|---|---|
| b jets: number of b baryons | 0.47% | 0.03%, from Z decays |
| Gluon jets: neutral kaons | 0.50% | 0.07% with the precision of LEP. **LEP does not decide it:** with Herwig corrected both programs agree with LEP, and still differ in jets of 100 to 200 GeV |
| Gluon jets: neutrons and hyperons | 0.51% | 0.09%, if known as well as protons. Neutrons were never measured in jets, as far as I know |

**These are estimates, not reductions.** Half a percent would become about 0.1% where three things hold: the rate is measured, it is the same in LHC jets, and the detector responds as simulated. How far they hold is the research question. For kaons I rehearsed a first measurement in simulation, and the rehearsal [changed the plan twice](cases/21_kaon_rehearsal/RESULT.md): my first idea would have shown nothing, and for hard kaons, which matter most for gluon jets, I have no method yet that passes. ATLAS explained its own difference by baryons, and its flavour uncertainty became negligible (arXiv:2407.15627).

![Plan](figures/fig_plan.png)

The first eight weeks are useful even if the rest fails. [All steps, what could go wrong, and what could come after](PLAN.md).

## Why you can trust it
| Check | Outcome |
|---|---|
| The older programs, against the number in use at CMS | +1.99 ± 0.26% against +1.85% |
| **Other files, another program,** 7.6 million events | eleven of eleven numbers agree, probability 0.90 ([case 20](cases/20_other_files/RESULT.md)) |
| The same events simulated again, one setting changed | the fault is gone |
| **The same events simulated again, one kind of particle exchanged** | gluon jets rich in them: 0.88 ± 0.09 (neutral kaons) and 1.01 ± 0.07 (neutrons and hyperons) of the predicted change. Ordinary quark jets: 1.04 ± 0.11 and 0.86 ± 0.14. All four agree with the table ([case 22](cases/22_swap/RESULT.md), [case 23](cases/23_swap_quark/RESULT.md)) |
| A second program for the table, no shared code, same sums | the same 280 values |
| Model of the faulty code against real CMSSW | 360 of 360 cases, and proved in Lean 4 |
| Everything recomputed from stored tables | 470 claims, 434 recalculated, 0 wrong. 51 tests pass, also in a clean container without network |
| Changes hidden in 12 pairs of real samples by a random generator | an AI agent found 13 of 13, a program 11, one AI reading 6. Too few to rank them |

Tests had a rule before the result. Some rules were amended, each with a note of what was known. The table itself and a few first looks had none, and are marked so. [What failed is listed too](EXPERIMENTS.md).

## Run it
Python with numpy is enough. No network, no CMSSW.
```
pip install -r requirements.txt
python -m jetscope check                 # recomputes the claims, the page and the evidence list, about a minute
python -m jetscope.causes                # the table of causes with all errors
python try_it/plant.py surprise          # hides a fault, or none, in 40,000 public jets. Can your AI find it? See try_it/
```
[All other commands](VERIFICATION.md#run-everything), [how to use your own samples](DETAILS.md#your-own-samples).

## Limits
Public simulation of 2016, one tune per program, central jets. The fault is taken out by calculation in the public samples; the same-events tests used other events, without pileup. "Other content" (+0.41) is still only a fit. These are means; with the median, as in the thesis, the first number is +1.41 ± 0.31%. An error of the calorimeter model that both programs share does not show. LEP gluon jets have 24 GeV. CMS files of 2018 give a larger gluon number than mine. They are closer to Herwig++ than to Herwig 7, how clearly depends on the error I assume for them ([numbers](COMPARISONS.md)). Only the group can say which one it is. No physicist outside the project has looked at it yet. Some of it may be known inside CMS. [The full list](DETAILS.md#limits).

## What is where
| | |
|---|---|
| `jetscope/`, `verify/`, `tests/` | the programs, a second program, the tests |
| `cases/` | one folder per question, with rule, result and scripts |
| `tables/`, `products/` | sums over events, and the finished table with its covariance |
| `formal/` | the proofs in Lean 4 |
| `benchmark/`, `try_it/` | the blind tests of the AI, and one for you |
| [DETAILS.md](DETAILS.md), [COMPARISONS.md](COMPARISONS.md), [EXPERIMENTS.md](EXPERIMENTS.md), [HOW_IT_WAS_CHECKED.md](HOW_IT_WAS_CHECKED.md), [DATA.md](DATA.md) | the long version, old against new programs, all tests, the process of checking, all datasets with DOI |

I set the question and the rules of evidence. AI agents (Claude) wrote most of the code and did most of the searching. CMS Open Data are CC0; this is not a CMS result. Code: [MIT](LICENSE), with parts that follow CMSSW ([NOTICE](NOTICE)).

# Verification in pictures

Each picture answers one question, and each can be drawn again from the stored tables: `python figures/fig_checks.py`, and `python figures/fig_front.py` for the pictures of the front page and the plan. How the work was organised, with rules before results and all failures, is in [HOW_IT_WAS_CHECKED.md](HOW_IT_WAS_CHECKED.md). The proof behind each sentence of the proposal is in [EVIDENCE.md](EVIDENCE.md).

## Is the method right?
![Four tests of the method](figures/fig_method.png)

| | Question | Answer | Do it yourself |
|---|---|---|---|
| a | Does it give a number that is already known? | Yes. With the two older programs it gives +1.99 ± 0.26% where +1.85% is in use at CMS. The second step in momentum has a large error | `python -m jetscope.older` |
| b | Does it agree with somebody else's work? | Mostly. 24 of 28 numbers lie within 2 errors of the curves in a CMS thesis (A. Potrebko, Riga 2025), three more within 2.4. One is 4 errors off and not understood: light-quark jets of 50 to 100 GeV in multijet events | [case 19](cases/19_table_of_causes/RESULT.md) |
| c | Are the error bars honest? | Yes. One program against itself has to give zero. Over 240 random splits and 1680 numbers, value divided by error scatters with width 1.00 | `python verify/calibration.py` |
| d | Is there a mistake in the program? | A second program, written from the definitions without shared code, gives the same 280 values. Both start from the same stored sums. The step before the sums is checked below | `python verify/second_implementation.py` |

## Is there a mistake before the sums?
![Eleven numbers from other files](figures/fig_files.png)

A new program read 7.6 million events from files in another CMS format, NanoAOD. It shares no code with the first one, and nearly all events are new. Eleven numbers were chosen before any response was read. All eleven agree: chi-square 5.5, probability 0.90, largest difference 1.2 errors. With so many events the gluon number at 100 to 200 GeV becomes +0.33 ± 0.14%, where the table has +0.12 ± 0.21 and CMS uses +1.11. This checks the totals. The parts (kaons, neutrons) need the particles inside the jet, which these files do not have. `python verify/from_nanoaod.py`, [case 20](cases/20_other_files/RESULT.md)

## Are the causes right?
![Four tests of the causes](figures/fig_causes.png)

| | Question | Answer | Do it yourself |
|---|---|---|---|
| a | Is the double simulation real? | Yes. The same events were simulated twice, with one CMSSW setting changed. The effect is gone. Each point is a group of jets | [case 2](cases/2_kaon/RESULT_C1B.md) |
| b | Do I understand the code that does it? | A model of it, with a proof, agrees with real CMSSW in all 360 cases: 40 hand-made decays in nine versions. The last four rows are releases of Run 3 | `python -m jetscope.handover` |
| c | Is something missing in the table? | In all 28 rows together the unexplained part is compatible with zero (probability 0.84). In a single row a cause of 0.2 to 0.7% could still hide | `python -m jetscope.causes` |
| d | Can AI find a cause that it was not told about? | In a small test with a random generator, yes: 13 of 13 hidden changes. Too few to say that the agent is better than a program | `python benchmark/small_test/marks.py` |

## Are the parts right?
![Particles exchanged in the same events](figures/fig_swap.png)

The parts of the table come from a fit: jets with more kaons have a lower response. A fit shows what goes together, not what causes what. So the same events went through the CMS detector simulation three times: unchanged, with neutral kaons handed over as charged pions, and with neutrons and hyperons handed over as charged pions. First 480 events with gluon jets rich in these particles, then 480 events with quark jets (u, d, s) that were not chosen by content. Each rule was written before its events existed.

| Measured change over predicted change | Neutral kaons | Neutrons and hyperons | Verdict by the rule |
|---|---|---|---|
| Gluon jets, chosen for a large share | 0.88 ± 0.09 | 1.01 ± 0.07 | both confirmed |
| Quark jets, not chosen by content | 1.04 ± 0.11 | 0.86 ± 0.14 | both confirmed |
| Both together, calculated afterwards | 0.94 ± 0.07 | 0.98 ± 0.07 | no rule |
| Gluon jets, line that need not go through zero | 0.79 ± 0.13 | 0.88 ± 0.10 | no rule |
| Quark jets, line that need not go through zero | 1.08 ± 0.14 | 0.81 ± 0.16 | no rule |
| Gluon jets, weighted back to ordinary ones | 0.85 ± 0.10 | 1.03 ± 0.08 | no rule |

1 means that the table is right, 0 that the fit has nothing to do with these particles. Agreement is not accuracy: a second question, whether the 95% interval lies within 25% of 1, is not met by the quark jets alone (0.81 to 1.27 and 0.59 to 1.15). Where the exchanged particles carry less than 1% of the jet, nothing should change. Measured: +0.53 ± 0.93% and +1.34 ± 0.83% in gluon jets, −1.74 ± 0.88% and −0.27 ± 0.73% in quark jets. Nearly all of the information comes from jets with a share above 15%, also in ordinary jets. The plain average over all quark jets, where every jet counts the same, agrees too: measured minus predicted −0.21 ± 0.56% and +0.17 ± 0.57%.

Not tested: other content (+0.41% in the gluon row), b and c jets, Herwig jets, pileup, and whether Geant4 itself treats these particles as nature does. `python -m jetscope.swap`, [case 22](cases/22_swap/RESULT.md), [case 23](cases/23_swap_quark/RESULT.md)

## What is proved
25 theorems in Lean 4 with Mathlib. The computer checks every step, none is left open (no `sorry`), and no axiom was added. A second checker, `leanchecker`, went through the compiled proofs again.

| Theorem | In words | What follows for the work |
|---|---|---|
| [`fault_or_hidden`](formal/JetFormal/Decide.lean) | From tables alone, a fault of the detector and a property that nobody wrote down can never be told apart | No result counts because a program or an AI says so. Something new has to be simulated or measured |
| [`same_events_decide`](formal/JetFormal/Decide.lean) | If the same events are simulated twice with one setting changed, and the means differ, the setting did it | This is the test in picture a |
| [`part_arbitrary`](formal/JetFormal/Split.lean) | "Kaons make −0.5%" has no meaning on its own. It can be given any value without changing a prediction | Each part is named with the particles it replaces. My first version had this wrong |
| [`Tree.given_eq`](formal/JetFormal/HandOver.lean) | Exactly which particles arrive twice, and how much momentum they bring, for decays of any size | Why more than kaons are affected, and why the repair has no side effect in the model |
| [`jackknife_eq`](formal/JetFormal/Errors.lean) | The error formula is the textbook one for means | For everything else there is picture c of the method |

The proofs say nothing about real detectors. They are about logic and about a model of one piece of code. What ties the model to CMSSW is picture b. [All theorems, their assumptions and what they do not show](formal/README.md), [output of the build](formal/BUILD.txt).

## Run everything
```
pip install -r requirements.txt
python -m jetscope check                 # numbers, page, texts, evidence list
python -m unittest discover tests
python verify/second_implementation.py
python verify/calibration.py
python -m jetscope.handover
python benchmark/small_test/marks.py
python verify/from_nanoaod.py            # other files, another program
python -m jetscope.kaons                 # the rehearsal for weeks 8 to 12
python -m jetscope.comparisons           # old and new programs, and how much hangs on the assumed error
python -m jetscope.swap                  # particles exchanged in the same events
cd formal && lake exe cache get && lake build JetFormal JetFormal.Axioms
```
[.github/workflows/check.yml](.github/workflows/check.yml) runs the same on every change.

In a clean container. All commands except the Lean build also ran in the official image `python:3.13-slim` (Debian 13, sha256 493c6c74), with numpy 2.5.5, no network, and nothing of my computer visible. All passed ([output](verify/clean_container.txt)). With Docker or Podman:
```
docker run --rm -v "$PWD":/repo:ro python:3.13-slim sh -c "cp -r /repo /tmp/r && cd /tmp/r && pip install -q -r requirements.txt && python -m jetscope check && python -m unittest discover tests"
```

## What these checks cannot show
- The step from the public files to the stored sums has a second program for the totals and for the kaon result, not for the other parts. Two parts, neutral kaons, and neutrons with hyperons, have a direct test. Other content has none.
- Both programs use the same model of the calorimeter. An error in it does not show here.
- No physicist outside the project has looked at it. All AI agents are Claude models started from one account.

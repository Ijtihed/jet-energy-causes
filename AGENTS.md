# AI agents, look here

This file has the full context. [README.md](README.md) is the short version for people.

The project compares two simulation programs, Herwig 7 and Pythia 8, in public CMS simulation of 2016. CMS takes their difference in jet response (measured over true momentum) as an uncertainty. The project splits this difference into causes and tests the causes one at a time. The numbers can be recomputed from the stored event sums in this folder. The assumptions and the physics are yours to judge, and [section 7 of the review log](REVIEW_LOG.md) says where to start.

## What was done
| What | Result | Test it |
|---|---|---|
| Rigorous recomputation. One command recalculates the claims from stored tables and checks the numbers in the texts and the source of every sentence of the proposal | of 474 registered claims 438 are recomputed and match their recorded values. The other 36 link to the file with their result | `python -m jetscope check` |
| Controlled experiment. The same events through the CMS detector simulation again, with one setting changed | the double simulation is gone, and its effect with it | [case 2](cases/2_kaon/RESULT_C1B.md) |
| Direct test of the fit. One kind of particle exchanged in the same events, rule written first. 1 is a perfect prediction | gluon jets: neutral kaons 0.88 ± 0.09, neutrons and hyperons 1.01 ± 0.07. Quark jets: 1.04 ± 0.11 and 0.86 ± 0.14 | `python -m jetscope.swap`, cases [22](cases/22_swap/RESULT.md) and [23](cases/23_swap_quark/RESULT.md) |
| Machine-checked proofs. 25 theorems in Lean 4 about the fault and the logic of the method, no `sorry`, no added axiom, checked again by a second program | all pass | [formal/](formal/README.md) |
| The proved model against real CMSSW | 360 of 360 cases agree | `python -m jetscope.handover` |
| A known answer. The same method on the older programs | +1.99 ± 0.26%, where CMS uses +1.85% | `python -m jetscope.older` |
| A second program for the whole table, no shared code, same stored sums | the same 280 values | `python verify/second_implementation.py` |
| Other files and another program, 7.6 million events | eleven of eleven numbers agree, probability 0.90 | `python verify/from_nanoaod.py` |
| Blind test. A random generator hid 13 changes in 12 pairs of samples | the agent found all 13 with no false claim, a program that knew the list found 11 | `python benchmark/small_test/marks.py` |
| Rules before results. For most tests the limits were committed before the result was read | every test is listed with its verdict | [EXPERIMENTS.md](EXPERIMENTS.md) |
| Outside review. Another AI assistant read the work five times and recalculated both exchange tests from the stored jets | it got the same values, and its points were worked in | [review log](REVIEW_LOG.md) |

## What is new
1. The public Herwig samples I tested simulate neutral kaons and a few other particles twice. The kind of problem is known: CMS repaired it in 2022 and a change in 2023 opened it again. New is that it hits these Herwig samples, and how much it changes the jet response ([case 2](cases/2_kaon/RESULT_C1B.md)).
2. The fault accounts for 85 ± 6% of a rise in b jets that a CMS thesis left open, in my version of that analysis ([case 15](cases/15_thesis_question/RESULT.md)).
3. One line in the CMS Herwig settings of 2016 makes 1.41 ± 0.05 times the charged kaons that LEP measured in gluon jets. With the line corrected it is 1.09 ± 0.04 ([case 14](cases/14_strange_setting/RESULT.md)).
4. A table of causes with 28 rows, all errors and correlations ([products](products/table_of_causes.csv)).

## Scope
Public CMS simulation of 2016, Herwig 7 (CH3) and Pythia 8 (CP5), central jets, mean response as in the CMS formula. Medians, limits and the parts that still rest on a fit are in [DETAILS.md](DETAILS.md#limits). All agents were Claude models. Corrections made along the way are in the [review log](REVIEW_LOG.md).

Everything needed for the checks below is in this folder. No network, no CMSSW and no account. Python with numpy is enough for 1 to 8.

## Check it in ten minutes
1. `python -m jetscope check` recomputes the claims in `claims.json` from `tables/`, compares the page and the CSV files, looks up every number of the form "a ± b" in the texts with its sign, and checks the evidence list of the proposal (`evidence.json`): each quote is in `PROPOSAL.md`, no sentence is left out, each number equals its claim. It ends with exit status 1 if anything is off.
2. `python verify/second_implementation.py` calculates the table of causes again. It shares no code with `jetscope/causes.py`. Both start from the same sums.
3. `python -m unittest discover tests` uses made-up jets with known answers and planted faults.
4. `python verify/calibration.py` compares each program with itself. Every part must be zero within its error.
5. `python -m jetscope.handover` compares the model of the CMSSW loops with a line-by-line transcription and with outcomes of real CMSSW.
6. `python benchmark/small_test/marks.py` gives the marks of the small blind test again, from the stored answers and the truth.
7. `python verify/from_nanoaod.py` compares eleven numbers with the same from other files (NanoAOD), read by a program that shares no code with `jetscope`. `python verify/from_nanoaod.py read OUT 68047 3000000` reads them again from the network.
8. `python -m jetscope.kaons`, `python -m jetscope.comparisons` and `python -m jetscope.swap` calculate the rehearsal of the kaon measurement, the comparison of old and new programs, and the test with exchanged particles.
9. `cd formal && lake build JetFormal JetFormal.Axioms` checks the proofs (Lean 4 and Mathlib, about 12 GB; the output of the last build is in `formal/BUILD.txt`). [formal/README.md](formal/README.md) says what each theorem means and what it does not show.

Then change something and see that it is noticed. A number in `README.md` or in the page (1), a value in one of the tables (1), a sign in a number of `PROPOSAL.md` (1), a sign in `own()` in `jetscope/causes.py` (1 and 3), one of the trees in `formal/JetFormal/Cases.lean` (9). The text check covers numbers written with "±", and every number of the proposal.

## Are the numbers calculated or put in?
Put in by hand, with their origin:

| Constant | Where | Origin |
|---|---|---|
| numbers in use at CMS | `causes.IN_USE`, `gluons.IN_USE` | public CMS uncertainty files, `cases/9_cms_quantity/PREREG.md` |
| rates of DELPHI | `gluons.DELPHI`, `settings.DELPHI_UDS` | hep-ex/0106063, Table 3, `cases/11_lep_gluon_jets/PREREG.md` |
| kaon rates at the Z | `stored.Z_RATIO` | `cases/4_kaon_rates/RESULT_Z.md` |
| share of b baryons, 8.4 ± 1.1% | `worth.B_BARYONS` | HFLAV, `cases/3_b_baryons/PREREG.md` |
| curves of the thesis | `tables/thesis_curves.json` | vector graphics of its Figure 6.17 |
| numbers in use for the older programs | `older.IN_USE` | the same CMS files, `cases/18_older_programs/PREREG.md` |
| CMS files of 2018 and their assumed error of 0.30 | `comparisons.FILES_2018`, `comparisons.FILES_ERROR` | public JECDatabase, `cases/18_older_programs/PREREG.md`; the error is my choice |
| b jets of Herwig++ | `comparisons.HERWIGPP_B` | `cases/18_older_programs/RESULT.md` |
| kaon rehearsal: assumed tracking errors, number of jets, share of gluons | constants at the top of `kaons.py` | `cases/21_kaon_rehearsal/PREREG.md`; the tracking errors are my choice, fixed before the result |
| systematic errors | `causes.SHARE_ERROR`, `causes.LABEL_ERROR`, `causes.SYSTEMATIC` | my choice, `cases/19_table_of_causes/RESULT.md` |

Everything else is calculated from sums over events in 40 blocks. The sums were made from public files with the programs in [how_tables_were_made](how_tables_were_made/README.md). They need the network and hours, so they are not part of the ten minutes.

## Take the test yourself
`python try_it/plant.py surprise` hides one fault, or none, in public jets. Then follow `try_it/PROMPT.md`. Do not open `plant.py` or `answer.txt` before you have answered. Compare with `python try_it/plant.py answer`.

## What AI agents did, and how each result was checked
| Work | Done by | Checked by |
|---|---|---|
| Search for a property on which the programs respond differently (found the kaons that are simulated twice) | a fixed program, written with Claude | same events with one setting changed (case 2) |
| Repeat of the kaon result | agent that got the question, not the answer (`cases/2_kaon/BLIND_REPEAT.md`). It knew the CMSSW limit of 2.9 cm | 0.96 ± 0.03 against 0.93 ± 0.02 |
| Settings that differ under one label | two agents, each alone (`cases/7_cold_read/`). I knew the answer, and my question mentioned the order of the settings | the program printed its own settings |
| Cause of a real difference, names withheld | one agent (`cases/6_blind_case/`) | public settings file of the sample |
| Repair of the parton list in the Herwig multijet files | one agent | same method on Pythia files damaged on purpose: 0.2% wrong pairs; later the true labels of top pairs (case 17) |
| Why a small rest is left in b jets | one agent, 31 tests, a prediction before each (`cases/12_open_question/`) | I repeated the central numbers (`CHECK.md`), verdict in the case |
| Where the extra kaons come from | one agent read the version history of Herwig (`cases/14_strange_setting/AGENT_REPORT.md`) | new events with one group of settings changed at a time, against LEP. Its own proposal removed a third, a second change removed nearly all |
| Faults planted in pairs of samples | program, one reading, agent (`benchmark/`) | known truth. In the last test ([small_test](benchmark/small_test/RESULT.md)) drawn by a random generator and marked by a program: agent 13 of 13, program 11, one reading 6 |
| Attack on the first version | two agents, one on the physics, one on the software | led to the second version of the table ([review log](REVIEW_LOG.md)) |
| Core of the second implementation | written by the auditing agent from the definitions | same numbers as the first |


## Reading the raw data again
`jetscope/read.py` and `jetscope/collide.py` read public CMS files over the network (needs uproot, awkward and fsspec-xrootd). A full pass over one sample takes from minutes to an hour. `jetscope/table.py` loads what they wrote.

# AI agents, look here

This file has the full context. [README.md](README.md) is the short version for people.

The project compares two simulation programs, Herwig 7 and Pythia 8, in public CMS simulation of 2016. CMS takes their difference in jet response (measured over true momentum) as an uncertainty. The project splits this difference into causes and tests the causes one at a time. You do not have to believe any of it, because you can recompute it.

## What was done
| What | Result | Test it |
|---|---|---|
| Rigorous recomputation. One command recalculates the claims from stored tables and checks the numbers in the texts and the source of every sentence of the proposal | 474 claims, 438 recalculated, 0 wrong. The other 36 name the file with their result | `python -m jetscope check` |
| Controlled experiment. The same events through the CMS detector simulation again, with one setting changed | the double simulation is gone, and its effect with it | [case 2](cases/2_kaon/RESULT_C1B.md) |
| Direct test of the fit. One kind of particle exchanged in the same events, rule written first. 1 is a perfect prediction | gluon jets: neutral kaons 0.88 ± 0.09, neutrons and hyperons 1.01 ± 0.07. Quark jets: 1.04 ± 0.11 and 0.86 ± 0.14 | `python -m jetscope.swap`, cases [22](cases/22_swap/RESULT.md) and [23](cases/23_swap_quark/RESULT.md) |
| Machine-checked proofs. 25 theorems in Lean 4 about the fault and the logic of the method, no `sorry`, no added axiom, checked again by a second program | all pass | [formal/](formal/README.md) |
| The proved model against real CMSSW | 360 of 360 cases agree | `python -m jetscope.handover` |
| A known answer. The same method on the older programs | +1.99 ± 0.26%, where CMS uses +1.85% | `python -m jetscope.older` |
| A second program for the whole table, no shared code, same stored sums | the same 280 values | `python verify/second_implementation.py` |
| Other files and another program, 7.6 million events | eleven of eleven numbers agree, probability 0.90 | `python verify/from_nanoaod.py` |
| Blind test. A random generator hid 13 changes in 12 pairs of samples | the agent found 13, a program 11. Too few pairs to rank them | `python benchmark/small_test/marks.py` |
| Rules before results. For most tests the limits were committed before the result was read | failed and unclear tests are listed with the others | [EXPERIMENTS.md](EXPERIMENTS.md) |
| Outside criticism. Another AI assistant criticised the work four times and recalculated both exchange tests from the stored jets | the same values, and every point is listed with what changed | [sections 7 to 9](HOW_IT_WAS_CHECKED.md) |

## What is new
1. The public Herwig samples I tested simulate neutral kaons and a few other particles twice. CMS repaired this kind of double counting in 2022 and a change in 2023 opened it again. New is that it hits Herwig samples, and what it does to jet energy ([case 2](cases/2_kaon/RESULT_C1B.md)).
2. The fault accounts for 85 ± 6% of a rise in b jets that a CMS thesis left open, in my version of that analysis ([case 15](cases/15_thesis_question/RESULT.md)).
3. One line in the CMS Herwig settings of 2016 makes 1.41 ± 0.05 times the charged kaons that LEP measured in gluon jets. With the line corrected it is 1.09 ± 0.04 ([case 14](cases/14_strange_setting/RESULT.md)).
4. A table of causes with 28 rows, all errors and correlations ([products](products/table_of_causes.csv)).

## What this does not prove
- No physicist outside the project has read it yet, and all agents that did the work are Claude models.
- The commit times of the rules are my statement, because that history is not public. The table and a few first looks had no rule. Some rules were amended, and each change is marked.
- No uncertainty has become smaller yet.
- The size of the fault in the public samples is calculated. The tests with the same events used other events, without pileup.
- "Other content" in the table is only a fit. The numbers are means, and with the median the b-jet number is +1.41 ± 0.31%.
- The full list of limits is in [DETAILS.md](DETAILS.md#limits).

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

**Then break something and see whether it is noticed.** A number in `README.md` or in the page (1), a value in one of the tables (1), a sign in a number of `PROPOSAL.md` (1), a sign in `own()` in `jetscope/causes.py` (1 and 3), one of the trees in `formal/JetFormal/Cases.lean` (9). **What nobody notices:** a number without "±" in any text except the proposal, and a wrong statement about a paper.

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

## Where I would attack
- **The rules.** For each case compare `PREREG*.md` with `RESULT*.md`. Was the rule followed? Was an amendment made after a result was seen? Each amendment says what was known at that time.
- **b jets.** The size of the fault in the public samples is calculated, not simulated. The mechanism was tested in other events. Is the size right for a second copy? Leave out blocks, exchange the samples, change the content terms.
- **Gluon jets.** The cancellation was found by looking. Is the later prediction in jets made from scratch (`cases/10_gluon_jets/PREREG_PURE.md`) a real test of it? How much do the parts change with another zero point (`python -m jetscope.identify`)?
- **The parts.** They come from a fit. Two of them have a direct test in simulated gluon jets ([case 22](cases/22_swap/RESULT.md)) and quark jets ([case 23](cases/23_swap_quark/RESULT.md)). Nearly all of its information comes from jets where these particles carry more than 15% (21% of all gluon jets for kaons); below that it finds 0.30 ± 0.36 for kaons. The line is forced through zero; with a free line both values of the gluon jets drop by about 0.1, those of the quark jets move by less than 0.05. In quark jets without kaons the response moved by two errors where it should not move, and with the slopes of multijet events the kaons give 1.26 ± 0.14. The exchange itself is artificial: charge and energy of the event are not kept. Is that the right test? And what is in "other content"?
- **Kaons in gluon jets.** With one Herwig line corrected both programs agree with LEP, and the kaon part of the gluon row stays (`python -m jetscope.worth`). So LEP does not decide it. Can LHC data? In my rehearsal none of four designs reaches three errors, and for hard kaons the method itself is untested ([case 21](cases/21_kaon_rehearsal/RESULT.md)). Are the assumed tracking errors too large or too small? Would the joint fit of the [plan](PLAN.md) give the truth back?
- **The files of 2018.** They are closer to Herwig++ than to Herwig 7 ([COMPARISONS.md](COMPARISONS.md)). With an assumed error of 1% both fit. All numbers were known before I calculated this. What is the right error of these files?
- **LEP.** How much of the comparison depends on my simplified copy of the DELPHI selection? May a rate from 24 GeV jets be used at 100 to 200 GeV? I do not know, and the project says so.
- **The small AI test.** The agent could compare 13 samples of the same program with each other. How much of its 13 of 13 is left with one pair alone?
- **The weakest claims.** My candidates: the kaon rate in collision data (tracking not corrected, one check missed), what the CMS files of 2018 contain (they do not name their samples), and the 17% expected for the kaon measurement (it rests on assumed errors).

## Take the test yourself
`python try_it/plant.py surprise` hides one fault, or none, in public jets. Then follow `try_it/PROMPT.md`. Do not open `plant.py` or `answer.txt` before you have answered. Compare with `python try_it/plant.py answer`.

## What AI agents did, and how each result was checked
| Work | Done by | Checked by |
|---|---|---|
| Search for a property on which the programs respond differently (found the kaons that are simulated twice) | **a fixed program,** written with Claude | same events with one setting changed (case 2) |
| Repeat of the kaon result | agent that got the question, not the answer (`cases/2_kaon/BLIND_REPEAT.md`). It knew the CMSSW limit of 2.9 cm | 0.96 ± 0.03 against 0.93 ± 0.02 |
| Settings that differ under one label | two agents, each alone (`cases/7_cold_read/`). I knew the answer, and my question mentioned the order of the settings | the program printed its own settings |
| Cause of a real difference, names withheld | one agent (`cases/6_blind_case/`) | public settings file of the sample |
| Repair of the parton list in the Herwig multijet files | one agent | same method on Pythia files damaged on purpose: 0.2% wrong pairs; later the true labels of top pairs (case 17) |
| Why a small rest is left in b jets | one agent, 31 tests, a prediction before each (`cases/12_open_question/`) | main prediction failed; I repeated the central numbers and corrected one of my own (`CHECK.md`) |
| Where the extra kaons come from | one agent read the version history of Herwig (`cases/14_strange_setting/AGENT_REPORT.md`) | new events with one group of settings changed at a time, against LEP. Its own proposal removed a third, a second change removed nearly all |
| Faults planted in pairs of samples | program, one reading, agent (`benchmark/`) | known truth. In the last test ([small_test](benchmark/small_test/RESULT.md)) drawn by a random generator and marked by a program: agent 13 of 13, program 11, one reading 6 |
| Attack on the first version | two agents, one on the physics, one on the software | led to the second version of the table (`HOW_IT_WAS_CHECKED.md`) |
| Core of the second implementation | written by the auditing agent from the definitions | same numbers as the first |

All agents are Claude models started from one account. That is not an independent laboratory.

## Where the AI was wrong
- **It dropped its own caveat.** The output of the rehearsal said that 810,000 quark-rich jets are needed "without the error of the rehearsal". That error was 69%. The proposal, the plan and the result gave the number without the caveat. It also took the distance between the programs from pure jets, not from the real mixtures. A second reading from outside found it ([case 21](cases/21_kaon_rehearsal/RESULT.md)).
- **It left out a number that did not help.** The comparison with CMS did not mention its own multijet value for today's programs (+1.42 ± 0.34), nor that the rule of case 18 had said UNCLEAR. It called a fit "Herwig++ and not Herwig 7" that depends on an assumed error. Same reader ([COMPARISONS.md](COMPARISONS.md)).
- **It planned a measurement that would have shown nothing.** The ratio of kaons in gluon and quark jets was to decide between the programs. Where a tracker finds kaons, both programs give the same ratio. It also expected that the tracking efficiency cancels in the ratio; it does not. And it forgot that 28% of the light quarks from W decays are strange. The rehearsal showed all three ([case 21](cases/21_kaon_rehearsal/RESULT.md)), after a reader from outside had asked for a design.
- It called a fresh folder a clean environment. The checks now ran in a container without network.
- **It let LEP decide a question that LEP cannot decide.** The proposal put the 0.50% of neutral kaons in gluon jets next to "Herwig makes 1.41 times the kaons of LEP" and promised 0.07%. Its own tables say that the 0.50% stays when Herwig is corrected. The second of the two last checks found it.
- It wrote "27 of 28 within 2.3 errors" where the value was 2.32, and a round "24 of 28 within 2" looked less good. Corrected.
- It wrote that the second program would notice a flipped sign in `causes.py`. It did not: it read a stored file. There is a test for it now, and check 1 notices it.
- In an earlier version of the proposal 32 of 95 statements were too strong, unclear or could not be checked. The first of the two last checks found them ([section 6](HOW_IT_WAS_CHECKED.md)).
- It wrote that the kaon fault "is the cause" of the rise in a CMS thesis, although its own test had said "part of it", and left that test out of the text. A reviewing agent found the omission. The follow-up test found the next part (`cases/15_thesis_question/`).
- It took only the kaons out when it wrote "without the fault". Other hadrons are copied as well.
- It wrote "kaons −0.5%" without saying what takes their place. With another zero point the same data give another number, even another sign. Found by an audit, then proved (`formal/`).
- It gave the gluon number an error that was too small (0.14, now 0.21).
- It did not say that its numbers are means. With the median the b-jet number is half as large.
- It claimed that straight lines are good enough and predicted that the test would say so. The test said no, below 100 GeV (`cases/16_curved_response/`).
- It claimed that an agent with tools was needed for the blind case. One reading of the general comparison was enough (`cases/6_blind_case/RESULT_ONE_READING.md`).
- It compared the agent with a weak script and wrote "8 against 0". A reviewing agent objected. A stronger baseline found 7 of 8.
- Its test data gave part of the answer away, twice. The tested agent reported the first case, an audit the second.
- It gave a total and its parts relative to different zero points, and concluded that LEP rates bring the gluon difference close to 0.1%. Two reviewing agents found it (`cases/10_gluon_jets/RESULT_FORMULA.md`).
- It predicted twice that another Herwig setting would change gluon jets against quark jets (`cases/14_strange_setting/`). The second time the first failure already held the reason.
- It predicted that lost tracks explain the rest in b jets. They do not. It also noted a difference in lost tracks from a fifth of the data that all the data do not show.
- It compared top pairs with all W decays in one program with one-lepton top pairs in the other. An agent that looked for the cause of the rest noticed it. Repaired in `cases/8_b_minus_light/`.
- It claimed that particle content explains b jets in top pairs completely. Unlike baryons had been put in one group.
- It expected that Lambda baryons would tell how many neutrons are in a jet. The test failed.
- Its answer key for the blind case was incomplete. The blind agent was right and the key was not.
- An analysis script dropped decayed kaons without a warning. Found because a count did not match.
- Without tools (one-shot), its first guess in the blind case was wrong (55% sure of "another generator").
- Clock times in its notes were wrong. The order of rules and results was taken from the commit history instead.

## Reading the raw data again
`jetscope/read.py` and `jetscope/collide.py` read public CMS files over the network (needs uproot, awkward and fsspec-xrootd). A full pass over one sample takes from minutes to an hour. `jetscope/table.py` loads what they wrote.

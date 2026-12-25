# How this was checked

What was done so that a number here can be trusted, what failed on the way, and what nobody has checked yet. The same in pictures: [VERIFICATION.md](VERIFICATION.md).

## 1. The rule came before the result
For every test the question, the measure and the limits were written down and committed before the result was read. A change of a rule is marked as an amendment and says what was known at that time. Commit times of the working project, 24 and 25 December 2026. That history is not public, so take them as my statement ([full list](cases/README.md)):

| Test | Rule | Result | Verdict by the rule |
|---|---|---|---|
| Are far kaons counted twice in the jet energy? | 24, 12:40 | 24, 12:59 | confirmed |
| The same events simulated again, one setting changed | 24, 15:41, two amendments | 24, 22:22 | **confirmed: it is the software** |
| Does this answer the open question of the CMS thesis? | 24, 16:20, one amendment | 24, 17:35 | **part of it** (kaons only) |
| Number of b baryons | 24, 18:04 | 24, 18:06 | explains part |
| b jets in the CMS formula | 24, 23:15 | 24, 23:26 | the fault makes up to six times the number in use |
| Gluon jets by cause | 24, 23:51 | 25, 00:05 | **my rule failed;** the cancellation was seen by looking |
| The cancellation in gluon jets made from scratch | 25, 00:02 | 25, 00:22 | prediction confirmed |
| Gluon jets at LEP | 25, 00:05, amended 00:07 after a first look (more events) | 25, 00:14 | Herwig settings contradicted, Pythia not |
| Which setting makes the extra kaons? | 25, 00:37, two amendments | 25, 03:24 | one line; **two predictions failed** |
| The other hadrons, and the thesis again | 25, 04:03 | 25, 05:20 | about 85%, rule passed |
| Older programs against the number in use | 25, 07:51, four amendments | 25, 09:28 | positive control **passed**, second comparison **unclear** |
| Are straight lines good enough? | 25, 08:45 | 25, 09:04 | **no:** 5 of 22 rows fail, four of them below 100 GeV |
| Gluon and light-quark jets with true labels (the partons of the hard process, stored correctly in top pairs) | 25, 08:51, one amendment | 25, 09:13 | repaired label confirmed |
| Small AI test | 25, 10:01 | 25, 11:44 | agent usable, one reading **not yet**; **no difference shown** between agent and program |
| The same numbers from other files, with another program | 25, 15:31, one amendment before any response was read | 25, 16:09 | **agrees,** eleven of eleven |
| Particles exchanged in the same events: are two parts of the table real? | 25, 17:03, a note on two particles that were not exchanged 19:27 | 25, 19:31 | **confirmed,** both |
| The same in ordinary quark jets | 25, 19:48 | 25, 22:32 | **confirmed,** both; agreement within 25% **not shown** by these jets alone |
| Can LHC data decide the kaon question? Four designs | 25, 15:31, then 15:47, 15:52 and 15:53, each after the result of the one before | 25, 16:09 | **does not decide,** with none of the four. My plan was changed |

The table of causes itself had no rule. It puts these results together, and its parts are marked "explored" in `claims.json`. An earlier plan had a kaon ratio that I had found by looking. The rehearsal showed that it could not have been measured as planned ([case 21](cases/21_kaon_rehearsal/RESULT.md)). The rules are in the case folders (`PREREG.md`), all verdicts in [EXPERIMENTS.md](EXPERIMENTS.md).

## 2. The arithmetic
| Check | Outcome |
|---|---|
| `python -m jetscope check`: recomputes the claims, compares the page and the CSV files with the tables, and looks up every "a ± b" in the texts | 474 claims, 438 recomputed, 0 wrong. The other 36 name the file with their result |
| The evidence list of the proposal ([EVIDENCE.md](EVIDENCE.md)), part of the same command | every sentence of the proposal has an entry, 17 numbers compared with their claims |
| A second program for the whole table, written from the definitions, no shared code (`verify/second_implementation.py`) | 280 values, largest difference 0.00005%. Same sums as the first program |
| A third program for the step before the sums: other files (NanoAOD), 7.6 million events (`verify/from_nanoaod.py`) | eleven of eleven numbers agree, chi-square 5.5, probability 0.90 |
| Error bars: one program against itself, 240 random splits (`verify/calibration.py`) | value over error scatters with width 0.96 to 1.04, 4.3% beyond two errors (5% expected) |
| The method on the older programs, against the number in use | +1.99 ± 0.26% against +1.85% |
| The medians, against the curves of the thesis | 24 of 28 within 2 errors, three more within 2.4, one 4 errors away (light-quark jets of 50 to 100 GeV in multijet events) |
| Event weights | equal in multijet and Z + jet events; about 0.5% negative in the top pairs of both programs, effect below 0.01% |
| Unit tests with made-up jets and known answers | 51 tests, all pass |
| All of this in a clean container: the official image `python:3.13-slim`, numpy 2.5.5, no network, nothing of my computer visible | all passed ([output](verify/clean_container.txt)). The Lean build was not repeated there |

## 3. The logic, proved in Lean 4
Every proof is checked by the computer, with no open step and no axiom of my own ([what is proved](formal/README.md), [output of the build](formal/BUILD.txt)). A second program of Lean (`leanchecker`) went through the compiled proofs again. The four that matter:
- **Tables alone can never show that a part is a fault.** Simulating the same events again can. This is why no result counts because an AI said so.
- **A single part, such as "kaons −0.5%", has no meaning without the particles it replaces.** The first draft had this wrong.
- **When particles are simulated twice, and by how much,** for decay chains of any size. The model agrees with a transcription of the CMSSW loops on 522,729 decay trees and with real CMSSW in all 360 hand-made cases.
- **The error formula** is the textbook one for means. For the rest there is the test above.

The proofs say nothing about real detectors.

## 4. Two audits by AI agents, and what they changed
Two agents that had not taken part attacked the first version, one the physics, one the software and the AI tests. What they found:

| Found | Changed |
|---|---|
| Mean and median differ by a factor of two for b jets, and no text said which was used | both are in the table |
| The kaon part depends on what replaces the kaons | parts are named by the exchange, neutrals grouped by how badly the detector measures them |
| The error of the gluon number was too small (0.14) | now 0.21, from top pairs with true labels, no repaired label |
| The zero point was calculated from assumed flavour shares | measured in Z + jet events |
| "19 of 22 rows within two errors" is not a test | joint test with all correlations |
| The sentence "8 against 0" for the agent came from a weak opponent | removed; new small test |
| The fault was found by a program, and the text suggested an agent | said openly |
| Withdrawn numbers stood in the claims file as valid | every claim has a status |

## 5. A small test of the AI
Pairs of public samples, Herwig 7 against Pythia 8, which differ by themselves. A random generator hid 13 changes in 9 of 12 pairs. Rules and check sum of the encrypted truth were committed first, a program gave the marks.

| Solver | Changes found, of 13 | False claims | Pairs fully right, of 12 |
|---|---|---|---|
| Program that knows the list of faults | 11 | 1 | 10 |
| AI reads the printouts once | 6 | 0 | 7 |
| **AI agent with tools, not told the list** | **13** | 0 | 12 |

The agent could compare the pairs with each other, which real work would hardly allow, and twelve pairs are too few to show that it beats the program (p = 0.50). [Result, answers and truth](benchmark/small_test/RESULT.md).

## 6. The last two checks of the proposal
Two AI agents that had not taken part, one task each. More checks were possible; two were agreed beforehand.

**1. Every number and statement.** 95 statements of the proposal were held against the tables, the papers, the CMSSW code and public CMS files. 63 were right, 17 too strong, 10 unclear, 5 could not be checked by the agent, none was wrong. What changed:
- "half a percent can become less than 0.1%" became "about 0.1%, if rates measured at LEP hold at the LHC", with the measurements that say something about this
- each part is named together with the particles it replaces
- the proposal names the CMSSW pull requests and the open issue
- it says that newer CMS files give a larger gluon number, and asks why
- "audits" are called audits by AI agents

**2. A critical reader.** The agent was asked to read the proposal as a supervisor would, then to run the repository as a reviewing AI would. All commands passed. It tried to break things, and took the hidden-fault test blind (half right: it saw that all jets were too low, but took a constant shift for a factor). It gave this earlier version 8 of 10 for potential and 6 of 10 each for realism, quality and trust. Its condition: I have to be able to explain the fault and the gluon row without the AI.

| Its strongest objections | What changed |
|---|---|
| The kaon row was not honest. LEP cannot remove the half percent in gluon jets | The proposal says so. New calculation: where the two programs differ at the LHC, and what a measurement needs ([PLAN.md](PLAN.md)) |
| Weeks 8 to 12 were three analyses | one measurement; the others only if time is left |
| An error of the calorimeter model is shared by both programs and does not show | stated under Limits |
| 0.1% is the error of one cause, not of the total | stated, with what is not known about the total |
| Three changes that it made on purpose were not noticed: two in the texts, one by the second program | signs are now compared, the proposal has an evidence list, and the second program is now compared with the first directly |
| Rule and result are sometimes two minutes apart: who wrote the rules? | The AI wrote them, under my standing order that every test has a rule before its result. In the summer I write them ([PLAN.md](PLAN.md)) |

## 7. A reading from outside, and what it changed
After the two checks another AI assistant, which had no part in the project, read my summary of the findings. It did not see the repository or the PDF. It named three weak points. I agreed with all three.

| Weak point | What was done | What came out |
|---|---|---|
| Why is my gluon number so far from the one of CMS? | All comparisons side by side: programs, settings, definitions, labels, samples ([COMPARISONS.md](COMPARISONS.md)) | The CMS files of 2018 are closer to Herwig++ than to Herwig 7. Only the group can confirm it. (My first wording was too strong, see section 8) |
| The kaon measurement had no convincing design | Four designs played through in simulation, with impure samples, tracking errors and the number of events ([case 21](cases/21_kaon_rehearsal/RESULT.md)) | **My plan would have failed.** Weeks 8 to 12 are new, and the harder question moved to the ambitious plan |
| Both programs start from the same sums, and a fresh folder is not a clean computer | Other files read with another program ([case 20](cases/20_other_files/RESULT.md)), and a clean container | Agrees. The gluon number becomes +0.33 ± 0.14% |

I also took over its advice to promise causes that can be tested, not a full replacement of the uncertainty.

## 8. A second reading from outside, and what it changed
The same AI assistant then read the repository, the text of the PDF and the logs of the automatic checks. It did not run the code. It wrote: keep the project, but separate what is estimated from what is shown. It was right in every point that I could check.

| What it found | What I did |
|---|---|
| **"About 810,000 quark-rich jets are needed" left out the 69% error of the method itself.** My own output said so, my text did not | Withdrawn in all texts. I went back to the stored sums: the simulated samples hold only 60 and 111 hard kaons that a tracker finds, so the method was never really tested. The distance between the programs was also too large, 14% in real mixtures and not 18%. The plan now asks for a method that gives the truth back first, and a count of events last ([case 21](cases/21_kaon_rehearsal/RESULT.md)) |
| **The parts of the table come from a fit. The independent checks cover only the totals** | A direct test, with the rule written first: the same events simulated again with neutral kaons, or neutrons and hyperons, handed over as charged pions. The response changes by 0.88 ± 0.09 and 1.01 ± 0.07 times what the table predicts. **Both confirmed.** Other content (+0.41% in the gluon row) was not tested ([case 22](cases/22_swap/RESULT.md)) |
| The comparison with CMS left out my own multijet value and the verdict UNCLEAR, and one chi-square depended on an assumed error | Both are in the table now, with the chi-square for five assumed errors ([COMPARISONS.md](COMPARISONS.md)) |
| The known lifetime of the kaon tests how the loss grows with the distance, not a loss that is the same everywhere | Corrected. A public CMS page on exactly this is cited now |
| Today's programs are only 13 to 16% apart in the amount of kaons, about one error of the planned measurement | Said openly: it tests whether settings that agree with LEP also fit LHC jets, it does not choose between today's programs |
| Published measurements of strange particles in jets were missing (ATLAS, ALICE) | Named in the plan as the first comparison. Not used yet |
| Sentences in the proposal were too strong: "still does it", "shrinks to 0.1%", "gets the error of its measurement", "answers", "can be measured to 17%" | Rewritten. The gain is called an estimate now, and the first goal is an attribution that can be trusted |

## 9. A third reading from outside, and what it changed
The same AI assistant read the repository again. This time it took the stored numbers of the 605 jets, wrote its own calculation and got my values: 0.881 and 1.014, with errors of 0.093 and 0.074 (mine: 0.089 and 0.075). It did not run the detector simulation. Its points were limits and wording, not errors in the numbers.

| What it found | What I did |
|---|---|
| **Over 95% of the information comes from jets rich in the exchanged particles** | Calculated for ordinary gluon jets: 0.85 ± 0.10 and 1.03 ± 0.08. Then a new test in quark jets that were not chosen by content, with its own rule: 1.04 ± 0.11 and 0.86 ± 0.14, **both confirmed** ([case 23](cases/23_swap_quark/RESULT.md)). There, too, the rich jets carry the information |
| The line is forced through zero | With a free line 0.79 ± 0.13 and 0.88 ± 0.10 in gluon jets, 1.08 ± 0.14 and 0.81 ± 0.16 in quark jets. All agree with 1 within 1.7 errors. Reported next to the result |
| The exchange changes more than the kind of particle: energy, charge, tracks, particles outside the jet | Said in the result. It is an artificial change at the entrance of the detector, not a change of nature |
| **Agreement is not the same as accuracy** | Intervals are given. The new test asked beforehand whether agreement within 25% is shown. In quark jets alone it is **not**. Gluon and quark jets together lie within it, calculated afterwards |
| The slopes of the table have errors too | They add 0.01 to 0.02 |
| Nine sentences of the proposal were still too strong or unclear | Rewritten, among them "after its estimated effect is taken out" and "u, d, s together" |
| A test that gives the truth back with a large error must not pass | The rule in the plan now asks that difference and error together stay below 5% ([PLAN.md](PLAN.md)) |

**A fourth reading** followed the new test. The same AI assistant calculated the quark jets again from the stored numbers: 1.041 and 0.858, with errors of 0.114 and 0.140 (mine: 0.113 and 0.138). It proposed the plain average as one more check. It agrees: measured minus predicted −0.21 ± 0.56% and +0.17 ± 0.57%. Eight more sentences of the proposal were made exact, among them which particles are simulated twice, and that the first look at LHC data does not choose between the programs. Its advice was to stop here: a physicist's reading is worth more now than another simulation. After that the proposal was rewritten to be simpler and shorter. The sentences quoted in sections 6 to 9 are from earlier versions.

## 10. What nobody has checked
- No physicist outside the project has looked at it. All agents are Claude models started from one account, so their agreement is not independent.
- The step from the public files to the sums has a second program for the totals (section 2) and for the kaon result, repeated by an agent that did not know the answer (0.96 ± 0.03 against 0.93 ± 0.02). **Not for the other parts,** such as neutrons. For neutral kaons, and for neutrons with hyperons, the slopes have a direct test in gluon and in quark jets (cases [22](cases/22_swap/RESULT.md) and [23](cases/23_swap_quark/RESULT.md)). Other content, b and c jets and Herwig jets have none.
- The particle rates that decide between the two programs were measured at LEP, not in jets at the LHC.
- The numbers and texts written after the second check, among them cases 20 to 23 and the final proposal: only by the programs above and by reading them again. The assumed tracking errors of the rehearsal are my choice.
- What CMS knows internally.

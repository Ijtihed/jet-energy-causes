# How this was checked

What was done so that a number here can be trusted. The same in pictures: [VERIFICATION.md](VERIFICATION.md).

## 1. The rule came before the result
For every test the question, the measure and the limits were written down and committed before the result was read. A change of a rule is marked as an amendment and says what was known at that time. Commit times of the working project, 24 and 25 December 2026. That history is not public, so take them as my statement ([full list](cases/README.md)):

| Test | Rule | Result | Verdict by the rule |
|---|---|---|---|
| Are far kaons counted twice in the jet energy? | 24, 12:40 | 24, 12:59 | confirmed |
| The same events simulated again, one setting changed | 24, 15:41, two amendments | 24, 22:22 | confirmed: it is the software |
| Does this answer the open question of the CMS thesis? | 24, 16:20, one amendment | 24, 17:35 | part of it (kaons only) |
| Number of b baryons | 24, 18:04 | 24, 18:06 | explains part |
| b jets in the CMS formula | 24, 23:15 | 24, 23:26 | the fault makes up to six times the number in use |
| Gluon jets by cause | 24, 23:51 | 25, 00:05 | my rule failed; the cancellation was seen by looking |
| The cancellation in gluon jets made from scratch | 25, 00:02 | 25, 00:22 | prediction confirmed |
| Gluon jets at LEP | 25, 00:05, amended 00:07 after a first look (more events) | 25, 00:14 | Herwig settings contradicted, Pythia not |
| Which setting makes the extra kaons? | 25, 00:37, two amendments | 25, 03:24 | one line; two predictions failed |
| The other hadrons, and the thesis again | 25, 04:03 | 25, 05:20 | about 85%, rule passed |
| Older programs against the number in use | 25, 07:51, four amendments | 25, 09:28 | positive control passed, second comparison unclear |
| Are straight lines good enough? | 25, 08:45 | 25, 09:04 | no: 5 of 22 rows fail, four of them below 100 GeV |
| Gluon and light-quark jets with true labels (the partons of the hard process, stored correctly in top pairs) | 25, 08:51, one amendment | 25, 09:13 | repaired label confirmed |
| Small AI test | 25, 10:01 | 25, 11:44 | agent usable, one reading not yet; no difference shown between agent and program |
| The same numbers from other files, with another program | 25, 15:31, one amendment before any response was read | 25, 16:09 | agrees, eleven of eleven |
| Particles exchanged in the same events: are two parts of the table real? | 25, 17:03, a note on two particles that were not exchanged 19:27 | 25, 19:31 | confirmed, both |
| The same in ordinary quark jets | 25, 19:48 | 25, 22:32 | confirmed, both; agreement within 25% not shown by these jets alone |
| Can LHC data decide the kaon question? Four designs | 25, 15:31, then 15:47, 15:52 and 15:53, each after the result of the one before | 25, 16:09 | does not decide, with none of the four. My plan was changed |

The table of causes itself had no rule. It puts these results together, and its parts are marked "explored" in `claims.json`. The plan for kaons follows from the rehearsal ([case 21](cases/21_kaon_rehearsal/RESULT.md)). The rules are in the case folders (`PREREG.md`), all verdicts in [EXPERIMENTS.md](EXPERIMENTS.md).

## 2. The arithmetic
| Check | Outcome |
|---|---|
| `python -m jetscope check`: recomputes the claims, compares the page and the CSV files with the tables, and looks up every "a ± b" in the texts | 474 claims, 438 recomputed, 0 wrong. The other 36 name the file with their result |
| The evidence list of the proposal ([EVIDENCE.md](EVIDENCE.md)), part of the same command | every sentence of the proposal has an entry, 12 numbers compared with their claims |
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
- Tables alone can never show that a part is a fault. Simulating the same events again can. This is why no result counts because an AI said so.
- A single part, such as "kaons −0.5%", has no meaning without the particles it replaces.
- When particles are simulated twice, and by how much, for decay chains of any size. The model agrees with a transcription of the CMSSW loops on 522,729 decay trees and with real CMSSW in all 360 hand-made cases.
- The error formula is the textbook one for means. For the rest there is the test above.

The proofs are about the logic and the model. The 360 real cases tie the model to CMSSW.

## 4. A small test of the AI
Pairs of public samples, Herwig 7 against Pythia 8, which differ by themselves. A random generator hid 13 changes in 9 of 12 pairs. Rules and check sum of the encrypted truth were committed first, a program gave the marks.

| Solver | Changes found, of 13 | False claims | Pairs fully right, of 12 |
|---|---|---|---|
| Program that knows the list of faults | 11 | 1 | 10 |
| AI reads the printouts once | 6 | 0 | 7 |
| AI agent with tools, not told the list | 13 | 0 | 12 |

The test shows that the agent is usable on real pairs. With twelve pairs it does not rank agent and program (p = 0.50), and the agent could compare the pairs with each other. [Result, answers and truth](benchmark/small_test/RESULT.md).

## 5. Reviews
Two AI agents that had not taken part audited the first version, one the physics and one the software. Two more checked the proposal: one held 95 statements against the tables, the papers and the CMSSW code, the other read it as a supervisor would. After that another AI assistant from outside the project read the work five times. It recalculated both exchange tests from the stored jets with its own program and got the same values.

Each review made the work better. The error bars, the names of the parts, the direct test of the fit, the test in ordinary quark jets and the plan for kaons all came out of them. Every point, with what changed, is in the [review log](REVIEW_LOG.md).

## 6. Next checks
- A reading by a physicist, and a blind test set by a physicist.
- A direct test for "other content", for b and c jets, for Herwig jets and with pileup. This is weeks 3 to 8 of the [plan](PLAN.md).
- Particle rates in LHC jets, next to those of LEP.
- A second program for the step from the public files to the sums of the single parts. The totals and the kaon result have one.

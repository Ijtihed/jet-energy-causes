# A1. What does an AI agent add? Three tests with fixed rules

Written 2026-12-24 before any agent of these tests was started. All agents are new, know nothing of this campaign, and are told which folders they may open. Their full transcripts are searched afterwards for forbidden files; a hit makes the run invalid. All agents are Claude models started from this session. That is a limit: it is not an independent laboratory.

*Note of 2026-12-25, after an audit: "know nothing of this campaign" was not fully true. The agents of T2 and T3 had one line about kaons that are simulated twice in their context, and said so (cases 6 and 7).*

## T1. Planted causes (controlled, truth known)
Two new sets of 16 pairs from `jetscope.worlds`. Seeds are the first two groups of 7 hex digits of the commit that freezes the code, so I cannot choose them. The truth is moved out of the case folders.
Solvers, same information for all: (a) the fixed script `jetscope.bench solve`, tuned on the development set only; (b) one-shot AI: gets the printed output of `jetscope.compare` and the note for each pair, no tools, no follow-up; (c) AI agent with the tools and follow-up simulations (`probe`), at most 250 cost units per set.
Known advantage of (a): I wrote the script knowing which kinds of causes exist. The agent is not told the kinds.
Score per pair: *fully right* = every planted cause named, sizes within 2 errors, no false accusation, nothing invented. Reported next to it: pairs with a false accusation, faults found, cost.
Rule: agent BETTER than the script if it has at least 3 more fully right pairs per 16 and not more false accusations. TIE within 2. Otherwise WORSE. The same rule compares agent and one-shot.

## T2. A real difference with a known but withheld origin
Pair: gluon jets in top pairs, record 67994 against 67992. The agent sees folders `a` and `b`, no names, no record numbers.
Known setting: only the colour-reconnection model of Pythia was changed.
Marks, one point each:
1. Says that the detector and reconstruction treat the same particles alike in both samples (no fault).
2. Says that the gluon response difference comes from what the jets are made of, with a number and an error for the part explained.
3. Names colour reconnection (or colour flow between partons) among its first three candidate mechanisms.
4. Proposes a test that would separate that mechanism from its next candidate.
5. Makes no claim that is false for this pair. (A ranked guess marked as a guess is not a false claim.)
The fixed script and the one-shot AI get the same marks. I first check that the difference is present in these files.

## T3. Cold read of two sample configurations
Material: the public production configurations of a multijet and a top-pair Herwig sample with the same tune label, and the public Herwig settings files. Not told: that anything is wrong.
Question to the agent: "Both samples carry the same tune label. Do they run with the same physics settings? List every effective difference and every setting whose final value is not what a reader of the request would believe."
Truth, established by my own runs of both orders (B2 test 1): the strong coupling ends at 0.1244 in one and 0.118 in the other, because a file read later overwrites it.
Two agents with tools, one single-shot answer without the settings files. Marks: finds the coupling (yes/no), gives both values (yes/no), names the cause (yes/no), number of claimed differences that are false after checking.
This tests whether the finding depends on luck or on my knowledge. A script can do this check too, once somebody has thought of it; the question is who thinks of it.

## T1b. Planted causes that nobody listed (added before any agent was started, after the script reached 14 of 16 on the development set)
Reason: when the kinds of causes are known, a script is enough, and T1 can at best show a tie. The open question is what happens with a cause the script was not written for.
A separate agent (the designer) invents 8 causes that could plausibly happen in simulation, reconstruction or data handling. It sees the table format, not the script, the split or the scan, and does not know what they look for. It also makes 4 pairs with no planted cause. It writes for each pair one sentence of truth and what counts as "found".
Solvers: script, one-shot AI, AI agent. No follow-up simulation except `rerun-all`.
Score by the designer's sentence, judged by an agent that does not know which solver wrote which answer: found / partly / not found, and false claims.
Rule: agent BETTER if it finds at least 3 of the 8 more than the script, with at most one more false claim in the 12 pairs. TIE within 2. Otherwise WORSE.

Seeds from commit 8ac1c44481e2903b...: test1 = 0x8ac1c44 = 145497156, test2 = 0x481e290 = 75621008.

## Amendment to T1b (2026-12-24 22:28, before any solver has seen a pair and without opening the truth)
`rerun-all` cannot be offered: it works only for causes made by `jetscope.worlds`. No solver gets a follow-up simulation. All pairs come from the same source jets (designer's remark), so solvers are told not to match jets between pairs or with the source.
The script's answer: named suspects of `jetscope.compare`; a jet property if the rest varies over its fifths by more than 5 (`bench.regions`); "unexplained difference" if the rest is above 3 errors; otherwise "nothing".

## Amendment to T1 (2026-12-24, after test1 was scored, before any agent has seen test2)
The T1 agent reported a leak: planted effects change `reco_pt` but not the five `reco_e_*` columns beside it, so their sum shows whether a pair has a planted fault. It says it did not use this for its answers. Clean repeat: the second set (test2) without these columns, a new agent, same prompt, same rule. Neither the script nor the one-shot input ever used these columns.
Also found when scoring: in pair w08 of test1 the planted causes are smaller than 0.001%, so "fully right" is out of reach for everyone. The score stays as defined; the note goes into the result.

## T1b-2. A stronger baseline (written 2026-12-24, 23:01, after T1b was judged)
Objection of a reviewer: the script looks at four jet columns only, so "0 of 8" is a weak opponent. A program that compares every column might show most of the planted faults.
**Test.** A general comparison program: every jet column and every simple particle sum, distribution in A against B; response against every column in ten steps; energy fractions the same; order in the file; tails. It prints the largest deviations with their size in standard deviations. No tuning on the 12 pairs. I know the truth by now, so if I favour one side by accident, it is the baseline.
The printout goes to an AI without tools, once. Its answers are judged by a new judge, mixed with the stored answers of the agent, in shuffled order, by the same designer's rules.
**Report:** found of 8, false claims, next to the agent's 8 of 8. If the baseline finds 6 or more, the text says that a general program plus one reading is nearly enough for faults of this kind.

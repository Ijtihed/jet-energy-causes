# Small blind test on real program pairs: the result (25 December 2026)

**An AI agent that was not told the list of faults found all 13 hidden changes in 12 pairs and claimed nothing wrong.** A program written by somebody who knew the list found 11, an AI that only read printouts 6. This does not show that the agent is better than the program: twelve pairs are too few, and the agent had help that real work does not give (below).

| Solver | Pairs fully right, of 12 | Changes found, of 13 | Right size | Partly right | False claims | Untouched pairs left alone |
|---|---|---|---|---|---|---|
| Program that knows the list | 10 (52 to 98%) | 11 (55 to 98%) | 9 | 1 | 1 | 3 of 3 |
| AI, one reading | 7 (28 to 85%) | 6 (19 to 75%) | 6 | 3 | 0 | 3 of 3 |
| **AI agent with tools** | **12** (74 to 100%) | **13** (75 to 100%) | 13 | 0 | 0 | 3 of 3 |

In brackets: exact 95% intervals. `python benchmark/small_test/marks.py` calculates everything here from the stored answers, pair by pair.

## Verdicts by the rules
The rules ([PREREG.md](PREREG.md)) were committed before the pairs existed.
- **Agent against program:** 2 pairs to 0, p = 0.50. No difference shown.
- **Agent against one reading:** 5 to 0, p = 0.06. No difference shown (6 to 0 was needed).
- **One reading against program:** 0 to 3, p = 0.25. No difference shown.
- **Usable on real pairs** (at least 9 of 13 found, at most one false claim, none in the untouched pairs): the agent **yes**, one reading **not reliable enough yet**.

## What was hidden, and who found it
| Pair | Hidden in the Herwig sample | Program | One reading | Agent |
|---|---|---|---|---|
| q01 | 7.6% of the momentum of K* mesons missing, and energies smeared by 10% at eta 0 to 0.75 | both | partly: another kaon, smearing without its place | both |
| q02 | photon energies below 3.5 GeV set to zero | found | found | found |
| q03 | neutral energy 18% too low at eta 0.31 to 0.97 | found | found | found |
| q04 | 10.8% of the momentum of protons missing | found | found | found |
| q05 | 5.4% of the jets are there twice | found | nothing said | found |
| q06 | jets with a near neighbour 2.6% too low, and 6.5% of the momentum of charm hadrons missing that fly more than 0.9 cm | both | the first | both |
| q07 | charged energy 4.2% too high at eta −1.07 to −0.46, and 6.5% of the K* momentum missing. **The two cancel in the mean** | the second; the first as "jet momentum" | the first as "jet momentum" | both |
| q10 | 6.5% of the K* momentum too much, and jets 2.1% too low at eta −0.27 to 0.33. **The two cancel in the mean** | the second, and one false claim | the second | both |
| q11 | photon energy 12.6% too high in one fifth of the file | found | found | found |
| q08, q09, q12 | nothing | nothing said | nothing said | nothing said |

## How the agent did it
It predicted the energy of every jet from its particles, looked at what was left over, and scanned that in about 330,000 overlapping windows per sample. The same scan on untouched Pythia samples showed that 5 standard errors appear by chance, so it claimed nothing below 9. After each claim it took the change out again and looked once more. Its notes: [agent_reasons.md](agent_reasons.md).

## What happened during the runs
- **Order.** Rules 10:01, check sum of the encrypted truth 10:02, answers of the program 10:02, of the single reading 10:45, of the agent 11:28. Then the truth was opened. Nobody, also not the AI that ran the test, had looked at it before.
- **One reading** hit the output limit of the model (128,000 tokens) twice in the middle of a very long thought, before it had written an answer. I told it to go pair by pair, to save, and to write down the judgement it had, nothing about the content. The agent started later and had the advice "one pair at a time" in its task from the beginning.
- **Cost,** in tokens written by the model: one reading 310,000, of which 256,000 in the two lost thoughts. Agent 157,000, with 94 commands in 49 minutes, about 20 of them waiting for the computer. The program needs no AI.
- **Forbidden files.** The transcripts were searched afterwards. None was opened. A few lines about this project stood in the context of both AIs (its goal, dates and working rules), nothing about this test.

## Limits
- **The agent compared the pairs with each other.** All 13 Herwig samples come from the same program, so a change in one stands out against the other twelve. In its own words: "I hardly needed Pythia. With the pair alone ... the small changes ... would be much harder to claim." Real work has only a few samples. The limits of the program come from untouched pairs too, so it had a similar help.
- The form of the answer names possible objects and places, and a pair had at most two changes.
- The changes have sharp edges in generated quantities. Real faults are softer. A K* decays at once, so no real detector could treat it in a special way.
- Twelve pairs, one run, one AI model. The program and the kinds of changes were written by the same AI, under my direction.
- **A set made by a physicist is still missing.** It is the first step of my plan.

## Files
[PREREG.md](PREREG.md) rules, [PROMPT.md](PROMPT.md) text for the solvers, [SEALED.txt](SEALED.txt) check sums, `truth.json`, answers in `program.json`, `one_reading.json`, `agent.json`, notes in [one_reading_reasons.md](one_reading_reasons.md) and [agent_reasons.md](agent_reasons.md). The pairs themselves are made again by the command in SEALED.txt from the two public records.

# Unlisted causes, second round: one AI reading of a general comparison is nearly enough (2026-12-24, 23:06)
A reviewer called my script a weak opponent, and was right. A general comparison program (`jetscope/every_column.py`, printout in `general_printout.md`: every column, every simple sum, nothing about any planted cause) was run on the same 12 pairs. An AI without tools read its printout once. A new judge marked its answers and the agent's, shuffled.

| Solver | Found of 8 | Partly | False claims in 12 pairs | Clean pairs right, of 4 | Cost |
|---|---|---|---|---|---|
| Fixed script, no AI | 0 | 2 | 0 | 4 | seconds |
| AI reads that script's output once | 1 | 1 | 1 (close) | 4 | 1 minute |
| **AI reads the general comparison once** | **7** | 1 | 1 (close) | 4 | 2 minutes, 80,000 tokens |
| **Agent with its own tools** | **8** | 0 | 0 | 4 | 12 minutes, 240,000 tokens |

By the rule in PREREG.md (6 or more): **a general program plus one reading is nearly enough for faults of this kind.** The sentence "agent 8, script 0" alone would mislead and is not used any more.

What remains for the agent
- The one it won: an extra 0.5 GeV per jet. The reading called it a factor; the agent measured that it is constant in GeV.
- Real cases: with only the printed comparison, the AI without tools put "another generator" first (T2) and could not give the value of the coupling (T3). The agents got both right.
- Tests by new simulation, which a reading cannot do.

I plan to work in this order: a general program compares every new sample, an AI reads the printout once, an agent investigates what stays unclear, a new simulation confirms the cause, a small fixed test keeps it. This test alone does not prove that the order is right: the faults were loud, and both sides were halves of one sample. The [small test](../small_test/RESULT.md) uses real pairs of programs.
I wrote the general program after I had seen the planted causes. That can only favour the baseline. Both judges marked all eight answers of the agent as found.

Note: the second judge's table has no row for c04, a clean pair. Both answers there say "Nothing planted", which is right, so 4 of 4 stands.

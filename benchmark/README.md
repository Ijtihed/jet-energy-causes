# How well does an AI agent find a cause that nobody told it?

Pairs of samples in which something may have been changed on purpose. The solver has to say what. The truth is known, so the answers can be marked.

## 1. The small blind test (25 December 2026)
Real pairs: Herwig 7 against Pythia 8, which differ by themselves and also by the known double simulation. Twelve pairs with no change, one or two, drawn by a random generator whose seed is the number of the commit that holds the rules. The truth was encrypted and its check sum committed before the first solver started. A program gives the marks.

| Solver | Changes found, of 13 | False claims | Pairs fully right, of 12 |
|---|---|---|---|
| Program that knows the list of faults | 11 | 1 | 10 |
| AI reads the printouts once | 6 | 0 | 7 |
| **AI agent with tools, not told the list** | **13** | 0 | 12 |

By the rules: the agent is usable on real pairs, one reading is not reliable enough yet, and no difference is shown between agent and program (2 pairs to 0, p = 0.50). The agent compared the pairs with each other, which real work would hardly allow. **[Result with rules, answers, truth and limits](small_test/RESULT.md).** `python benchmark/small_test/marks.py` gives the marks again.

## 2. The older tests, and why they were too easy
Eight causes planted by a separate agent, four untouched pairs, both sides random halves of the same Pythia sample. The answers were shuffled and marked by a judge that did not know who wrote them.

![Agent figure](../figures/fig_agent.png)

| Solver | Found, of 8 | 95% range | Partly | False claims, 12 pairs | Cost |
|---|---|---|---|---|---|
| Fixed script (`jetscope/bench.py`) | 0 | 0 to 37% | 2 | 0 | seconds |
| AI reads the script's output once | 1 | 0 to 53% | 1 | 1 (close) | 1 minute |
| AI reads a general comparison once (`jetscope/every_column.py`) | 7 | 47 to 100% | 1 | 1 (close) | 2 minutes |
| Agent with my tools and its own programs | 8 | 63 to 100% | 0 | 0 | 12 minutes |

Causes of known kinds, 32 pairs in two sets: script 25 fully right, one-shot AI 12, agent 30. In the second set the agent was "better" by my rule (3 pairs more). An exact sign test gives p = 0.25 there and 0.06 for both sets together, so this shows nothing yet.

**What an audit found wrong with them:**
- The faults were loud and came one at a time, between two halves of one sample. In all eight pairs the first printed line of the general comparison already names the right column. With Herwig on one side and Pythia on the other this holds in only 3 of 8.
- The general comparison was written after the planted causes were known. That can only help it.
- Seven against eight means nothing with eight pairs.
- The data gave hints: numbers of jets that show an enriched sample, and in one pair a corrected column next to raw ones.
- Script and agent could ask for new simulated samples, the one-shot AI could not.
- Two agents of the real cases ([6](../cases/6_blind_case/RESULT.md), [7](../cases/7_cold_read/RESULT.md)) had one line about kaons in their context, and said so.
- Designer, solvers and judges were Claude models.

The small test repairs most of this. What stays: one AI model, and faults of kinds that I chose. **A set made by a physicist is the test that is missing.** To make one, change one thing in a table ([try_it](../try_it/README.md) shows how), give an agent the two folders and the text in [PROMPT.md](PROMPT.md), and compare.

Results of the older tests: [first round](unlisted/RESULT.md), [second round](unlisted/RESULT_2_GENERAL.md), [known kinds](RESULT_KNOWN_KINDS.md). Rules: [PREREG.md](PREREG.md).

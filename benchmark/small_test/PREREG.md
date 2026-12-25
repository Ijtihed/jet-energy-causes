# Small blind test on real program pairs: the rules

Written 2026-12-25, before the pairs of this test exist. Time: see the commit. An audit of the earlier tests ([README](../README.md)) found that they were too easy (one loud fault between two halves of the same sample), that the causes were invented by an AI and that an AI gave the marks. This test repairs these three points.

**Question.** Does an AI agent that is *not* told what kinds of faults exist do as well as a program written by somebody who knew them?

**Pairs.** Public top-pair events, Herwig 7 (record 68046) against Pythia 8 (record 67992), jets of 50 to 300 GeV of all flavours, 19,000 per side. The two programs differ by themselves, as in the real work, and the known double simulation of far kaons is in every Herwig sample. Twelve pairs: 3 without a change, 5 with one, 4 with two, and in 2 of these the two cancel in the mean response. One more pair, p00, is untouched and shown to everybody.

**Causes.** Drawn by a random generator (`jetscope/exam.py`): nine kinds, place, sign and strength. Strength: 6 to 12 standard errors in the response for somebody who knows exactly what to test (larger where a second change has to cancel the first). The seed is the first eight digits of the commit that contains this file, so I cannot choose it. I will not look at the truth before all answers are in. Its check sum is committed before the first solver starts, and the file is encrypted with a password that is in no file.

**Solvers**, one run each, same text ([PROMPT.md](PROMPT.md))
1. **Program that knows the list** (`jetscope/look.py`). It has a line for each of the nine kinds and limits from 60 untouched pairs. No AI at run time. On 96 development pairs with other seeds: 76 fully right, 2 false claims.
2. **AI, one reading**: a fresh Claude agent reads the printouts of a general comparison (`jetscope/every_column.py`, 20 rows of each list). It runs nothing.
3. **AI agent**: a fresh Claude agent with the raw tables, the same printouts, the general tools (`table`, `scan`, `compare`, `every_column`) and its own programs. It does not get `look.py` or `exam.py` and is not told the list. The form of the answer names more objects and places than are used.

**Marks** by `python -m jetscope.exam mark`, no judge. A change is found if object and place are right (ranges overlap by half). Fully right: every change found, nothing else claimed. Also counted: right sizes, partly right, false claims.

**What will be said**
- Agent *better* or *worse* than the program, or than one reading: only if the exact sign test over the pairs that differ gives p < 0.05. With twelve pairs this needs 6 to 0 or 8 to 1. Otherwise: "no difference shown".
- *Usable on real pairs*, for either AI solver: at least 9 of the 13 changes found, at most one false claim, and no claim in the 3 untouched pairs. Otherwise: "not reliable enough yet".
- The result goes into the proposal in one or two sentences, whatever it is.

**Limits known now.** Twelve pairs, one run, one AI model. The program and the kinds of causes were written by the same hand (Claude, under my direction), which helps the program. The answer form gives hints on the kinds. Real faults can be of a kind that is not on the list.

The transcript of the agent is searched afterwards for files it was not allowed to open. A hit makes the run invalid.

# The same numbers from other files, with another program: AGREES (2026-12-25)

**Why.** A reader pointed out that both programs for the table start from the same stored sums. A mistake in the step from the public files to the sums would survive every check. That step now has a second program.

**What is new here.** Files in another format (NanoAOD, made by CMS with its own jet corrections) in place of MiniAOD. A program that shares no code with `jetscope` ([verify/from_nanoaod.py](../../verify/from_nanoaod.py)). Files from the end of each list, so nearly all events are new, except for the small Herwig multijet sample. 7.6 million events. Rule: [PREREG.md](PREREG.md), written before any response was read. The label for quarks from W bosons was changed after I had seen only how many jets each label gets.

![Eleven numbers](../../figures/fig_files.png)

| Herwig 7 minus Pythia 8, % of the response | MiniAOD, first program | NanoAOD, new program | Difference in errors |
|---|---|---|---|
| b, top pairs, 50 to 100 GeV | −0.12 ± 0.06 | −0.18 ± 0.02 | −1.0 |
| b, top pairs, 100 to 200 GeV | +0.27 ± 0.09 | +0.26 ± 0.02 | 0.0 |
| b, top pairs, 200 to 300 GeV | +1.23 ± 0.28 | +1.50 ± 0.06 | +0.9 |
| u, d, s, top pairs, 50 to 100 GeV | −0.60 ± 0.08 | −0.59 ± 0.02 | +0.1 |
| u, d, s, top pairs, 100 to 200 GeV | −0.51 ± 0.12 | −0.55 ± 0.02 | −0.3 |
| u, d, s, top pairs, 200 to 300 GeV | −0.75 ± 0.30 | −0.61 ± 0.09 | +0.5 |
| gluon, top pairs, 50 to 100 GeV | +0.04 ± 0.18 | +0.03 ± 0.07 | −0.1 |
| gluon, top pairs, 100 to 200 GeV | −0.21 ± 0.17 | +0.00 ± 0.06 | +1.2 |
| gluon, top pairs, 200 to 300 GeV | +0.27 ± 0.37 | −0.14 ± 0.09 | −1.1 |
| b, multijet, 300 to 500 GeV | +2.47 ± 0.36 | +2.22 ± 0.09 | −0.7 |
| b, multijet, 500 to 1000 GeV | +2.76 ± 0.53 | +3.04 ± 0.12 | +0.5 |

**Verdict by the rule: AGREES.** Chi-square 5.5 for 11 numbers, probability 0.90, largest difference 1.2 errors. Predicted with 80%.

These numbers are before the jet opposite a Z boson is taken as zero. With it (and without a rule for this number) the gluon row at 100 to 200 GeV is **+0.33 ± 0.14%**. The table has +0.12 ± 0.21 from fewer events, the number in use is +1.11.

**What this does not show.** The same author, the same simulated detector, the same idea of a label. NanoAOD does not hold the particles inside a jet, so the parts of the table (kaons, neutrons and so on) are not checked here, only the totals.

Repeat it: `python verify/from_nanoaod.py` calculates the comparison from `tables/nanoaod.npz` in a second. `python verify/from_nanoaod.py read OUT 68047 3000000` reads the files again (network, uproot, awkward; about five minutes per three million events).

Records: 68047, 67841, 67993, 67801 (top pairs), 63077, 63079 (multijet).

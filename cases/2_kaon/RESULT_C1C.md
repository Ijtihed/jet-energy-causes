# C1c result, hand-made cases: STILL THERE in 13_0, 14_0 and 15_0 (200 of 200 cells as predicted)

Run 2026-12-24 16:50 to 17:11, judged once, 17:11, script committed before the runs (6cf10ed). Table: `results/c1c/verdict.txt`.

| Release | Kaon with status 11, made beyond 2.9 cm | Every other case |
|---|---|---|
| 12_4_14_patch3 (2022 production) | 1.000 | 1.000 |
| 13_0_14 | **2.000** | 1.000 |
| 14_0_19 | **2.000** | 1.000 |
| 14_0_22 (release of the 2024 Herwig multijet sample JME-RunIII2024Summer24GS-00018) | **2.000** | 1.000 |
| 15_0_10 | **2.000** | 1.000 |

Reading of the code (literature/src/tags): the status condition was widened in 2022 (pull request 39427) and narrowed again in 2023 (40820), to 2, listed particles with 23, and 51 to 99. Status 11 is outside. So the case was closed for a short time, as a side effect, and opened again.

**The newest code, read on 25 December 2026.** The file that does it, `SimG4Core/Generators/src/Generator.cc`, is the same to the byte in 15_0_10 (tested above), 16_0_0, 17_0_0_patch1 and the development version of that day (branch master, sha256 9215a56f…). `Generator3.cc`, for the newer event format, has the same condition. So the case should still be there; I have run events only up to 15_0_10. The issue about it (50253) is open, last comment 14 October 2026.

Each release ran with its own Run 3 conditions and default settings. Changed by us: only the forward-proton transport is off (PREREG_C1C.md, note).

Not shown here: that real 2024 Herwig events contain such kaons (C1c-2, running), and how large the effect on jets is in Run 3.

# C1c-2 result: rule met, but on 4 kaons only (judged once, 2026-12-24 17:21)
Published command of JME-RunIII2024Summer24GS-00018 in CMSSW_14_0_22, our seeds, 300 events. All 6 454 decayed K0 have status 11 with one child.
- Made inside 2.8 cm: 1 902 kaons, all with exactly 1 simulated copy.
- Made at 2.9 to 15 cm: 4 kaons, all with exactly 2 copies.
The rule (more than 95% in both ranges) is met. The rule set no minimum number of kaons, which was an oversight: 4 of 4 only says that the true share is above 47% at 95% confidence. Together with the 200 hand-made cells the conclusion is solid for the code; for real 2024 events it is an illustration. More events would be needed for a number.

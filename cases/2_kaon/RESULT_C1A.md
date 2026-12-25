# C1a result: VERIFIED (160 of 160 cells as predicted, no deviation)

Run 2026-12-24 16:00 to 16:11 on the VM, rule and verdict script committed before (3ff69f0, rule b247917). Evaluated once, 16:11. Table: `results/verdict.txt`. Raw output: `results/*.json`.

Real CMSSW from cvmfs, detector simulation step with the published production command. 40 hand-made cases, 20 repeats each, 4 code versions, 3200 events.

| Code | Kaon with status 11, made beyond 2.9 cm | Every other case |
|---|---|---|
| P: CMSSW_10_6_17_patch1, the release that simulated the samples | **2.000** | 1.000 |
| F0: CMSSW_10_6_49, official setting off (its default) | **2.000** | 1.000 |
| F1: CMSSW_10_6_49, official setting on | 1.000 | 1.000 |
| R: 10_6_17_patch1 rebuilt, status condition changed in one line | 1.000 | 1.000 |

Numbers: summed momentum of the neutral kaons entering the detector / momentum of the one generator kaon. Every repeat gives the same value.
- The switch between 2.8 and 3.0 cm fits the 2.9 cm setting (`RDecLenCut`).
- Same for K0_S and K0_L, and with a D0 between B0 and K0.
- Controls stay at 1: status 2 at every radius, K+ in place of K0, K0 with status 11 at the origin.
- Calorimeter energy (ECAL + 125 x HCAL, a rough scale, not calibrated) rises by about 20 GeV for a direct kaon of about 21 GeV, and falls back with the fix.
- P and F0 agree in every stored digit, and so do R and F1. So between these two releases the one condition is the only thing that matters for these events.

Checked: each output file stores its own release name and setting (edmProvDump); library checksums differ between the original and the rebuilt release.

## What this does not show
Hand-made events. It proves what the hand-over code does with such a kaon. It does not show how large the effect is in real jets after reconstruction; that is C1b. It assumes Herwig 7 writes status 11 for these kaons in the published samples, which rests on reading the interface code and, next, on our own Herwig events.

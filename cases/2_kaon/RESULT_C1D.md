# C1d: SWITCHED OFF TOO (rule in PREREG.md, judged once, 2026-12-25 05:10)

The same Herwig events as in C1b, `FixOfFinalStateRadiation` off and on. 499 b and c jets; 31 of them hold another hadron with status 11 made at 2.9 to 15 cm (32 hadrons: 17 rho(1700), 11 rho(1450), 2 rho(770), one K2*(1430), one K*(892)). The dry run with made-up responses passed.

| Slope of the response against the momentum share | Setting off | Setting on | Off minus on |
|---|---|---|---|
| far kaons | +0.874 +- 0.036 | -0.008 +- 0.026 | +0.881 +- 0.036 |
| **other hadrons** | +1.056 +- 0.056 | -0.110 +- 0.070 | **+1.166 +- 0.083** |

So the setting that removes the second kaon removes the copies of the other hadrons as well. The blind repeat had found their slope in the public samples (0.938 +- 0.035) and named the status code, not the kaon, as the trigger.
**My prediction was 0.9. The result is 3 errors higher.** INFERENCE: a rho decays to pions and photons, which the detector measures almost completely, a neutral kaon leaves less. That alone gives about 1.0. The rest may be a fluctuation; 31 jets are few.
Limits: every one of the 31 jets also holds a far kaon, because the events were picked for that. No pileup, 100 to 1000 GeV jets in hard events of 1000 to 1500 GeV.

Rule: [PREREG_C1D.md](PREREG_C1D.md). Recomputed from `tables/same_events_*.json` by `python -m jetscope check`.

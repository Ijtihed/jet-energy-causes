# C1b result: CAUSAL (rule in PREREG.md, judged once, 2026-12-24 22:22)
The same Herwig 7 events went twice through the CMS detector simulation and reconstruction (CMSSW_10_6_49, no pileup; the published samples were made with CMSSW_10_6_17_patch1, which does not have the setting. In hand-made events both releases behave the same with the setting off, see RESULT_C1A.md). The only difference: the official switch `FixOfFinalStateRadiation` off (as in the public samples) or on.

| | Setting off | Setting on | Difference |
|---|---|---|---|
| Slope of the response against the momentum share of K0 made at 2.9 to 15 cm | +0.899 +- 0.038 | -0.007 +- 0.027 | **+0.906 +- 0.039** |
| Mean response of the 393 affected jets | | | **+20.5 +- 0.8%** |
| Mean response of the 103 jets without such a kaon | | | +0.9 +- 1.2% |

499 b and c jets from 354 hard events. Rule: slope between 0.7 and 1.1, more than 5 errors from zero (23), unaffected jets within 2 errors of zero (0.8), slope with the setting on within 0.2 of the Pythia value. All met. Dry run with four made-up cases passed first.

The public samples gave 0.925 +- 0.017 by a different route (K1b). So the effect seen in public Herwig samples is reproduced and switched off with one setting of CMS's own software. The switch was written by CMS developers.
Limits: no pileup, one release family, hard events with a b or c quark, 1000 to 1500 GeV.

# B1 result: EXPLAINS PART, and the part is as large as the difference itself (run once, 2026-12-24, committed 18:06)

Rule: PREREG.md, committed as 5c8a6e5 before the run. Null (shuffled classes) passed: D1 - D0 = -0.00 +- 0.02%.
b jets in top pairs, 36,319 Herwig 7 CH3 (record 68046) and 34,988 Pythia 8 CP5 (67992), generated pT 50 to 300 GeV. Response in %, average over four pT bins with equal weights:

| | Herwig minus Pythia |
|---|---|
| as simulated by CMS, minus the second kaon copy (D0) | -0.36 +- 0.10 |
| and both programs reweighted to the measured b-baryon fraction, 0.084 (D1) | +0.11 +- 0.11 |
| change D1 - D0 | **+0.47 +- 0.03** (Herwig moves +0.40, Pythia -0.07) |

- b baryons: 20.7 +- 0.2% of b jets in Herwig, 4.9 +- 0.1% in Pythia; measured in Z decays 8.4 +- 1.1% (HFLAV). Both programs miss it, in opposite directions.
- Jets with a b baryon have a response 3.3 +- 0.2% lower than jets with a b meson in Herwig, 2.0 +- 0.3% lower in Pythia.
- The same change in every pT bin (+0.45 to +0.49).
- Sensitivity: with a true fraction of 0.063 or 0.12 the change is +0.50 or +0.43. The result does not hang on the exact measured value.

What it says: the b-jet response difference between the two programs, which looks like nearly zero in total, is the sum of two opposite effects of about half a percent: the second kaon copy (software) and the number of b baryons (a measured quantity). What is left is compatible with zero at the 0.1% level.

Limits
- The check "baryon minus meson response should agree between programs" is not met: -3.3 +- 0.2 against -2.0 +- 0.3, 3.4 errors apart. The kinds of b baryons differ (Herwig makes many Xi_b and Omega_b) and so may their decays. Not studied yet.
- The measured fraction is from Z decays. LHC data at low pT show more b baryons. The change is almost the same for 0.12.
- The size of the result was partly foreseen from the hyperon content (said in PREREG.md).
- Reweighting b-hadron fractions is known practice (ATLAS, arXiv:2511.23091). The claim here is only about its size in the CMS b-jet response difference. Prior-art check still to be done.
- The factor 0.925 for the kaon copy is from another sample; its 2% error is not included (0.01%).
- One pair of samples. Repeat on multijet b jets: planned (B1b).
- The general pipeline with 10 content features leaves +0.34 +- 0.10% unexplained in the same jets. It is not the same quantity (all jets weighted by number, all content removed), but the two must be understood together before "nothing is left" may be said.

# B1b result: REPEATED (run once, 2026-12-24, committed 18:43)
b jets in multijet events (records 63116 and 63118; 12,360 and 16,065 jets; other generator chain, other events). Rule: PREREG_B1B.md. Null passed (+0.03 +- 0.04%).
A first call of the script stopped with a programming error before any number was computed; the repair touched no rule.

| | |
|---|---|
| change predicted from B1 | +0.49% |
| change found, D1 - D0 | **+0.47 +- 0.04%** |
| b baryons in Herwig, Pythia | 21.2 +- 0.3%, 4.8 +- 0.2% |
| response of baryon jets minus meson jets | Herwig -2.93 +- 0.26%, Pythia -2.88 +- 0.47% |
| D0, D1 | -0.72 +- 0.13%, -0.25 +- 0.13% |

The response gap agrees between the programs here, so the 3.4-error mismatch in the top-pair sample is not confirmed.
In multijet b jets something is left (-0.25 +- 0.13%), as expected: the kaon excess of the CMS Herwig settings (B2, S1) is not removed here.

# B1 with all 200,000 events per sample (2026-12-24, 22:31)
Same code, four times the events. D0 = -0.34 +- 0.05%, D1 = +0.12 +- 0.06%, change +0.47 +- 0.02%. Before: -0.36 +- 0.10, +0.11 +- 0.11, +0.47 +- 0.03. The verdict stays as it was judged on the first sample.

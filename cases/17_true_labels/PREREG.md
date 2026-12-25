# E2. Light-quark and gluon jets with a true label, from top pairs

Written 2026-12-25, before any response of these jets is read (time: see commit). Seen before: the list of stored partons in the first events of two files (`peek`), and an audit by an AI agent, which finds for u, d, s jets, Herwig 7 minus Pythia 8: -0.83 +- 0.10% in multijet events with the repaired label, -0.30 +- 0.12% in top pairs under the assumption of equal gluon shares.

**Question.** The Herwig 7 multijet files hold the parton list of the wrong event, and my gluon and light-quark rows rest on a repair. The auditor doubts it. In the top-pair files of both programs the parton list belongs to the event. Do jets with this true label give the same differences?

**Samples.** The jets of this project: 68046 (Powheg + Herwig 7 CH3), 67840, 67992, 67800 (Powheg + Pythia 8 CP5; both, one, no W decaying to quarks, joined with their natural shares). Same strong coupling 0.118 in both, the same as in the Z + jet samples.
**Label.** Jets without b and c hadrons, usual cuts (anti-kT 0.4, |eta| < 1.3, 50 to 300 GeV). For every W boson the pair of stored quarks whose momenta add up to the momentum of the W (within 1 GeV per component; the first such pair in the list) gives its two quarks before radiation. The extra parton of the hard event is the third parton of the hard process.
- u, d, s jet: nearest W quark within 0.25, and it is u, d or s.
- gluon jet: the extra parton is a gluon and lies within 0.25; no W quark within 0.4.
- Checks: a pair is found for at least 95% of the W bosons that decay to quarks, in both programs; the shares of the labels among light jets agree between the programs within 10% of their size.

**Metric.** Herwig 7 minus Pythia 8, mean response, momentum cells of the project weighted with the Herwig spectrum of the jet type; steps 50 to 100, 100 to 200, 200 to 300 GeV. Errors from 40 blocks. Next to it the median.

**Rule** (100 to 200 GeV; the multijet numbers are first moved to coupling 0.118 with the shifts of R7: gluon jets +0.14 +- 0.07, u, d, s jets +0.18 +- 0.04):
- LABEL CONFIRMED for a jet type if top pairs and multijet events agree within 2 errors of the difference.
- LABEL SUSPECT if they differ by more than 3 errors. Then the multijet row of this type leaves the table of causes.
- UNCLEAR otherwise; both are shown.
- **For the proposal, fixed now:** the gluon number is quoted from top pairs, relative to the measured jet opposite the Z boson, if its error is below 0.25. The multijet number is shown next to it.

**Predictions (INFERENCE).** u, d, s jets: -0.35, so SUSPECT or UNCLEAR against -0.65 (70%). Gluon jets alone: -0.4 +- 0.2, CONFIRMED (65%). Gluon relative to Z + jet: -0.1.

**Amendment, 2026-12-25 09:13, before any response of these jets is looked at.** The reading is complete. Check 1 passed: W quark pairs found for 100.7% (Herwig), 100.0% and 99.9% (Pythia) of the expected number, an extra parton in 74% of the events of all four samples. Check 2 passed for u, d, s jets (ratio of shares 1.03) and **failed for gluon jets** (0.79; limit 10%). Reason, from the labels alone (`e2_why.py`): in Herwig the jet lies farther from the stored extra gluon (half of them beyond 0.25), so a radius of 0.25 picks a different kind of gluon jet in the two programs.
- New label for gluon jets: the extra gluon within **1.0**, no W quark within 0.4. Per event Herwig then has 8% fewer such jets than Pythia, relative to all light jets 6%. Jets that are there by chance, from the ring 1.0 to 1.5: about 4% (100 to 200 GeV) and 9% (50 to 100 GeV).
- Rule, metric and predictions stay as they are. The version with 0.25 is printed next to it, without a rule.

# G2. Do older programs explain why CMS files show a larger gluon number than I find?

Written 2026-12-25 (time: see commit), before any jet response of these samples is read. Seen before: titles, file formats, which partons are stored, status codes (`peek.py`).

**Question.** For gluon jets I find Herwig 7 (CH3) minus Pythia 8 (CP5) = +0.1% at 100 to 200 GeV relative to the Z + jet mixture. Public CMS correction files of 2018 (Summer16 V10 and V15, "Pythia8" and "Herwig", version not stated) give about +1.6%. The number in use (Herwig++ 2.3 minus Pythia 6.4) is +1.1%. Either the programs changed, or my method is wrong.

**Idea to test.** The CMS simulation of that time used Herwig++ with the tune CUETHS1 and Pythia 8 with CUETP8M1. INFERENCE: the 2018 files were made with them or with close relatives. Both exist as public multijet samples of 2015, made in the same way: records 18342 and 18343. Pythia 6 with tune Z2* exists too (18324).

**Samples.** A: 18342 (Herwig++ CUETHS1) minus 18343 (Pythia 8 CUETP8M1), all events. B: 18342 minus 18324 (Pythia 6 Z2*, flat momentum spectrum, first 1.5 million events). Control: 18327 (Pythia 8 CUETP8M1, flat spectrum, 1.5 million) minus 18343. C: top pairs, 19999 (Powheg + Herwig++ EE5C) minus 19980 (Powheg + Pythia 8 CUETP8M1), 1.5 million each.

**Jets.** As everywhere in this project: anti-kT 0.4, |eta| < 1.3, reconstructed jet within 0.2, response 0.3 to 2, generated momentum 50 to 1000 GeV, less than half of it in e and mu. Reader `jetscope/read.py`, unchanged.
**Label.** Jets without b and c hadrons take the type of the nearest outgoing parton of the hard scattering within 0.25. This parton is stored in all three programs: Pythia 8 status 23, Pythia 6 the last two with status 3, Herwig++ the first two of the event record. No repair is needed here. Check: these two partons balance (equal transverse momentum within 1%) in at least 95% of the events. Second version of the label: radius 0.4.

**Amendment, 2026-12-25 08:58, before any response of these samples is looked at.** The check failed for Herwig++: the first two partons balance in 78.4% of the events (Pythia 8: 100%). Looked at the first 1000 events: in the others only one of the two hard partons is stored, and my reader took a beam remnant for the second one. So: the label is used only in events in which the two partons balance, in every sample. The version with all events is printed next to it, without a rule. The flag comes from a second reading of the parton list (`g2_flag.py`).

**Second amendment, 2026-12-25 09:17, before any response of these samples is looked at.** Pythia 6 (18324) fails the same check for another reason: the two partons balance in 7% of the events, because Pythia 6 stores them after the recoil against the radiation of the incoming partons. Tested instead on 3000 events (`peek6.py`): the last two partons have the summed transverse momentum of the two before them, the incoming ones, in 3000 of 3000 events. So the right partons are stored, and for Pythia 6 the label is used in all events. In both Pythia 8 samples the partons balance in every event (752,384 and 1,044,518), so there both versions are the same and no second reading is needed.

**Metric.** D = gluon jets minus light-quark jets (u, d, s), then the difference of the two programs, in percent of the response; momentum cells of the project, weighted with the Herwig++ spectrum of the flavour. This needs no Z + jet mixture. Steps 50 to 100 and 100 to 200 GeV. Errors from 40 blocks.
Values to compare with (`cms_files.js`, computed before the reading):

| D, % | 50 to 100 | 100 to 200 |
|---|---|---|
| CMS files 2018, V15 (V10) | +2.50 (+2.43) | +2.13 (+2.07) |
| In use, Herwig++ 2.3 minus Pythia 6.4 | +1.85 | +1.38 |
| This project, Herwig 7 minus Pythia 8 (R6) | not used in the rule | +0.57 +- 0.12 |

The CMS files carry no errors. I give them 0.3% (V10 and V15 differ by up to 0.4% in single points).

**Rule for A,** at 50 to 100 GeV, where the statistics is:
- PROGRAMS EXPLAIN IT: D(A) is within 2 errors of +2.50 (statistical and 0.3% added in quadrature) and more than 3 statistical errors above this project's own Herwig 7 value in the same step (computed from the stored tables by the same script).
- METHOD SUSPECT: D(A) is within 2 errors of the Herwig 7 value and more than 2 from +2.50.
- UNCLEAR otherwise.
**Rule for B:** POSITIVE CONTROL PASSED if D(B) is within 2 errors of +1.85 (0.3% added). The Herwig++ version differs (2.7 here, 2.3 there), so a failure does not prove a mistake; it is reported as a failure.
**Control:** Pythia 8 flat minus Pythia 8 falling must be zero within 3 errors, otherwise the spectrum matters and A and B are repeated in finer cells.

**Rule for C, the double simulation.** Slope of the response against the momentum share of K0 made beyond 2.94 cm, b jets, ten content terms as in the project, Herwig++ minus Pythia 8.
- PRESENT IN THE OLD SAMPLES if the difference is between 0.6 and 1.2 and above 5 errors. ABSENT if below 0.3 with an error below 0.15. UNCLEAR otherwise.
- Next to it, descriptive: b minus light quark jets in both programs, 50 to 300 GeV, with and without the copies, against the CMS files (b minus quark: +0.06 at 50 to 100, +0.53 at 100 to 200, +1.11 at 200 to 300 GeV).

**Amendment for C, 2026-12-25 09:20, before any response of the two top-pair samples is looked at.** The machine is shared, so fewer events are read: 19999 stopped at 129 pieces (about 516,000 events), 19980 gets 320,000. The project's own Herwig 7 number comes from 163,000 events, so the error stays far below the 0.15 that the rule needs. Program: `g2_c.py`, written now.

**Test C2, written 2026-12-25 09:32, after C was seen.** C gave UNCLEAR: in Herwig++ the slope is +0.981 +- 0.008, but the Pythia 8 files of 2015 hold practically no K0 made beyond 2.94 cm (share 0.000%), so its slope has an error of 2.2 and the difference says nothing. New control inside the same sample: K0 made **before** the limit. One fit for the b jets of 19999 with the ten content terms and the share of K0 made at 0 to 0.5, 0.5 to 1, 1 to 2, 2 to 2.9, 2.94 to 4, 4 to 8, 8 to 16 and above 16 cm. The slope at 1 to 2.9 cm has not been looked at. Rule: PRESENT if (mean slope of the four steps beyond the limit) minus (mean slope of the two steps from 1 to 2.9 cm) is above 0.6 and above 5 errors; ABSENT if below 0.3 with an error below 0.15; UNCLEAR otherwise. The same fit for Herwig 7 (68046) and for c jets is printed next to it, without a rule. Prediction: PRESENT (90%), slope before the limit below 0.1 in size.

**Predictions (INFERENCE).** A: +2.3, PROGRAMS EXPLAIN IT, 70%. B: +1.7. C: PRESENT, 75%, because Herwig++ writes status 11 too and the CMSSW code is older than the repair.

**Content.** For A and B the split into kaons, protons and neutrons, other content and rest is printed with the slopes of the Pythia of the pair. Descriptive, no rule: it is what the project would have said about the number in use.

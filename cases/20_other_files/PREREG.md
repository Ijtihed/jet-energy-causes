# H1. The same differences once more, from other files and with another program

Written 2026-12-25 (time: see commit), before any response of these files is read with this program. Reason: a reader pointed out that both programs for the table start from the same stored sums, so a mistake before the sums would survive.

**What is new.** NanoAOD files instead of MiniAOD (another format, made by another CMS program, jet corrections applied again). A new program (`verify/from_nanoaod.py`) that uses nothing of `jetscope`. Jets, matching and labels are taken from what NanoAOD offers, not from my own reader. Still the same author, the same simulated events in the background and the same detector simulation.

**Samples.** Top pairs: Herwig 7 record 68047; Pythia 8 records 67841, 67993, 67801, events in the ratio of the W decays 0.457 : 0.438 : 0.105. Multijet, HT 1000 to 1500 GeV: Herwig 7 record 63077, Pythia 8 record 63079. Files from the END of each list, so that few events of the first reading are among them (63077 is small, there the events are mostly the same).

**Jets.** GenJet with |eta| < 1.3, reconstructed jet with the smallest distance, below 0.2; response = Jet_pt / GenJet_pt between 0.3 and 2. Jets within 0.4 of a dressed lepton with more than half of their momentum are left out.
**Labels.** b and c: GenJet_hadronFlavour. u, d, s: no b or c hadron, nearest W-decay quark (GenPart, mother W) within 0.25. Gluon (top pairs only): no b or c hadron, the extra outgoing parton of the hard event (LHEPart) is a gluon above 20 GeV within 0.25, and no W quark within 0.4.

**Compared numbers.** Herwig minus Pythia in percent of the response, at the momentum spectrum of the Herwig jets, before the Z + jet reference is taken off: b, u/d/s and gluon jets in top pairs at 50 to 100, 100 to 200, 200 to 300 GeV; b jets in multijet events at 300 to 500 and 500 to 1000 GeV. Eleven numbers. Old values from the stored tables (`flavours.compare`, flavour row, total). Errors from 40 blocks in both.

**Rule.** AGREES if the chi-square of the eleven differences (errors added in quadrature) has a probability above 5% and no single one is beyond 3 errors. Otherwise DISAGREES, and the reason has to be found before the table is used again.
**Change before any response was printed** (only the numbers of jets per label of 50,000 events were seen: 166 u/d/s jets in Herwig, 19,428 in Pythia). Herwig does not store the W-decay quarks with the W as mother. Both programs start from the same hard events of POWHEG, stored as LHEPart: two incoming partons, the extra parton, b, anti-b, then the four W-decay particles. So the u/d/s label takes the W quarks from LHEPart (last four entries), the gluon label takes the extra parton (third entry). Same limits in distance and momentum.

**Prediction.** AGREES, 80%. Most likely trouble: gluon and u/d/s jets at 50 to 100 GeV, where the label matters.

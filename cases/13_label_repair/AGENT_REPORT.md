# What the agent wrote, unchanged (excerpt of its report, 2026-12-24)

Script names are those of the agent. `21_repair_make.py` is `agent_script_as_run.py` here, `17_lhe_sync.py` is `agent_first_look.py`.

### Amendment A2, 2026-12-24 12:04:03 +0200, after seeing the all-flavour Herwig Z+jet numbers but before seeing any usable Herwig number split by flavour
- FACT: in the Herwig samples the stored matrix-element partons (`LHEPart`) belong to a different event than the jets. Test in `F_files/scripts/17_lhe_sync.py`: the hardest LHE parton (above 60 GeV) lies within 0.25 of a generator jet in 97.4% of PYTHIA Z+jet events, but only in 2.4% of Herwig Z+jet events (record 35667) and 2.8% of Herwig multijet events (record 63109), which is the rate for random directions. The transverse momentum of the LHE Z boson and of the reconstructed Z boson have correlation 0.955 in PYTHIA and -0.004 in Herwig.
- So the LHE label planned in A1 is meaningless for Herwig as the files stand. The first by-flavour table made with it showed 99% "undefined" jets and is discarded.
- New plan. (i) Try to repair it: look for the event in the same luminosity block whose LHE partons do match the jets. If at least 90% of events with a hard parton find a clear match, the repaired label becomes primary. (ii) If not, the primary label for the pair comparison is NanoAOD `partonFlavour`, made by the same CMS code in both samples, with `hadronFlavour` first as the variant. (iii) Label-free check: the difference between the all-jet response in Z+jet and in multijet events, inside one generator, depends on the gluon share and needs no label.
- E8 and E9 stay as written, now judged with the label chosen by this rule.

### Amendment A3, 2026-12-24 12:23:41 +0200, before any response number with a repaired label was computed
- Outcome of the rule in A2, step (i): the repair works, but only for the part of the events whose true record was kept in the file. In record 63109, 283,792 of 999,987 events (28.4%) get their own record back (`21_repair_make.py`). That is below the 90% I had set, so by the rule the repaired label is **not** promoted to primary.
- Step (ii) is impossible. FACT: `Jet_partonFlavour` and `GenJet_partonFlavour` are 0 for every jet in the Herwig files (records 63109, 63125, 35667 checked, 1.9 million jets above 50 GeV). Only `hadronFlavour` (b and c) is filled. I had not checked this when I wrote A2.
- Both branches of my rule fail, so a forced choice remains, and it is declared here: for light quarks and gluons the repaired LHE label is the only label that exists in Herwig, and it is used, with the 28.4% stated next to it. The lost events are lost because of *another* event's fate (whether that other event was dropped when the program merged samples), so the loss should not depend on the jet. This is tested: PYTHIA files are damaged on purpose in the same way, repaired with the same code, and compared with the undamaged PYTHIA result. If the damaged-and-repaired PYTHIA gap differs from the undamaged one by more than 0.004, the Herwig result with this label is reported as not usable.
- For b and c jets `hadronFlavour` is the primary label in both programs, with all events.

### Results. First, the label problem and its repair
FACT. In the Herwig multijet and Z+jet files neither usual label works. `partonFlavour` is 0 for all jets, and the stored matrix-element partons (`LHEPart`) belong to other events (amendments A2, A3).

What is going on (measured with `17` to `20`): the files consist of production jobs of about 900 consecutive events. Event number p carries parton record number p, but was really made from record number q, 3.3 to 3.9 times p, because Herwig throws away 70 to 74% of the input events when it merges matrix element and shower. The true record is still in the file only for roughly the first quarter of each job.

Repair (`21_repair_make.py`): for each job, find the increasing sequence q(p) that best lines up partons with generator jets in angle (a hidden Markov model, i.e. the most probable path through a table of match qualities). The parton pT is not used, so it is an independent test.

| Check | Herwig as stored | Herwig repaired | PYTHIA as stored |
|---|---|---|---|
| hardest parton within 0.25 of a generator jet (HT 200-300) | 2.7% | 81% | 93% |
| correlation of log pT, hardest parton against hardest jet | 0.003 | 0.70 | 0.83 |

- Events recovered: 26%, 28%, 27%, 25%, 23% in the five HT samples (together 1.06M of 4.02M events).
- Control with known truth: PYTHIA files damaged in the same way and repaired by the same code. 0.2% of the pairs are wrong. For Herwig the model itself estimates 3 to 4% wrong pairs, 0.3 to 0.4% if only sure pairs (probability above 0.95) are kept.
- Control on the physics result: the damaged-and-repaired PYTHIA gap differs from the stored one by +0.0004 ± 0.0004 on average (60 to 400 GeV). The largest single-bin shift is -0.0038, just inside the limit of 0.004 set in A3. The label is therefore used.
- The recovered quarter is close to a fair sample: its all-jet response differs from that of all Herwig events by at most 0.0013 in any bin from 60 to 550 GeV (chi2 16 for 8 bins, so a small bias of order 0.001 is not excluded).

**How often does `partonFlavour` agree with the matrix-element label?** (jets with generator pT above 60 GeV, |eta|<1.3, `23_agree.py`, `results/label_agreement.json`)
| | PYTHIA as stored | PYTHIA damaged and repaired (same matching as Herwig) | Herwig repaired |
|---|---|---|---|
| jets with a matrix-element parton within 0.25 | 96.1% | 96.0 ± 0.1% | 83.6 ± 0.1% |
| light quark (u, d, s) called light quark | 97.4 ± 0.1% | 97.4 ± 0.1% | **0%** |
| gluon called gluon | 93.3 ± 0.1% | 93.3 ± 0.1% | **0%** |
| light quark called gluon / gluon called light quark | 0.3% / 0.4% | 0.4% / 0.4% | 0% / 0% |
| jets called light quark that are light quark | 98.8% | 98.7% | no such jets |
| jets called gluon that are gluon | 99.9% | 99.9% | no such jets |

The Herwig zeros are not a disagreement about physics: the branch is empty. Any test that needs `partonFlavour` in Herwig cannot be done with these files. In PYTHIA the light/gluon confusion is below 1% in all bins up to 550 GeV; the gluons that are "lost" are called c or b after a gluon splits into heavy quarks (6% at 60-100 GeV, 11% at 300-550 GeV).

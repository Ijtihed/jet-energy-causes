# A lost label, restored by an agent
**Problem.** To compare gluon jets in two programs one must know which jets are gluon jets. In the public Herwig 7 multijet files (for example records 63109 and 63116) `partonFlavour` is 0 for every jet, and the stored list of matrix-element partons belongs to another event. The hardest parton lies near a jet in 2.8% of the events, as for random directions.

**What the agent had to do.** Its task was a table of the response by flavour. It had written down which label it would use. The table came out with 99% "undefined" jets. It then
1. compared the momentum of the Z boson in the parton list and in the event (correlation -0.004 in Herwig, 0.955 in Pythia) and concluded that the list is from another event,
2. used the mass of the lepton pair as a fingerprint and found that the right list is stored further down in the same block, for a part of the events,
3. worked out the pattern: event p of a job was made from input event q(p), 3.3 to 3.9 times p, because the merging throws away 70 to 74% of the events,
4. wrote the repair as a most probable path through all (p, q) and used only angles, so that momentum is left as a check,
5. damaged Pythia files on purpose in the same way and repaired them with the same program.

Its own rule said: use the repaired label only if it works for 90% of the events. It works for 28%. The agent wrote this down, changed the rule before any response number was seen, and stated why (`AGENT_REPORT.md`, amendment A3).

| Check | As stored | Repaired |
|---|---|---|
| hardest parton near a jet, Herwig (Pythia as stored: 93%) | 2.7% | 81% |
| correlation of parton and jet momentum, not used in the repair (Pythia: 0.83) | 0.003 | 0.70 |
| wrong pairs in Pythia files damaged on purpose | | 0.2% |
| wrong pairs in Herwig, estimate of the model | | 3 to 4% |

**What it made possible.** The gluon result (case 10). There 99.99% of the jets were found again in other files, and the response of the restored events agrees with that of all Herwig events within 0.07 +- 0.04%.

**What is not new.** The storage bug is known in CMS ("Herwig 7 Tutorial", D. Stafford, https://indico.cern.ch/event/1375252, slide 8). I found no public repair.

**Try it:** `python -m jetscope.restore_label` damages made-up events in the same way and restores them (10 seconds). The program for the real files is `agent_script_as_run.py`; it needs the downloaded files.

**The repaired label failed one of my limits.** For an earlier test (K3) I had asked that the share of jets near a parton agrees between the programs within 5 points. It is 84% in Herwig after the repair and 96% in Pythia. That test was stopped. Case 10 uses the label with other checks.

**Limits.** One agent, one run. No fixed program was tried on this problem, so it is an example, not a measurement of what agents add.

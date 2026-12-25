# What is proved, and what that is worth

Lean 4 with Mathlib, both pinned (`lean-toolchain`, `lakefile.toml`, `lake-manifest.json`). No `sorry`, no axioms of my own: every theorem rests only on `propext`, `Classical.choice` and `Quot.sound`, the usual base of Mathlib. `JetFormal/Axioms.lean` prints this at every build.

**No proof here says anything about real detectors.** The proofs are about the logic and the arithmetic of the method, and about a model of one piece of CMSSW code. Whether a model fits the code or the data is a question for tests. The tests that tie each proof to the program are named below. Most of the theorems are short. Their use is that they force a statement to be exact: one sentence of the first draft did not survive (section 2).

| | Question | Answer | Tied to the program by |
|---|---|---|---|
| 1 | Can tables alone show that a part is a fault? | **No.** The same events, simulated again, can | the rule that a new simulation or a measurement decides; case 2 |
| 2 | Does "kaons make −0.5%" mean something? | Only together with the particles they replace | `python -m jetscope.identify`, `tests/test_identify.py` |
| 3 | When, and how much, is momentum counted twice? | Exact formula for every decay tree | 522,729 trees and 360 outcomes of real CMSSW, `python -m jetscope.handover` |
| 4 | Are the error bars right? | For means exactly, for the rest see the test | `verify/calibration.py` |

## 1. What a comparison can show, and what decides (`JetFormal/Decide.lean`)
A program is a probability law on the contents of jets. A detector is a kernel: for every content, a law of the measured response. The response may be any function of the content.

| Theorem | In words |
|---|---|
| `open_part_eq` | What stays open after the content is matched is exactly the mean, over the jets of Herwig, of how differently the two chains answer to the same content |
| `open_part_zero`, `open_part_shows_a_difference` | Same detector and everything written down: nothing stays open. So an open part shows that the chains differ, or that the tables miss a property |
| `open_part_le` | Its size is at most the largest difference of the two chains |
| `fault_or_hidden` | **Which of the two it is, the tables cannot say.** For any two programs and any two detectors there is a single detector and one hidden mark of the jets that give exactly the same tables. No calculation, by a person, a program or an AI, gets around this |
| `same_events_decide` | If the same events go through the chain twice with one setting changed, and the means differ, then the setting did it. No hidden property of the events can |

**Why it matters.** This is the reason for the rule that no result counts because an AI said so. The kaon fault was a suspect until the same events were simulated again (case 2). For the parts from particle content, a measurement has to decide.
**Not shown.** The proof of `fault_or_hidden` uses the crudest hidden mark, "made by Herwig". Whether a mark is plausible in physics is not a question for a proof.

## 2. Which parts of the split mean something (`JetFormal/Split.lean`)
The momentum shares of a jet add up to one. So every slope can be moved by the same number without changing any prediction.

| Theorem | In words |
|---|---|
| `same_predictions_iff` | Two linear models agree on every possible jet exactly if they differ by such a shift. There is no other freedom |
| `total_invariant` | The sum of all content parts does not depend on the shift |
| `part_arbitrary` | A single part can be given **any** value by a model with the same predictions. "The kaon part" alone means nothing |
| `replacement` | What does mean something is an exchange: momentum taken from charged pions and given to kaons |
| `group_identified_iff` | A group of species has a part of its own exactly if its summed share is the same in both programs |
| `baseline_total` | Leaving one species out of the fit, as the program does with charged pions, keeps the total |
| `total_le_movement`, `movement_min_at_baseline` | The sizes of the parts add up to at least the size of the total, and the smallest sum is reached with one of the species as the zero point. So "large parts cancel" can be checked by trying each species once. This holds for one fit; relative to the reference, where every flavour has its own fit, the program tries more zero points and claims only what it tried |
| `rest_le` | If both programs pass the same detector and the linear form misses the mean response by at most ε, the rest is at most 2ε |

**Why it matters.** The first draft said "kaons −0.53%" without saying that charged pions take their place. With hyperons as the zero point the same data give +0.29%. The table now names the zero point.
**Assumptions.** The response is linear in the shares; the shares are not negative and add up to one. The program fits two more terms that are not shares (number of particles, hardest particle); the shift does not touch them. Shares are cut at the edge of the jet, so in the data they add up to one only on average: `tests/test_identify.py` checks the theorems on the real tables.
**Not shown.** That the response is linear. Below 100 GeV it is not (case 16). The table has a column for what the straight lines miss, and its full size is in the errors.

## 3. When particles are simulated twice (`JetFormal/HandOver.lean`)
A model of the loops in CMSSW that hand the generated particles to the detector simulation (`Generator::HepMC2G4`, `Generator::particleAssignDaughters`), for decay trees of any size.

| Theorem | In words |
|---|---|
| `Tree.given_eq` | **What arrives is what was made, plus the copies.** Every decayed particle of unknown status whose mothers, back to a far decay, all have a known status arrives a second time, with everything it holds. Nothing else is counted twice and nothing is lost |
| `Tree.made_le_given` | Momentum is never lost, only added |
| `Tree.given_of_near` | Without a decay beyond the cut (2.9 cm) nothing is counted twice, whatever the status codes are |
| `Tree.given_of_known` | **The repair is right:** if every decayed particle has a known status, the detector gets exactly what was made. This is what the setting `FixOfFinalStateRadiation` does for status 11 |
| `given_far_unknown` | The case of the project: a far decay with one daughter of unknown status. The momentum of this daughter arrives exactly twice |

**Why it matters.** The first draft called it a fault of kaons. An agent then saw in the data that other hadrons are copied too (case 2). The formula shows why: it takes a far decay and an unknown status, and kaons are not special. It also says that the repair has no side effect in this model.
**Assumptions.** Parents come before their daughters in the event record. Not in the model: fiducial cuts, exotic particles, the very forward region, a decay exactly at the cut.
**Model and code.** This is the weak point of such a proof, so it is checked in three ways:
1. `python -m jetscope.handover` holds a line-by-line transcription of the CMSSW loops, with their marks, and compares it with the model and the formula on all 522,729 decay trees up to depth three with one or two daughters. No difference.
2. The same command compares the model with **real CMSSW**: 40 hand-made decays in nine versions of the code, 360 outcomes. No difference.
3. `JetFormal/Cases.lean` holds 361 of these trees and the 40 real outcomes, and Lean evaluates its own definitions on them. The build fails if one is wrong.

**Not shown.** That Geant4 answers with 0.925 of the momentum for the second copy. This is measured (case 2). That the public samples were made with the faulty version. This follows from the data (cases 2, 8 and 18).

## 4. The error bars (`JetFormal/Errors.lean`)
Every error comes from leaving out one of 40 blocks of events at a time.

| Theorem | In words |
|---|---|
| `mean_without` | Leaving out blocks does not move the mean |
| `jackknife_eq` | For means, the formula in the program equals the textbook error of a mean, and for two numbers their covariance |

**Not shown.** That this holds for the numbers of the table, which are not simple means. That is tested: `verify/calibration.py` compares one program with itself, where every part has to be zero within its error.

## Build
Needs [elan](https://github.com/leanprover/elan) and about 12 GB of disk for Lean and Mathlib.
```
cd formal
lake exe cache get
lake build JetFormal JetFormal.Axioms
```
Last build: 2026-12-25, Lean 4.37.1, Mathlib v4.37.1, no error. The hand-over file takes about a minute, the others less. Afterwards `lake env leanchecker JetFormal.Split` (and the same for `Decide`, `Errors`, `HandOver`, `Cases`) read the compiled proofs and sent them through the kernel of Lean a second time, no error. [BUILD.txt](BUILD.txt) has the output of both, with the axioms of every theorem, for readers who do not want to install 12 GB.

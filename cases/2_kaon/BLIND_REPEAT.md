# Independent blind repeat: neutral kaons and jet response, Herwig 7 against Pythia 8

**Answer.** There is a large effect, only in Herwig, starting at 2.90 cm. When a neutral kaon is produced farther than that from the detector axis, the reconstructed jet is too high by about one extra copy of the kaon's momentum. The generator jet is correct. The effect is not special to kaons: other particles that Herwig stores with status code 11 (its label for "decays further") do the same.

**Blindness and timing.** Definitions, primary number and the meaning of "effect" were written at 13:10:59 on 24 Dec 2026 (`I_files/PREREG.md`). Work stopped at about 13:15 and resumed at 15:37; no response had been computed. The analysis code was tested on randomly permuted responses (all slopes zero) and with an artificial kaon loss (found, at 2.9 cm), then frozen at 15:46:59 (hash in the same file). First look at real responses: 16:12:41. Numbers final: 16:45:35. Web reading only after that. Known beforehand: I remembered 2.9 cm as a CMS simulation setting, and had seen that K0 have status 11 in Herwig and 2 in Pythia. All tests were two-sided.

## Definitions
- **Jets:** generator jets, pT > 60 GeV, |eta| < 2.4, with a b or c hadron (pT > 5 GeV) within 0.4. Reconstructed jet: nearest within 0.2. R = reconstructed pT / generator pT, 0 < R < 2.
- **x** = summed pT of K0 (id +-311) within 0.4 of the jet axis / generator jet pT. **r** = distance of the K0 production point from (0,0) in the transverse plane, in cm.
- **A jets:** K0 at r = 1.0 to 2.9 cm and none at 2.9 to 15. **B jets:** at least one K0 at 2.9 to 15 cm.
- **Slope b** = change of R per unit x, after subtracting the mean R of jets without displaced K0 (same sample, flavour, pT bin). b = 0: no dependence. b = +1: one extra kaon. b = -1: one lost kaon.
- **Primary number:** DD = (b_B Herwig - b_B Pythia) - (b_A Herwig - b_A Pythia). "Effect": above 4 sigma, above 0.15, same sign in both HT samples. "No effect": |DD| + 2 sigma < 0.15.
- **Errors:** 1000 bootstrap samples over events (400 for top pairs). Ten separate event blocks give similar errors (0.012 to 0.014, against 0.010 to 0.016).
- **Bookkeeping checks:** files 63124 index 1-11, 63137 index 11-24, 63126 index 3-7, 63139 index 3-8, no piece read twice. K0 parents are mainly D, K* and B. My flavour label agrees with the stored one in 99 % of jets. Prompt particles sit at r = 0.19 cm (the beam is off centre), so positions are in cm. Each class holds 1.01 to 1.05 jets per event, and errors resample whole events. At most 0.3 % of A and B jets have no match.

## Primary result
| Sample (events Herwig / Pythia) | b_A Herwig | b_A Pythia | b_B Herwig | b_B Pythia | DD |
|---|---|---|---|---|---|
| **Both HT samples** (255,546 / 220,000) | -0.009 +- 0.010 | -0.037 +- 0.010 | **+0.957 +- 0.017** | -0.029 +- 0.014 | **+0.958 +- 0.026** |
| HT 500-700 (63124 / 63126) | -0.035 +- 0.016 | -0.060 +- 0.017 | +0.941 +- 0.031 | -0.024 +- 0.025 | +0.940 +- 0.047 |
| HT 700-1000 (63137 / 63139) | +0.010 +- 0.012 | -0.019 +- 0.014 | +0.965 +- 0.020 | -0.030 +- 0.017 | +0.966 +- 0.031 |
| Top pairs (68046 / 67992) | -0.087 +- 0.007 | -0.089 +- 0.008 | +0.744 +- 0.085 | -0.066 +- 0.018 | +0.807 +- 0.088 |

By my own rule this is an "effect" (37 sigma). In B jets the mean R is 1.163 in Herwig and 0.980 in Pythia. Below 2.9 cm I see no difference: +0.027 +- 0.015 (multijet) and +0.003 +- 0.011 (top pairs), so less than about 0.06 of a kaon at 2 sigma.

The top-pair error is dominated by one jet with x = 2.83, whose K0 belongs to a neighbouring jet. Without it the Herwig slope is 0.84. The median-based slope gives DD = 0.932 +- 0.026.

## Where in r (slope through zero, multijet)
| r in cm | 1-1.5 | 1.5-2 | 2-2.5 | 2.5-2.9 | 2.9-3.3 | 3.3-4 | 4-5 | 5-7 | 7-10 | 10-15 |
|---|---|---|---|---|---|---|---|---|---|---|
| Herwig | -0.05 | -0.05 | -0.04 | -0.01 | **+0.99** | +0.95 | +0.93 | +0.94 | +0.97 | +1.00 |
| Pythia | -0.08 | -0.06 | -0.04 | -0.02 | -0.08 | -0.04 | -0.07 | -0.03 | -0.02 | -0.01 |

Errors are 0.01 to 0.04. A step fit that was not told about 2.9 finds 2.9 cm, with a 95 % bootstrap interval no wider than its 0.1 cm step, in both multijet and top-pair events. A finer follow-up puts the step between 2.88-2.90 cm (-0.09 +- 0.11) and 2.90-2.92 cm (+0.83 +- 0.07). Pythia has no comparable step.

## Controls: is it only neutral kaons?
- **Charged kaons** (main control): DD = -0.083 +- 0.036; in jets without displaced K0, -0.024 +- 0.037. Charged pions: -0.010 +- 0.027. K_S stored without a K0 parent: -0.01 +- 0.13. All clean. Lambda: -0.08 +- 0.31, too few to say anything.
- **K\* mesons failed my "clean" rule** (DD = +0.276 +- 0.036). They decay to K0; without displaced K0 in the jet it is +0.012 +- 0.047.
- **A small rest remained:** Herwig jets with other decay products beyond 2.9 cm and no K0 were 0.010 +- 0.003 higher than Pythia.
- **Follow-up, not planned in advance:** other Herwig hadrons with status 11, mostly rho-type mesons, also give **+0.938 +- 0.035** beyond 2.9 cm (227 jets) and +0.053 +- 0.017 below. Without these jets the rest vanishes (0.012 against 0.013). So the trigger is the status code together with the radius, not the kaon.

## Reconstructed jet or generator jet?
- **Balance against the other generator jets.** The slope of generator jet / recoil differs between the programs by +0.030 +- 0.027; that of reconstructed jet / recoil by **+0.965 +- 0.035**. If the generator jet were missing the kaon, the first number would be about -1.
- **Bookkeeping:** the final generator particles add up to the generator jet (difference +0.009 +- 0.012), and over 99 % of K0 have exactly one K_S or K_L among them, in both programs.
- **Extra energy in the detector:** it appears as neutral hadrons (+0.71 +- 0.04) and photons (+0.24 +- 0.03), not as charged hadrons (-0.02 +- 0.03).
- **Subtracting one kaon momentum** in Herwig brings B jets from +0.178 to -0.013 (Pythia -0.011).

The fault is therefore in the simulated event that the reconstructed jet is built from. In top pairs the recoil check is weaker, probably because of neutrinos (+0.65 +- 0.07 reconstructed, -0.14 +- 0.06 generator).

## Confounders (multijet DD)
| Test | DD | Test | DD |
|---|---|---|---|
| matching 0.4, no R window | 0.949 +- 0.034 | b jets / c jets | 0.971 / 0.970 (+- 0.04) |
| 0.5 < R < 1.5 | 0.831 +- 0.025 | low / high pileup density | 0.894 / 1.024 (+- 0.04) |
| pT > 100 GeV | 0.972 +- 0.026 | isolated jets | 0.953 +- 0.029 |
| central / forward | 0.934 / 1.046 (+- 0.03/0.05) | heavy hadron as direct parent | 0.931 +- 0.032 |
| pT spectrum reweighted | 0.956 +- 0.026 | kaon pT below / above 24 GeV | 0.80 +- 0.11 / 0.98 +- 0.03 |
| median slope | 0.935 +- 0.023 | becomes K_S / K_L | 1.02 / 0.89 (+- 0.04) |
| slope through zero | 0.976 +- 0.015 | all species fitted together | 0.953 +- 0.019 |

None of them removes the effect. Flight distance alone is excluded by charged kaons and pions from the same decays. Soft kaons give less than one, which probably explains part of the lower top-pair value.

**Size for all jets:** about 9 % of b jets and 3 % of c jets in the Herwig multijet samples have such a kaon. It raises mean R by about 0.014 (b) and 0.007 (c), and by 0.005 for b jets in top pairs. For multijet b jets it reverses the comparison: Herwig 0.992 against Pythia 0.986 as stored, 0.978 against 0.986 after subtraction.

## Interpretation (read after the numbers were final)
I read `SimG4Core/Generators/src/Generator.cc` and `g4SimHits_cfi.py` in the public CMSSW branch 10_6_X at 16:45. The radius setting `RDecLenCut` is 2.9 cm. A heavy hadron decaying beyond it is passed to Geant4 with its decay products attached. The code follows further decays only for status 2, and marks only those products as used. A K0 with status 11 is attached and decays again in Geant4, while its K_S or K_L from the generator is not marked and is added a second time. This fits the results above, but it is my reading of the code; I did not run it.

## What went wrong or was changed
- The pileup record could not be read, so I used the energy density rho (decided before any result).
- Parent links sometimes failed to read and were silently set to zero. I stopped, made this fatal and restarted; all pieces kept have parent links.
- Final event counts exceed 100,000 because running files were allowed to finish.
- The K\* veto, fine radius scan, status-11 test, subtraction and one-jet check were done after seeing the main result.

## Not tested
Light-quark jets; other Herwig samples; the exact software release used in production; the doubled kaon directly in simulated tracks (not stored in MiniAOD); real data.

Scripts and logs: `agents_raw/I_files/` (main logs `ana_qcd.log`, `ana_tt.log`, `follow_*.log`, `st11ana.log`).

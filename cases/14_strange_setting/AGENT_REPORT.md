# From the report of the agent (excerpt, unchanged; FACT and INFERENCE are its own labels)

The task was to check whether the settings order of case 7 and its effects are known. Everything below was read, not run.

- FACT: **the block does not restore 7.1 hadronisation.** Tune-Q2.in is a later refit (arXiv:1904.11866, parameter table):

| | alpha_S | pTmin | ClMaxLight | PwtSquark | PwtDIquark | ClMaxBottom | PSplitBottom |
|---|---|---|---|---|---|---|---|
| 7.1 default (used by CH3) | 0.1262 | 1.223 | 3.003 | 0.666 | 0.439 | 3.911 | 0.531 |
| Tune-Q2.in | 0.1244 | 1.136 | 3.141 | 0.737 | 0.383 | 2.900 | 0.365 |

## 6. Strangeness and b baryons at the Z pole

- **Excess for CH3 or Tune-Q2 in 7.2: NOT FOUND** in the 7.2 and 7.3 release notes, the tune papers, the CH3 paper, the Herwig 7 manual (arXiv:2512.16645), INSPIRE, or GitHub.
- **PARTLY KNOWN, the cause.** FACT: arXiv:1811.10336 fitted strangeness separately. LEP wants gluon-splitting weight 0.24 with cluster weight 0.53 (or 0.19 with 0.69). LHC wants 0.95 with 0.05. "clearly different parameter values are preferred at LHC and LEP". The CMS block runs 0.824 with 0.737: both high. INFERENCE: this predicts too many strange hadrons at the Z pole, as you see.
- FACT, independent check of the default (mcplots.cern.ch, Herwig **7.2.1** default against DELPHI 1996, per event):

| | K+- | K0 | K*+- | phi | Xi- | Lambda_b |
|---|---|---|---|---|---|---|
| DELPHI | 2.42 +- 0.13 | 2.12 +- 0.06 | 0.78 +- 0.08 | 0.086 +- 0.018 | 0.0238 +- 0.0024 | 0.031 +- 0.016 |
| Herwig 7.2.1 default | 2.29 | 2.26 | 0.81 | 0.067 | 0.0162 | 0.061 |

  This supports "default close to the kaon data". But Xi- is too **low** by a third. mcplots has no Tune-Q2 or CH3 curve.
- **b baryons may be high already in the default.** INFERENCE: 0.061 Lambda_b per event, divided by about 0.43 b hadrons per event, is about 14%. So do not blame all of your 19.7% on the CMS block. FACT: arXiv:2006.16251 found Herwig 7.2 agrees with f(b to Lambda_b) = 0.1 +0.04 -0.03 "within 1 sigma". FACT: in arXiv:1904.11866 the q2 scheme has the worst "bottom" chi2 of the four schemes (6.49 against 4.12 for dot product + veto); b-baryon rates are not discussed.

## 7. Gluon to strange pairs, 7.1 against 7.2

- FACT: 7.1 `Hadronization.in` has no such line and the code default is `ud`. arXiv:1811.10336: "In default Herwig, there is no g to s sbar option."
- FACT: 7.2 release note (arXiv:1912.06509): "Additionally we allow non-perturbative g to s sbar splitting for an additional source of strangeness."
- FACT: Herwig commit `31356e34` (2019-09-17, "Change default tuning parameters.") added `PartonSplitter:SplitPwtSquark 0.824135` and `PartonSplitter:Split uds`, and **in the same step cut PwtSquark from 0.700 to 0.291717**. These values are in the 7.2.2 source.
- FACT: Tune-Q2.in was last changed on 2019-04-29, before that commit. It sets PwtSquark back to 0.737 and says nothing about PartonSplitter. The paper's table has no gluon-splitting weight either. INFERENCE: it was fitted with the splitting off.
- FACT: the CMS block has no PartonSplitter line. So strange pairs come from both sources at full strength. INFERENCE: this is a defect of the Herwig 7.2 snippet itself, which CMS inherited; it affects **both** block orders and probably anyone using the Tune-*.in files of 7.2. A test: add `set /Herwig/Hadronization/PartonSplitter:Split ud` and repeat the Z-pole run.


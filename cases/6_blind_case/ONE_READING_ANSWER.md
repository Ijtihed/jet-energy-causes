# Case 6b, one-shot answer

**1. Same treatment or fault?**
No evidence of a fault. The unexplained part is +0.33 +- 0.15 % for gluon jets (2.2 sigma) and +0.05 +- 0.10 % for light quarks. b jets agree (+0.02 +- 0.08 %), the tails agree, and raw and calibrated response shift alike. Kaon and baryon counts differ; if these are generator-level columns (INFERENCE), detector simulation cannot cause that. Not proven: a gluon-only effect of about 0.6 % still fits, and the printout warns that a fault and hidden content look the same.

**2. Share from particle content (gluon jets)**
+0.77 +- 0.08 % of +1.10 +- 0.18 %, about 70 +- 10 % (my error propagation). A's slopes give +0.76.

**3. Causes (all INFERENCE)**
Sample a has fewer kaons (-3.8 %) and baryons (-3.2 %) and more particles below 0.5 GeV (+2.4 %). No total-multiplicity or b-jet change is listed. This looks like one generator with changed string settings, not a new shower.

1. **40 %: colour reconnection model.** Pythia 8, a = QCD-inspired reconnection (`ColourReconnection:mode = 1`, like CMS tune CP5-CR1), b = default CP5. From memory, that tune also lowers `StringFlav:probStoUD` (0.217 to 0.20) and `probQQtoQ` (0.081 to 0.078), giving fewer kaons and baryons. If the events are top pairs, quark jets from W decays and b jets are largely shielded from reconnection and gluon jets are not, matching the order g > uds > b. Against it: junctions add baryons, the opposite sign.
2. **20 %: string flavour settings only**, same reconnection: lower `probStoUD` / `probQQtoQ` in a, or rope hadronisation in b. Weakness: I would expect more similar shifts in quark and gluon jets.
3. **17 %: different hadronisation model**, a = Pythia 8 (string), b = Herwig 7 (cluster). The sign and size for gluon jets fit, but I would expect larger differences in multiplicity and b jets.

Remaining 23 %: gluon-move reconnection or early resonance decays 8, final-state shower alpha_s 5, simulation or reconstruction 5, other 5.

**4. Test separating 1 and 2**
Generator-only runs from b's settings: (i) change only the reconnection mode, (ii) change only the `StringFlav` values. Compare kaon and baryon shares in gluon, uds and b jets, multiplied by the response slopes.
With the existing samples: compare the relative kaon shift in gluon and uds jets at equal momentum, and particle yields outside jets. Equal shifts and unchanged yields outside jets favour 2. A clearly larger gluon shift with changed yields outside jets favours 1.

**5. What I do not know**
- The generators, tunes, collision process, or which sample is the default.
- Kaon and baryon shifts per flavour: the second printout mixes all flavours.
- Whether the 2.2 sigma remainder is real, a fault, or content missed by the six features.
- Whether my remembered tune values are exact.
- The size of the reconnection effect on gluon response; I argued only direction and pattern.

**Blindness note:** my session context included a project memory line about an earlier finding on Herwig 7 kaons. I did not use it, but this answer is not perfectly blind, especially for cause 3.

# C1d. Does the same CMSSW setting also remove the copies of the other hadrons?

Written 2026-12-25 after K5b (committed before the files are read for this question).

K5b takes the other hadrons with status 11 to be simulated twice like the kaons. That rests on a slope seen by the blind repeat (0.938 +- 0.035), not on an intervention. The same-events files of C1b hold the answer: the same Herwig events with `FixOfFinalStateRadiation` off and on.

**Known before:** the kaon result of C1b on these jets (slope 0.906 +- 0.039) and that jets without a far kaon move by +0.9 +- 1.2%. Nobody has looked at the other hadrons in these jets. The events were picked for a far kaon, so jets with other hadrons are few.

**Quantities.** Jets as in C1b (b and c, 100 to 1000 GeV, |eta| < 1.3, reconstructed in both arms). m = summed pT of hadrons (code above 100, not K0) with status 11 made at 2.9 to 15 cm within 0.4 of the jet, without an ancestor of that kind, divided by the jet pT. x = the far kaon share of C1b, without kaons below such a hadron. D = response off minus on.
**Fit:** D = a + b x + c m, all jets at once. Errors: bootstrap over hard events, as in C1b.

**Rule for c**
- TOO FEW: fewer than 20 jets with m of at least 0.03, or an error of c above 0.3. Then only the number is reported.
- SWITCHED OFF TOO: c between 0.5 and 1.3 and more than 3 errors above zero.
- NOT: c below 0.4 with an error below 0.2.
- Otherwise UNCLEAR.
**Prediction:** c = 0.9, the same as for kaons.

**Dry run first**, with the real x and m but made-up responses (copy, no copy). It must return SWITCHED OFF TOO and NOT, or TOO FEW if the jets do not suffice.

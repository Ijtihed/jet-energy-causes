# Case 1, single-shot answer

Source for all numbers: `blind/case1_oneshot_input.md`. Items marked INFERENCE are my reading or general knowledge, not in the file.

**1. Same treatment, or a fault?**
No fault is shown, and equal treatment is not proven.
- Light-quark jets: after content is accounted for, +0.05 +- 0.10 % is left, which is compatible with zero.
- b jets: the total is +0.02 +- 0.08 %, so a calibration shift common to all jets is disfavoured. No content split is printed for b jets, so two effects could cancel there.
- The slopes of A and of B give the same content part (+0.76 and +0.77 for gluon, +0.22 and +0.23 for light quarks). The tested features therefore act alike in both samples, at least summed together.
- Gluon jets: +0.33 +- 0.15 % is left, 2.2 standard deviations, in one of two flavours split. That is a hint. The printout itself says a fault and a hidden content difference look the same here.

I would not report a fault on this evidence.

**2. How much of the gluon difference is content?**
+0.77 +- 0.08 % out of +1.10 +- 0.18 %, or **70 +- 10 %** (statistical only; the error on the share is my propagation, treating the content and unexplained errors as independent). This covers only the six tested features and relies on the slope model. Untested features could move the share either way.

**3. Mechanisms for the total difference** (INFERENCE; rough probabilities of being the main cause)
1. **Different shower and hadronisation model (another generator), 55 %.** It changes the number, hardness and species of particles in a jet. A large gluon shift, a small light-quark shift and almost none for b is the pattern I would expect.
2. **Same generator, different settings, 27 %**: final-state radiation strength, colour reconnection or underlying event.
3. **Different event mix or selection, 11 %**: momentum or angle spectrum, nearby jets, pileup, or the gluon label. Weakly disfavoured: the gluon to light-quark jet count ratio agrees (0.452 and 0.446, about 1.5 % relative error), and pileup should also move b jets.
4. **Detector simulation or reconstruction difference as the main cause, 7 %.** It would have to spare light-quark and b jets and leave the slopes equal. As a contributor to the +0.33 % remainder only, I give it about 15 %; a fluctuation or untested content is more likely.

**Test to separate 1 from 2:** use generated particles only, no detector. In gluon jets of equal generated momentum, compare the baryon-to-pion and kaon-to-pion ratios at fixed particle momentum fraction, next to particle multiplicity and jet width.
- Species ratios differ, also in light-quark jets: favours 1.
- Only multiplicity and width differ, and one radiation-strength variation reproduces the gluon, light-quark and b shifts together: favours 2.
- Caveat: some colour-reconnection settings also change baryon rates, so that variant needs its own check.

**Test for a fault (separate question):** compare the response of single matched particles of the same species, momentum and distance from the jet axis in a and b. A fault survives this matching; a content difference does not.

**4. What cannot be decided**
- Whether the gluon remainder is a fluctuation, untested content or a small fault.
- Which particle species or feature drives the content part: the printout gives no breakdown.
- Which generator or setting differs, and which sample is closer to real data.
- Whether b jets hide cancelling effects.
- Anything outside central jets of 50 to 300 GeV.

**Blinding note:** my session's automatic notes included one line about an earlier finding in this project (a kaon simulation fault in one generator). I did not use it, but this answer is not strictly blind.

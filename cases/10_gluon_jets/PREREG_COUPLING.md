# R7. How much does the different strong coupling matter inside jets?

Written 2026-12-24 (time: see commit), before any event is generated.

**Why.** T3 found that the public Herwig multijet samples run with a shower coupling of 0.1244, the top-pair and Z + jet samples with 0.118. The flavour comparison in multijet events (records 63116, 63076) and the reference (Z + jet) therefore differ in this setting. This must be stated, and its size measured.

**Test.** Herwig 7 (CMSSW_10_6_30_patch1), plain 2 to 2 jet production at 13 TeV, hard scale 80 to 300 GeV, no detector. Three settings:
- T: order of blocks as in the top-pair request (coupling 0.118),
- M: order as in the multijet request (coupling 0.1244 and the other changed settings listed in RESULT_T3),
- C: as M, with the coupling alone set back to 0.118 at the end.
Generator jets (anti-kT 0.4, central, 50 to 300 GeV) are described by the same 55 content terms and the far-kaon share as in R4. The change of the mean response is the change of the terms times the slopes of the Pythia multijet sample 63118 (and of Herwig 63116 as a check), at equal momentum spectrum. b jets and light jets.

**Reported:** M minus C (coupling alone), M minus T (all settings), for b, light, b minus light: change of response through content; ratio of the far-kaon share.
**Rule.** NEGLIGIBLE if the change of b minus light from M minus T is below 0.1% or below 2 errors with an error below 0.1%, and the far-kaon share changes by less than 10%. RELEVANT if it is above 0.1% by 2 errors or the far-kaon share changes by more than 10% (2 errors). Otherwise UNDECIDED. If RELEVANT, the size is given next to every multijet number of the proposal.
**Limit known now:** plain 2 to 2 production without merging; the response itself is not simulated.

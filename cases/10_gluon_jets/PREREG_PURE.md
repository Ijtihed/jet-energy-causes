# R8. Pure gluon jets from scratch: is the cancellation real?

Written 2026-12-25 (time: see commit), before any event of this test is generated.

**What was found by looking (R6, `r6_species.py`, no rule beforehand).** In gluon jets of the public multijet samples Herwig 7 has 41 to 44% more kaons and 31% fewer protons and neutrons than Pythia 8 (ratios of the momentum share: K0_L 1.412 +- 0.009, K+- 1.439 +- 0.007, p 0.695 +- 0.007, n 0.692 +- 0.007). In quark jets the ratios are 1.19, 1.15, 0.92, 0.99. Through the slopes of the response this gives -1.10% (kaons) and +0.69% (protons and neutrons) for gluon jets, -0.41% and +0.03% for quark jets. So the small total for gluon jets is the sum of two large parts of opposite sign.

**What could be wrong.** (1) The gluon label in Herwig is a repaired one. (2) The Herwig multijet sample runs with a shower coupling of 0.1244.

**Test.** Generator only, no repair: Herwig 7 with the CMS settings, coupling 0.118 (T) and 0.1244 (M), and Pythia 8 CP5, each with gg to gg only and with quark-quark scattering only, hard scale 80 to 300 GeV. All central jets of 50 to 300 GeV without b or c hadron count as gluon (or quark) jets. Same columns, momentum spectrum of the gluon jets of R6.

**Predictions** (Herwig T over Pythia, ratio of momentum shares):
- gluon jets: K+- between 1.33 and 1.53; protons between 0.62 and 0.77;
- quark jets: K+- between 1.05 and 1.25; protons between 0.85 and 1.05;
- coupling: M against T changes each ratio by less than 0.05.
**Response through content** (slopes of Pythia gluon jets of R6): kaon part of gluon jets below -0.8%, proton and neutron part above +0.45%.

**Rules.** CONFIRMED if all four ratios for T are in their windows and both parts pass. LABEL OR COUPLING PROBLEM if a gluon ratio is outside its window. If only a quark ratio fails: gluon part confirmed, quark part reported as different.

**Then, against measurements.** LEP experiments measured the kaon and proton content of gluon jets relative to quark jets. The published numbers are looked up *after* the generator runs are started and compared with what each program gives. Because the energies differ, this is a comparison with a caveat, no rule.

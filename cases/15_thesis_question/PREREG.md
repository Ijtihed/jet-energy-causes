# K5. Does the second kaon copy explain the open question in section 6.4.5 of Potrebko's thesis?

Written 2026-12-24 16:20, before any response in these samples was read by us.

The thesis (Riga 2025, private work of its author) finds: for generated b jets of 750 to 1000 GeV in the multijet slice HT above 2000 GeV, the median response in Herwig 7 grows with the transverse flight distance xT of the b hadron. "At 10 cm < xT < 20 cm, R is 6 % larger than at 0 < xT < 0.5 cm". In Pythia 8 it is almost flat. The author leaves the reason open and suspects the detector simulation or reconstruction. FACT (literature/thesis/README.md): that Herwig sample was simulated with CMSSW_10_6_17_patch1.

## Data
Public CMS MiniAOD, 2016: Herwig 7 record 63100 (all 488 875 events), Pythia 8 record 63104 (first 500 000 or so). Difference to the thesis: its Herwig slice is from the early part of 2016 (UL16APV), ours from the late part; its Pythia slice is from 2018. Same generator settings by name.

## Definitions, as in the thesis
Generator jet, 750 < pT < 1000 GeV. Final b hadrons (no b hadron among their daughters) within dR < 0.2 of it; at least one. xT = transverse distance from the b hadron's production point to its daughters' production point; with two or more, the one with the highest pT. Response R = pT of the nearest reconstructed jet (dR < 0.4) / generator jet pT, median. No other cut.
Bins of xT in cm: 0, 0.5, 1, 2, 2.9, 4, 7, 10, 20.
k = summed pT of K0 made beyond 2.9 cm within dR 0.4 / generator jet pT.

## Test
rise = median R(10 to 20 cm) / median R(0 to 0.5 cm) - 1.
- H = rise in Herwig as stored. P = rise in Pythia as stored. H' = rise in Herwig after R -> R - 0.925 k. The factor 0.925 is the result of K1b in other samples and is not fitted here.
- S = (H - H') / (H - P), the share of the extra rise that goes away.
- **Not reproduced** if H - P is below 3 points. Then stop.
- **Explains it** if S is between 0.75 and 1.25 and H' agrees with P within 1.5 points or 2 standard deviations.
- **Does not explain it** if S is below 0.25. Otherwise **part of it**, with the number.
Second look, reported but not decisive: jets with k = 0 only, no subtraction. Also the b-jet response ratio Herwig / Pythia for all xT.
Errors: bootstrap over events, 400 times.

## Dry run before Herwig is opened (Pythia only)
(a) Pythia with 0.925 k added must give "explains it". (b) Pythia with a rise of 0.5 points per cm of xT that has nothing to do with kaons must not give "explains it". If either fails, the rule is repaired first.

## Amendment 1 (2026-12-24 16:34, after the first dry run, before Herwig was read)
The first dry run FAILED: a rise that has nothing to do with kaons (case b) also got "explains it", because subtracting 0.925 k lowers the far bins whatever the cause. Case (a) passed: Pythia with a kaon copy added rises by +5.96 +- 0.57 %.
New condition. H0 and P0 are the rises among jets with k = 0 only, nothing subtracted. A kaon cause leaves these jets alone, any other cause does not.
- **Explains it**: the old conditions, and H0 - P0 within 1.5 points or 2 standard deviations of zero.
- **Does not explain it**: S below 0.25, or H0 - P0 above 0.75 (H - P).
- Otherwise **part of it**.
Dry run now has three cases: (a) copy, must give "explains it"; (b) unrelated rise, must give "does not"; (c) half a copy plus half of the unrelated rise, must give "part of it".

---

# K5b. Do the other hadrons with status 11 explain what K5 left over?

Written 2026-12-25 about 04:10, before any of these particles was read in these samples.

K5: kaons simulated twice make 77 +- 5% of the extra rise of the b-jet response with the flight distance (thesis, section 6.4.5). Jets without such a kaon still rise more in Herwig 7, by 1.51 +- 0.59 points. K5 named three candidates for the rest. The first is tested here: other hadrons that Herwig stores with status 11 and that are made beyond 2.9 cm, mostly rho-type mesons. In other samples the blind repeat found that they add 0.938 +- 0.035 of their momentum (`agents_raw/I_files/st11ana.log`), and C1a showed for kaons that the status code and the radius decide.

This is a second look at jets whose rest is already known. So a second set of jets, never looked at, is tested with the same rule.

## Quantities
Everything as in K5 (same files, same definitions, same 144 pieces).
- k = summed pT of K0 made beyond 2.9 cm within 0.4 of the jet / jet pT, as in K5.
- m = the same sum for hadrons (code above 100, not K0) with status 11 made beyond 2.9 cm, counted only when no ancestor made beyond 2.9 cm has status 11 (so a decay chain counts once, and a K0 below such a hadron is not counted twice: it leaves k in Herwig).
- Correction in Herwig: R - 0.925 (k + m). The factor is the one of K5, not fitted.

## Sets
- A: jets of 750 to 1000 GeV, the jets of K5.
- B: jets of 1000 to 1500 GeV in the same files. Never looked at for this question.

## Rule, the one of K5 with amendment 1, for A and for B
z = rise in Herwig jets with k + m = 0, minus rise in Pythia jets with k = 0.
- Not reproduced: H - P below 3 points.
- Explains it: share S between 0.75 and 1.25, corrected Herwig rise within 1.5 points or 2 errors of Pythia, and z within 1.5 points or 2 errors of zero.
- Does not explain it: S below 0.25 or z above 0.75 (H - P).
- Otherwise part of it.
The claim "kaons and other hadrons simulated twice explain the rise" needs "explains it" in A and in B. If only one passes, both are reported and the claim stays "most of it". Whatever comes out, the K5 verdict (kaons alone: part of it) stays in the record.

Checks: K5's numbers must come back from the new files for set A with m = 0. Also reported, not decisive: how much m adds to S; z with Pythia jets that hold the same kinds of hadrons removed too.

Prediction (INFERENCE): m is present in about one jet in ten without a displaced kaon and with a b hadron that flew far, and adds about 0.12 of response there. That is up to 1 point of the median. So z should fall from 1.5 to about 0.5 to 1.

# H5. The swap test in ordinary quark jets

Written 2026-12-25 (time: see commit), before any event of this test was generated. Reason: H4 ([PREREG](../22_swap/PREREG.md), [RESULT](../22_swap/RESULT.md)) tested two parts of the table in gluon jets, in events chosen for many kaons, neutrons or hyperons. A reader pointed out that this is an enriched sample. Quark jets were not tested at all, and every number in the table is relative to jets that are mostly quark jets.

**What is the same as in H4.** The three arms (base, K = neutral kaons handed to Geant4 as charged pions, N = neutrons and hyperons as charged pions), the changed `Generator.cc`, CMSSW releases, conditions, reconstruction, no pileup, 480 events in 24 blocks, the matching of jets, the measured number A = sum(P D) / sum(P^2) and its error (1000 draws of events), the line through zero.

**What is different.**
- **Events:** Pythia 8 CP5, `HardQCD:qq2qq`, pTHat 80 to 300 GeV (as in case 10 for quark jets), new random numbers.
- **No enrichment.** The first 480 events with at least one quark jet of 100 to 200 GeV, |eta| < 1.3. Nothing about the content of the jet is asked.
- **Quark jet:** an outgoing u, d or s quark of the hard process (status 23) within 0.4 of the generator jet, and no b or c hadron within 0.4. Only these jets are used.
- **Prediction:** the slopes of the table for u, d, s jets in top pairs (`causes.fit`, Pythia, sample tl, kind 1): K0_L -0.292, K0_S -0.236, neutrons -0.337, hyperons -0.219. The slopes in multijet events are lower (-0.235, -0.199, -0.270, -0.176; that sample goes to higher momentum). A with these is reported, without a rule.

**Is it precise enough?** The scatter of D was 0.126 and 0.128 in H4. After the selection and before any simulation I calculate 0.13 / sqrt(sum P^2) from the content of the selected jets. If it is above 0.15 for K or N, the number of events becomes 720. Nothing else may change.

**Rule, for K and N separately, as in H4.**
- CONFIRMED: |A - 1| below 2 errors, and the error below 0.25, and A more than 4 errors from 0.
- WRONG SIZE: |A - 1| of 3 errors or more.
- UNCLEAR: everything else.

**A second, stricter question, new here.** Agreement within errors is not the same as being accurate. SHOWN WITHIN 25%: the 95% interval of A lies between 0.75 and 1.25. The same is asked of H4 and H5 together (weighted mean), as a calculation without a rule, because H4 is known.

**Checks.** (a) At most 0.1% of the kinds to be exchanged are left among the particles handed over (H4 left 2 of 11,482, kaons from charm decays with a stored decay). (b) Not repeated, same program as in H4. (c) Mean D of jets in which the exchanged kind carries less than 1%: zero within 3 errors.

**Also reported, no rule:** a line with a free intercept; the error of the slopes of the table; A below and above a share of 15%; the kinds apart.

**What it does not test.** Herwig jets, pileup, other content, Geant4 itself, the shares in the programs.

**My predictions.** K: CONFIRMED 65%, A = 0.95. N: CONFIRMED 70%, A = 1.0. SHOWN WITHIN 25% for both: 35%. Most likely trouble: the slopes of top pairs and multijet events differ by 20%, so A may come out near 0.85.

# The table of causes, second version (2026-12-25)

**No rule was written for this step.** It puts together results that had rules (cases 2, 9, 16 and 17) and repairs what two audits found in the first version. The definitions were fixed before the audit's own program was compared with it; the numbers were seen while the program was written. So the parts count as *explored*, the totals as tested where a rule stood behind them. Program: `jetscope/causes.py`. Numbers: `products/table_of_causes.csv`, with all correlations in `products/covariance.csv`.

## What changed against the first version
| | First version | Now | Why |
|---|---|---|---|
| Zero point | mixture of jets, calculated | the jet that balances a Z boson, **measured** in Z + jet events; its parts from top pairs | same strong coupling as in top pairs, no assumption about shares in the total |
| Light-quark and gluon jets | repaired label in multijet events | also the **true label** in top pairs (case 17) | the repair had been doubted |
| Content | kaons, protons and neutrons, other | **neutral kaons, neutrons and hyperons**, other | grouped by what the detector measures badly |
| Straight lines | assumed | the part that a free curve adds is a column of its own (case 16) | the line fails below 100 GeV |
| Particles simulated twice | slope for kaons, the same one assumed for others | one fit for all copies | the factor for other hadrons was assumed |
| Average | mean | mean, and **median** next to it | the CMS paper uses means, the thesis of A. Potrebko medians |
| Errors | each number alone | full covariance of all rows and parts | sums and comparisons need it |

## Results (Herwig 7 minus Pythia 8, relative to the jet opposite the Z, %)
| Jets | Total | Neutral kaons | Neutrons, hyperons | Other content | Curve | Simulated twice | Not explained | Without the double simulation | In use |
|---|---|---|---|---|---|---|---|---|---|
| b, multijet, 300 to 500 GeV | +2.80 ± 0.38 | +0.50 ± 0.07 | −0.40 ± 0.12 | −0.07 ± 0.09 | −0.04 ± 0.12 | **+3.00 ± 0.24** | −0.19 ± 0.38 | **−0.21 ± 0.35** | −0.49 |
| b, top pairs, 100 to 200 GeV | +0.59 ± 0.15 | +0.46 ± 0.05 | −0.97 ± 0.06 | +0.42 ± 0.04 | −0.17 ± 0.18 | +0.58 ± 0.04 | +0.26 ± 0.24 | **+0.01 ± 0.16** | −0.48 |
| gluon, top pairs, 100 to 200 GeV | +0.12 ± 0.21 | −0.50 ± 0.08 | +0.51 ± 0.10 | +0.41 ± 0.06 | −0.03 ± 0.11 | −0.13 ± 0.03 | −0.14 ± 0.23 | +0.25 ± 0.22 | +1.11 |

- **Closure.** The jet opposite the Z itself differs by −0.32 ± 0.13. The parts known from top pairs leave −0.02 ± 0.15 of it. No part was adjusted for this.
- **All 28 rows together.** The part that nobody has explained is compatible with zero: chi-square 20.8 for 28 rows, probability 0.84, all errors and correlations included. The errors contain the full size of the curved part. This says that the data hold no sign of a further large cause, not that there is none: in single rows the error is 0.2 to 0.7%.
- **Without the double simulation b jets look fine only on the surface.** In top pairs three content parts of −0.97, +0.46 and +0.42 cancel. This is the same pattern as in gluon jets.

## Against the thesis that renewed the uncertainty
The thesis of A. Potrebko (Riga 2025, private work) shows curves of the median for the same two programs, |eta| < 0.261. The curves were read from the vector graphics of its Figure 6.17; the lines of the older programs in the same figure come back as −0.480, −0.190 and −0.230, which are the values in the CMS table.

| Median, % | This project | Thesis | Without the double simulation |
|---|---|---|---|
| b, multijet, 300 to 500 GeV | +1.41 ± 0.31 | +1.62 | −0.39 ± 0.29 |
| b, multijet, 500 to 1000 GeV | +1.99 ± 0.34 | +2.17 | +0.30 ± 0.30 |
| b, top pairs, 100 to 200 GeV | +0.27 ± 0.16 | +0.23 | −0.20 ± 0.16 |
| gluon, top pairs, 100 to 200 GeV | +0.35 ± 0.26 | +0.36 | |

24 of 28 steps agree within 2 of my errors and three more within 2.4 (typical distance of these 27: 0.28%). An earlier text said "27 of 28 within 2.3", which was rounded in my favour; a graph showed it. The exception, 4 errors away, is light-quark jets of 50 to 100 GeV in multijet events (−1.20 ± 0.31 against +0.06), the weakest step of this project. With all correlations the chi-square is 97.7 for 28 rows. The thesis gives no errors for its curves, so this is not a statistical agreement, only a close one.

## What a known cause is worth
`python -m jetscope.worth`, explored, no rule. How far the programs are apart because of one cause, and how much jet energy the error of its measurement is worth:

| Cause | Programs apart, % | Error of the measurement, % |
|---|---|---|
| b jets in top pairs: number of b baryons (Herwig 20.7%, Pythia 4.9%, Z decays 8.4 ± 1.1%) | −0.47 ± 0.02 | 0.03; 0.11 if the share at the LHC were 12% |
| gluon jets, 100 to 200 GeV: neutral kaons (LEP, charged kaons: 2.4% on the rate per charged particle in gluon jets, 2.6% in quark jets) | −0.50 ± 0.08 | 0.07 |
| gluon jets, 100 to 200 GeV: neutrons and hyperons | +0.51 ± 0.10 | 0.09, if they were known as well as the protons |

**For kaons in gluon jets the LEP rate alone does not settle it** (added after the last check of the proposal, 25 December 2026, no rule). With one line of the Herwig settings changed, both programs agree with LEP on kaons (1.09 ± 0.04 and 1.03 ± 0.04 of the measured rate). The kaon part of the gluon row should then go away. In jets made from scratch, content only, it does not: −0.45 ± 0.12 with the settings of 2016, −0.56 ± 0.13 with the line corrected (`python -m jetscope.worth`; c and b jets of the reference count as u and d jets). The line moves gluon and quark jets alike, and at 100 to 200 GeV the programs still differ in how much momentum goes to kaons in gluon jets and in quark jets. So the 0.07% is the error of the rate at 24 GeV, and the row needs a measurement in jets at the LHC.

Calculated with the slopes of Pythia, gluon and quark jets independent. **Not included: the error for carrying a rate from LEP to jets at the LHC.** It is known only in part: LHCb measured b baryons at different momenta (arXiv:1405.6842), ATLAS neutral kaons and Λ in jets of top pairs (arXiv:1907.10862). A first look at kaons in collision data (case 5) speaks against Herwig and leaves Pythia open. So this table shows what can be gained, not what has been gained.

## Checks of the arithmetic
- **A second program**, `verify/second_implementation.py`, shares no code with the first. Its core functions were written by an auditing agent from the definitions alone. 280 values, largest difference 0.00005%.
- **Weights.** Events count equally in this project. In the multijet and Z + jet samples all weights are equal (12,000 to 60,000 events looked at per sample). In the top pairs of both programs 0.45 to 0.53% of the events have a negative weight of the same size. Leaving the sign out changes a difference by less than 0.01%.
- **Error bars.** One program against itself, 240 random splits: value over error scatters with width 0.96 to 1.04 in seven columns, 4.3% lie beyond two errors (`verify/calibration.py`). The curved part is not in this test.
- **Mean of ratios or ratio of means:** at most 0.04% in any momentum step.

## Limits
Public samples of 2016, one tune per program, |eta| < 1.3. The double simulation is taken out by calculation. The parts say what would change if charged pions were put in the place of the named particles; a part without its partner has no meaning (`formal/README.md`). In multijet events with a b jet of 100 to 200 GeV, 32% (Herwig) and 25% (Pythia) of the b jets hold two b hadrons, which CMS counts as gluon jets.

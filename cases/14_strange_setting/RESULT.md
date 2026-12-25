# One line in the CMS Herwig settings makes the extra kaons (2026-12-25)

Rules and predictions, each written before its step: `PREREG.md`. Changed settings: `r10_mods.py`. Numbers: `python -m jetscope.settings` (from `tables/settings.npz`). What the agent wrote: `AGENT_REPORT.md`.

**The line.** The CMS block `hw_7p1SettingsFor7p2` reads the Herwig snippet `Tune-Q2.in`, which sets `HadronSelector:PwtSquark` (the weight for making a strange quark pair when a cluster decays) to 0.737. Herwig 7.2 introduced a second source of strange quarks (gluons may split into strange pairs) and in the same commit (31356e34) cut this weight from 0.700 to 0.292. The snippet is older than that commit. So the CMS settings keep the new source and bring back the old weight. An AI agent that read the version history found this (it had been asked whether these settings are known to make too many strange hadrons). It proposed to switch the new source off; that removed a third of the excess (X). Putting the weight back to the value that belongs to the new source removed all of it (S).

## Step 1. e+e- at 91.2 GeV against measurements
Simulation over measurement. S = weight 0.292. V = the hadronisation of Herwig 7.1, which the tune CH3 was fitted with. N = the CMS settings of 2024 (step 4).

| | CMS 2016 | S, one line changed | V, true 7.1 | N, CMS 2024 | Pythia CP5 |
|---|---|---|---|---|---|
| K+- and K0 per event (PDG) | 1.28, 1.35 | 0.97, 1.04 | 1.16, 1.23 | | |
| Kaons per charged particle, gluon jets (DELPHI) | 1.41 +- 0.05 | 1.09 +- 0.04 | 1.13 +- 0.04 | 1.11 +- 0.04 | 1.03 +- 0.04 |
| Kaons per charged particle, u, d, s jets (DELPHI) | 1.40 +- 0.06 | 1.04 +- 0.05 | 1.24 +- 0.05 | 1.08 +- 0.05 | 1.02 +- 0.05 |
| Protons per charged particle, gluon jets | 0.83 +- 0.04 | 0.81 +- 0.04 | 0.92 +- 0.04 | 0.74 +- 0.04 | 1.10 +- 0.05 |
| Protons per charged particle, u, d, s jets | 0.77 +- 0.06 | 0.91 +- 0.06 | 0.82 +- 0.06 | 0.79 +- 0.05 | 1.06 +- 0.07 |

250,000 events per setting for the jets, 50,000 for the first row.

- **Rule 1: S is the main cause.** Swapping it alone removes the whole excess of K+- and most of that of K0. X (new source off) removes a third. L, B and H change nothing or make it slightly worse.
- **Rule 2: S is a repair for kaons.** V is not by this rule.
- **S does not repair everything.** Gluon jets still have 19% too few protons. Hyperons go too low (Lambda 0.78, Xi 0.56 of the measured rates per event). So this is a cause that was found, not a new tune.
- F (shower scheme and coupling of the public merged samples): kaons 1.40 +- 0.05, protons 0.84 +- 0.05 in gluon jets. The contradiction with DELPHI does not depend on this choice.

## Step 2. Pure gluon and quark jets at the LHC, 100 to 200 GeV: rule 3 NOT SHOWN
Prediction: kaon part of gluon jets between -0.4 and +0.2% (found -0.42 +- 0.06), protons and neutrons unchanged within 0.25 (found: yes), gluon minus quark rises (found: no, -0.13 +- 0.12).
What happens instead: the repair raises gluon jets by +0.58 +- 0.08% **and** quark jets by +0.71 +- 0.09% (with twice the CMS 2016 events, as in the program here: +0.64 and +0.71). The wrong line moves all light jets together and drops out of gluon minus quark.

## Step 3. b jets: rule 4 RELEVANT by the script, UNDECIDED if read strictly
| Change of the response through the content, 50 to 300 GeV, % | S minus CMS 2016 | N minus CMS 2016 |
|---|---|---|
| b jets | +0.46 +- 0.05 | +0.58 +- 0.04 |
| light jets (all jets without b and c) | +0.67 +- 0.05 | +0.73 +- 0.06 |
| **b minus light** | **-0.21 +- 0.07** | -0.16 +- 0.07 |

**Correction (2026-12-25, found by review S3).** Rule 4 asks for "above 0.1% in size by 2 errors". The script tested whether the change is above 0.1% and two errors from zero. It is only 1.6 errors above 0.1%. Rule 5, with the same words, was read strictly. Read the same way rule 4 gives UNDECIDED. The number stays, the word "relevant" does not.

As predicted (-0.6 to -0.1). With the slopes of Herwig -0.26 +- 0.07. The number of kaons simulated twice does not change (0.99 +- 0.07).

## Step 4. The CMS settings of 2024: LEP part of the prediction held, LHC part failed. Rule 5: NO
- LEP: kaons COMPATIBLE (1.11), protons CONTRADICTED and lower than before (0.74). As predicted.
- LHC: kaon part of gluon jets from -1.09 to -0.40, protons and neutrons stay (+0.74 to +0.66). As predicted. Their sum is +0.26 +- 0.07, not above +0.2 by two errors.
- Gluon minus quark: -0.05 +- 0.08%. **Predicted +0.2 to +0.6. Failed**, for the same reason as in step 2, which I should have used in the prediction: quark jets move as much as gluon jets.
- b minus light changes by less than 0.3%. As predicted.

## What could decide (added on 25 December 2026 after the last check of the proposal, no rule)
With the line corrected both programs agree with LEP on kaons, and still they differ in jets of 100 to 200 GeV. Where does it show? In how neutral kaons are shared between gluon and quark jets. Momentum share of neutral kaons in gluon jets over the share in quark jets, 100 to 200 GeV:

| Jets | Pythia 8 | Herwig, CMS 2016 | Herwig, CMS 2024 | Herwig, line corrected |
|---|---|---|---|---|
| made from scratch, pure gluon and pure quark scattering | 0.88 +- 0.03 | 1.07 +- 0.02 | 1.16 +- 0.03 | 1.24 +- 0.05 |
| public CMS samples, top pairs, true labels | 0.85 +- 0.02 | 1.04 +- 0.02 | | |

**Corrected later the same day** ([case 21](../21_kaon_rehearsal/RESULT.md)): this section said that a ratio of real mixtures would show the difference (0.92 against 1.00) and that most of the tracking error drops out of it. Both do not hold. The whole difference sits in kaons above 20 GeV, which a tracker finds in only 1.5 to 3% of the cases. Between 1 and 20 GeV both programs give the same ratio. The two numbers for mixtures also counted too many strange quarks. They are withdrawn. The numbers were found by looking, after the second check had shown that the kaon part does not go away.

## What it means
1. All light jets of the CMS Herwig 7 samples of 2016 have a response that is about 0.6 to 0.7% too low because of one line. The 2024 multijet settings do not have it.
2. In the flavour uncertainty most of this cancels, because CMS takes differences to a mixture of jets. Gluon jets: nothing visible. b jets: -0.21 +- 0.07% against light jets.
3. Too few protons in gluon jets: 0.67 to 0.92 over all settings tried (0.67 +- 0.05 with the defaults of Herwig 7.2). Only V, the hadronisation of Herwig 7.1, is COMPATIBLE by the rule (0.92 +- 0.04). So this part is not made by the one wrong line.
4. For the project: a table of causes must also list causes whose effect is zero. Twice I expected an effect in gluon minus quark and there was none.

**Limits.** Content part = change of particle shares times slopes of the simulation; no full detector simulation of S, V or N was made. Isospin (protons for neutrons) and the simplified LEP selection as in case 11. LHC data prefer more strange particles than LEP data in an older fit (arXiv:1811.10336), so a repair at LEP is not yet a repair for the LHC. In N the hard process and 13 TeV of the other runs were kept. Whether CMS already knows about the line is not known to me; no public note was found.

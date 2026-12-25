# R10. Which setting makes the extra kaons, and what happens to gluon jets when it is repaired?

*(Names in this file: B2 = case 4, T3 = case 7, R5 = case 9, R6 to R8 = case 10, R9 = case 11. "Agent P" = `../14_strange_setting/AGENT_REPORT.md`.)*

Written 2026-12-25 (time: see commit), before any new run of this test.

**Known at this point.** At the Z the CMS Herwig settings give 1.28 (K+-) and 1.35 (K0) times the measured rates per event, Herwig 7.2.2 with its own defaults 1.02 and 1.09 (B2). In gluon jets of three-jet events the CMS settings give 1.41 times the measured kaons per charged particle (R9). Switching off gluon splitting into strange pairs ("X") gave 1.17 and 1.24: a third of the excess (B2, test 4). Agent P found in the Herwig history that version 7.2 switched this splitting on and cut the older weight `PwtSquark` from 0.700 to 0.292 in the same commit (31356e34), while the snippet that the CMS block reads puts it back to 0.737. P also found that the CMS block "7p1SettingsFor7p2" does not bring back the hadronisation of 7.1: it loads a later refit.

## Step 1. Swap one group of settings at a time (e+e-, 91.2 GeV, 50,000 events each, weak decays as in the published rates)
| Name | Change to the CMS settings (T) |
|---|---|
| S | `PwtSquark` 0.292, the value that belongs to the new splitting |
| X | new splitting off |
| V | hadronisation and shower cut-off of Herwig 7.1 (all values from its files), new splitting off. This is what CH3 was fitted with |
| L | light-cluster values of the 7.2 default |
| B | baryonic colour reconnection, the 7.2 default |
| H | shower of the 7.2 default (scheme, coupling, cut-off) |
| D | everything default |

Read out: K+-, K0, proton, Lambda, charged particles per event against the PDG averages stored with Rivet, and kaons and protons per charged particle in gluon jets with the program of R9.
**Rule 1.** A group is the MAIN CAUSE of the kaon excess if swapping it alone removes more than half of the excess of both kaon rates.
**Rule 2.** A setting is a REPAIR for kaons if K+- and K0 are both within 10% of the measurement and kaons in gluon jets are COMPATIBLE by the rule of R9. If several pass, the one that changes the fewest lines is used in step 2; at equal number the one listed first.
**My prediction:** S is the main cause and a repair. For V I do not know.
Protons: descriptive.

## Step 2. Gluon jets at the LHC with the repaired setting
Same set-up as R8 (pure gluon and pure quark scattering, coupling 0.118, 18,000 events each), with the repair. Compared with the same Pythia jets and slopes as in R8.
**Predictions**, from the LEP ratios of R9 (Herwig kaons down by 1.41, Pythia as it is):
- kaon part of the gluon response, Herwig minus Pythia: from -1.01 to between -0.4 and +0.2%.
- proton and neutron part: stays within 0.25 of +0.72%.
- so the sum of all content parts for gluon jets rises by more than 0.5%, and gluon minus quark rises too.
**Rule 3.** CANCELLATION SHOWN if all three hold: with one of two errors repaired the programs differ more, not less. NOT SHOWN otherwise.
If no setting passes rule 2, step 2 is done with the setting closest to the measurement, and this is said.

**Not claimed whatever comes out:** a new tune. One changed weight that fits kaons at the Z may spoil something else.

## Amendment 1, after step 1, before step 2 (2026-12-25)
Step 1 was read: S is the main cause and the repair by rules 1 and 2 (K+- 0.97, K0 1.04, gluon jets 1.13 +- 0.05). V fails rule 2 (K+- 1.16, K0 1.23 per event) but in gluon jets both kaons (1.08 +- 0.05) and protons (0.92 +- 0.05) are compatible with DELPHI. Step 2 is run with S under rule 3 as written. Added without a rule, descriptive: step 2 with V, and with F, the shower scheme and coupling of the public merged multijet samples (dot product, 0.1244), because a reviewer pointed out that R7 to R9 used the other scheme. F is also run at the Z (50,000 events).

## Step 3, written after step 2 was read and before any run of it (2026-12-25)
**Read in step 2:** rule 3 says NOT SHOWN. With the repair the kaon part of gluon jets is -0.42 +- 0.06 (window -0.4 to +0.2) and gluon minus quark does not rise (-0.13 +- 0.12), because quark jets rise as much as gluon jets (+0.71 +- 0.09 against +0.58 +- 0.08). So the wrong line moves all light jets by about 0.6 to 0.7% and drops out of gluon minus quark.
**Question.** Does it drop out of b jets relative to light jets as well? In b jets many kaons come from the decay of the b hadron, which this setting does not touch.
**Test.** Set-up of R7 (plain jet production, b-quark pairs and all jets), setting S, seeds 11 to 18 for b (48,000 events) and 11 to 14 for all jets, against the T files of R7. Same slopes and weights as R7.
**Prediction:** b jets rise less than light jets. b minus light changes by -0.6 to -0.1%.
**Rule 4.** RELEVANT for b jets if the change of b minus light is above 0.1% in size by 2 errors. NEGLIGIBLE if it is below 0.1% or below 2 errors with an error below 0.1%. Otherwise UNDECIDED.

## Step 4, written after steps 1 to 3 were read and before any run of it (2026-12-25)
**Fact** (agents_raw/P_tune_order.md, and the fragment of JME-RunIII2024Summer24GS-00018): the CMS multijet samples of 2024 use the same Herwig 7.2.2 and the same CH3 blocks, but no longer the block `hw_7p1SettingsFor7p2`. So the strange weight is the one of 7.2 there, and so are the shower scheme, the light clusters and the colour reconnection. The block is still in the CMSSW master of today, unchanged.
**Setting N** = CH3 blocks alone, as in 2024. (13 TeV and the hard scattering of R8 and R7 are kept, so only the settings change.)
**Test.** LEP as in R9: seeds 41 to 45, 50,000 events each. Pure gluon and quark jets as in step 2: seeds 21 to 26 (36,000 events each), T gets seeds 24 to 26 as well. b and all jets as in step 3, same seeds.
**Prediction.** From setting D of step 1 at LEP (gluon jets: kaons 1.13, protons 0.67):
- kaons in gluon jets COMPATIBLE with DELPHI, protons CONTRADICTED and lower than with T.
- LHC: the kaon part of gluon jets shrinks by more than 0.3%, the part of protons and neutrons does not. So the two no longer cancel, and gluon minus quark rises by 0.2 to 0.6%.
- b minus light changes by less than 0.3% in size.
**Rule 5.** CANCELLATION GONE IN THE 2024 SETTINGS if the sum of the kaon part and the part of protons and neutrons in gluon jets is above +0.2% by 2 errors AND gluon minus quark (all ten) rises by more than 0.2% by 2 errors. PARTLY if only the first holds. NO otherwise.
**What I do not know:** colour reconnection with baryons is on in N and can make protons in LHC jets that it does not make at LEP. This could spoil the prediction.
Also: the count for u, d, s jets (kind 2) for S and V with all five seeds. Descriptive.

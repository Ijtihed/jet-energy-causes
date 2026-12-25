# B2 results

## Test 1: ORDER MATTERS (2026-12-24, committed 18:20)
Herwig 7.2.2 in CMSSW_10_6_30_patch1, asked with `get` after reading the CMS blocks in the order of each published request:

| order of | AlphaQCD:AlphaIn | PwtSquark | PwtDIquark | ClMaxBottom | colour reconnection |
|---|---|---|---|---|---|
| top request TOP-RunIISummer20UL16wmLHEGEN-00129 (settings for 7.2 first, then CH3) | **0.118** | 0.737 | 0.383 | 2.9 | Plain |
| multijet request JME-RunIISummer20UL16wmLHEGEN-01295 (CH3 first, then settings for 7.2) | **0.1244** | 0.737 | 0.383 | 2.9 | Plain |

So multijet samples made with this request, labelled CH3, use a strong coupling of 0.1244 in the shower, not the 0.118 of CH3. The later file wins.
Still open: which public records were made this way (agent P reads their provenance), whether it is known, and how large the effect on jets is.

## Test 2: SETTINGS MISS THE MEASUREMENT (30,000 events per setting, seed 11; repeated with 50,000, seed 21)
e+e- to hadrons at 91.2 GeV, fraction of weakly decaying b hadrons that are baryons:

| setting | b baryons in % | second run |
|---|---|---|
| Herwig 7.2.2, order of the top request | 19.7 +- 0.4 | 20.0 |
| Herwig 7.2.2, order of the multijet request | 19.9 +- 0.4 | 19.3 |
| Herwig 7.2.2 default | 17.2 +- 0.3 | 17.7 |
| Pythia 8 CP5 | 4.9 +- 0.2 | 4.9 |
| measured (HFLAV) | 8.4 +- 1.1 | |

The excess is there in the same reaction where the fraction was measured. So it is a property of the settings, not of proton collisions, and the reweighting of B1 needs no assumption about the environment for that part. ATLAS lists similar values for its Herwig 7 samples (0.146 to 0.199, ATL-PHYS-PUB-2022-035, agent O), so the excess is known in general. Here it is shown for the CMS settings.

## Test 3: strange hadrons (descriptive; K0_S and Lambda decayed as in the published numbers; 50,000 events)
Ratio to the measured mean number per event (reference values shipped with Rivet 2.7.0, PDG_HADRON_MULTIPLICITIES):

| | measured | CMS Herwig (top order) | Herwig default | Pythia CP5 |
|---|---|---|---|---|
| K+- | 2.228 +- 0.059 | **1.28** | 1.02 | 0.96 |
| K0 | 2.049 +- 0.026 | **1.35** | 1.09 | 1.02 |
| K*0 | 0.738 +- 0.024 | 1.28 | 1.07 | 0.92 |
| phi | 0.0963 +- 0.0032 | 1.29 | 0.67 | 1.14 |
| Lambda | 0.3915 +- 0.0065 | 1.09 | 0.76 | 0.86 |
| Xi- | 0.0258 +- 0.0010 | 1.30 | 0.60 | 1.07 |
| Omega- | 0.0016 +- 0.0003 | 3.7 | 0.8 | 0.6 |
| Lambda_b | 0.031 +- 0.016 | 1.84 | 2.05 | 0.54 |

The CMS Herwig settings make about 30% too many strange mesons at the Z. Pythia CP5 is within 8% for K and K*. Default Herwig is close for kaons.

## Test 4: REJECTED as the full cause
With gluon splitting into strange pairs switched off (`PartonSplitter:Split ud`): K+- 1.17, K0 1.24 times the measured value (from 1.28 and 1.35), b baryons unchanged (20.3%). The rule said rejected if one stays above 1.2. It accounts for about a third of the excess. The main cause is not found.

Limits: Herwig 7.2.2 as shipped with CMSSW_10_6_30_patch1, leading-order matrix element, no b-quark mass effects studied. The proton-collision settings of CH3 (underlying event) play no role at the Z. Whether the public samples used exactly these settings is being checked record by record (agent P).

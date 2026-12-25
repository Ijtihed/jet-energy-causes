# Audit of sample_1.py (QCD, HT 300 to 500) and sample_2.py (top pairs)

**Answer: no.** Both requests carry the CH3 tune blocks, but the two showers run with different physics settings. Sample 1 has a different strong coupling, and it is showered by a different object that most of the shower settings never reach.

How I checked: by reading only, nothing was run. Plain file names are the supplied files. [H], [C] and [O] are public sources, listed at the end. All 15 supplied files are identical to [H]. INFERENCE marks my own reasoning. CMSSW writes the blocks to Herwig in `parameterSets` order ([C] `GeneratorInterface/Core/src/ParameterCollector.cc`), so the last setting wins.

## A. Differences between the samples

**1. Shower strong coupling, `AlphaQCD:AlphaIn`.** Expected 0.118 in both (CH3 block, line 88 of each request). Used: **sample 1 = 0.1244, sample 2 = 0.118**.
- Proof: `Tune-Q2.in` line 9 sets 0.1244. Sample 1 reads it (line 122) in block 7 of 8, after the CH3 coupling in block 2 (lines 223 to 232). Sample 2 reads it in block 3, before the CH3 coupling in block 5 (lines 200 to 210).
- Size: +5% at the Z mass, about +8% at 10 GeV (INFERENCE: one-loop estimate). It acts on all QCD shower emissions and the remnant (`Shower.in` lines 43 and 168).
- Sure: 99%. Test: after the read step, `get /Herwig/Shower/AlphaQCD:AlphaIn`; then rerun sample 1 with the two blocks swapped and compare jet mass and particle count.

**2. Settings that miss sample 1's shower.** Sample 1 creates a new `FxFxHandler` and uses it as the shower (lines 170 and 174). It is a separate object of a derived class (`FxFxHandler.h` line 38), and its constructor sets merging values only (`FxFxHandler.cc` lines 41 to 44). Everything written to `/Herwig/Shower/ShowerHandler` is therefore ignored, and the C++ defaults apply ([H] `Shower/QTilde/QTildeShowerHandler.cc` lines 51 to 60, `Shower/ShowerHandler.cc` lines 78 to 88; PDF fallback at lines 382 to 389). Sample 2 does use `ShowerHandler` (line 160).

| Setting | Expected | Sample 1 | Sample 2 | Set on the unused object at | Sure |
|---|---|---|---|---|---|
| 2a `EvolutionScheme` | Q2 | **DotProduct** | Q2 | `EvolutionScheme-Q2.in` 8 | 97% |
| 2b `IntrinsicPtGaussian` (primordial kT) | 2.2 GeV | **0, off** | 2.2 GeV | `Shower.in` 62 | 97% |
| 2c `MaxPtIsMuF` (shower start scale) | Yes: scale from the event file | **No**: smallest transverse mass of the outgoing coloured partons | Yes | sample_1.py 192 | 96% |
| 2d `PDFARemnant`, `PDFBRemnant` | NNPDF31 LO | **NNPDF31 NNLO** (falls back to the beam PDF) | LO | sample_1.py 111 to 112 | 88% |
| 2e 18 shower-weight variations | present | **none** | present | sample_1.py 134 to 151 | 95% |

- Consequence of 2a: the companion switches `FinalFinalWeight No` and `StrictAO No` sit on shared objects and do reach sample 1. It therefore runs the DotProduct scheme with Q2-tune parameters and coupling 0.1244. That matches none of the supplied tunes (`Tune-DotProduct.in` line 9 pairs that scheme with 0.1136).
- `PDFA`, `PDFB`, `RestrictPhasespace` and `SpinCorrelations` are also ignored, but their fallback values equal the requested ones.
- Support: the current CMSSW merging block sets 2a to 2d on `FxFxHandler`, and the weights file on `master` says merged samples ignore the `ShowerHandler` variations ([C] `Configuration/Generator/python/Herwig7Settings/`, files `Herwig7MGMergingSettings_cfi.py` and `Herwig7PSWeightsSettings_cfi.py`).
- Test: `get /Herwig/Shower/FxFxHandler:EvolutionScheme` (and the others); list the weight names in the output; then set each one on `FxFxHandler` and rerun, one at a time.

**3. Recoil treatment, `KinematicsReconstructor`.** Expected the same under one tune label. Sample 1: `ReconstructionOption General`, `InitialStateReconOption Rapidity` (lines 197 to 198). Sample 2: defaults `Colour3`, `SofterFraction` (`Shower.in` lines 38 to 39). The object is shared, so sample 1's values do take effect. Sure: 98%. Test: `get` both, then rerun sample 1 with the defaults.

**4. Minor.** Top mass 172.5 in sample 2 (line 192), Herwig default 174.2 in sample 1 ([H] `src/defaults/quarks.in` line 32). `RemnantDecayer:AllowTop Yes` only in sample 1 (line 176). `crossSection` 1 against -1 (line 81), not traced. INFERENCE: bookkeeping only, and no visible effect from any item here.

**5. Intended.** Process, input events, event count, and jet merging in sample 1 only.

## B. Other final values that mislead

**6. Merging in sample 1: the "highest multiplicity" flag sticks.** Expected: with `njetsmax 4` (line 218), only 4-parton events may keep extra jets. Used: `FxFxHandler.cc` line 526 sets the flag to true at the first event with 4 partons to match, and nothing resets it (I searched this file and the event handler and readers in [H] `MatrixElement/FxFx/`). From then on, 2- and 3-parton events skip the extra-jet veto (line 596) and only face the weaker test at lines 601 to 604. INFERENCE: this risks double counting. Sample 2: not applicable. Sure: 92% on the code, size unknown. Test: shower the same 2-parton events with and without one 4-parton event placed first; the accepted fraction should not change.

**7. "7p1SettingsFor7p2" does not restore Herwig 7.1 (both samples).**
- *Strange quarks from gluon splitting.* The 7.2 default `Split uds` with weight 0.824 stays on (`Hadronization.in` lines 83 to 84, `PartonSplitter.cc` lines 215 to 234), so about 29% of these splittings give strange quarks. In 7.1.5 only u and d are possible ([O] `Hadronization/PartonSplitter.h` line 56). `Tune-Q2.in` line 14 also raises `PwtSquark` from 0.292 to 0.737. INFERENCE: more strange hadrons than in 7.1. Sure: 93%. Test: rerun with `set /Herwig/Hadronization/PartonSplitter:Split ud` and count kaons and Lambdas.
- *Cutoff and cluster values* come from the 7.2 Q2 tune, not from the 7.1 defaults. Examples, used against 7.1.5 ([O] `src/defaults/Shower.in`, `Hadronization.in`): `pTmin` 1.136 against 1.223, `ClMaxLight` 3.141 against 3.003, `PwtDIquark` 0.383 against 0.439. Sure: 95%.

**8. "Red" weights in sample 2.** The up factor is 1.141 (lines 134, 140, 146). Its partner is 0.707 = 1/1.414, so INFERENCE: 1.414 was meant and two digits are swapped. The up variation is much smaller than a reader would assume. Sure: 99% on the value, 93% that it is a typo. Test: compare the RedHigh and RedLow weight spreads.

## C. Checked and the same in both

CH3 underlying-event values (`pTmin0` 3.04, `InvRadius` 1.284, `Power` 0.1362, reconnection 0.4712), LO PDF for multiple interactions, hard-process and shower PDF, `Plain` reconnection, shower cutoff, cluster parameters, angular-ordering switches, `PartnerFinder` options. `Detuning 2.0` only costs time when no variations are active ([H] `Shower/QTilde/SplittingFunctions/SudakovFormFactor.cc` lines 315 to 324).

## D. Not determined

- The size of any effect on jets; nothing was run.
- Whether the 20 GeV merging scale suits this input: the generation cut is inside the gridpack, which I did not have.
- The CMSSW release and exact Herwig build used in production. The defaults in item 2 rest on the public branch, not on supplied files.
- Which Herwig version CH3 was fitted with; I did not confirm it from the paper.
- Whether sample 2's `EventHandler:LuminosityFunction:Energy` line (196) is accepted. It acts on an event handler that is not used, so INFERENCE: no effect.
- Particle decays and lifetimes were not audited; the settings are identical in both requests.

Sources: [H] https://github.com/cms-externals/herwig/tree/cms/v7.2.2, [C] https://github.com/cms-sw/cmssw (branch CMSSW_10_6_X, and `master` where stated), [O] https://github.com/alisw/herwig/tree/v7.1.5.

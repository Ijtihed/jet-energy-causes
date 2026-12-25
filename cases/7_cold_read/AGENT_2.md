# Do the two samples run with the same physics settings?

**No.** Both carry the CH3 tune blocks, but sample 1 (QCD, merged) does not run the CH3 shower. Two causes:

1. **Order.** In sample 1 the block `hw_7p1SettingsFor7p2` comes after the CH3 blocks (sample_1.py:223-232). It reads `Tune-Q2.in`, which overwrites the CH3 strong coupling. In sample 2 it comes before them (sample_2.py:200-210), so CH3 wins.
2. **Wrong object.** Sample 1 creates a new shower object, `FxFxHandler` (sample_1.py:170), and uses it (line 174). The request still sends most shower settings to the old object, `ShowerHandler`, which sample 1 never runs. The new object keeps its built-in C++ values. The defaults in Shower.in are attached to `ShowerHandler` only.

Nothing was run. All of this comes from reading files. S1, S2 = samples 1, 2. Files without a mark are in the supplied folder. **[P]** = public Herwig 7.2.2 source (github.com/alisw/herwig, tag v7.2.2) or ThePEG 2.2.2 (alisw/thepeg, tag v2.2.2). All 15 supplied Herwig files are identical to that copy.

## A. Settings that differ between the samples

| # | Setting | Reader expects | S1 really uses | S2 really uses | Proof | Sure |
|---|---|---|---|---|---|---|
| 1 | Shower strong coupling, `AlphaQCD:AlphaIn` | 0.118 | **0.1244** | 0.118 | S1: line 88, then line 122 reads Tune-Q2.in:9. S2: line 122, then line 88 | 98% |
| 2 | Shower recoil scheme, `EvolutionScheme` | Q2 | **DotProduct** | Q2 | EvolutionScheme-Q2.in:8 sets only `ShowerHandler`; built-in value 1 = DotProduct, QTildeShowerHandler.cc:52, 294-307 [P] | 95% |
| 3 | Primordial transverse momentum, `IntrinsicPtGaussian` | 2.2 GeV | **0 (off)** | 2.2 GeV | Shower.in:62 sets only `ShowerHandler`; built-in value zero, QTildeShowerHandler.cc:54 [P] | 95% |
| 4 | Upper limit on shower emissions, `MaxPtIsMuF` | Yes (scale from the event file) | **No**: smallest transverse mass of the outgoing coloured partons | Yes | sample_1.py:192 sets `ShowerHandler`; built-in false, ShowerHandler.cc:83; use at QTildeShowerHandler.cc:544-575 [P] | 93% |
| 5 | Shower scale-variation weights (18 `AddVariation` lines) | present | **none** | 18 | sample_1.py:134-151 go to `ShowerHandler`; weights are made from the running object's own list, ShowerHandler.cc:602-618 [P] | 95% |
| 6 | Parton densities for the beam remnants, `PDFARemnant/BRemnant` | NNPDF31 LO | **NNPDF31 NNLO** | LO | sample_1.py:111-112 go to `ShowerHandler`; if empty, the main set is used, ShowerHandler.cc:382-389 [P] | 90% |
| 7 | Momentum reshuffling after the shower, `ReconstructionOption` / `InitialStateReconOption` | same in both | General / Rapidity | Colour3 / SofterFraction | sample_1.py:197-198; S2 keeps Shower.in:38-39 | 97% |
| 8 | Top mass | 172.5 | 174.2 (negligible for QCD) | 172.5 | sample_2.py:192; quarks.in:32 [P] | 95% |
| 9 | `RemnantDecayer:AllowTop` | same | Yes | No (only guards against an error) | sample_1.py:176; HwRemDecayer.h:68 [P] | 95% |

Items 1 to 3 together mean S1 runs the DotProduct recoil scheme with parameters fitted for the Q2 scheme. No supplied tune file has that combination.

**Merging flag that sticks (S1 only).** With `njetsmax 4`, a reader expects events with 2 or 3 matched partons to be rejected when the shower adds an extra jet. The flag `highestMultiplicity_` is set to true at the first event with 4 partons to match (FxFxHandler.cc:526) and is never set back; the only other assignment is the start value (line 43). From then on the rejection at line 596 is off for every event, and only the weaker test at 601-604 remains. This can double count jets (INFERENCE). Sure of the code: 95%. Size of the effect: unknown.

## B. Same in both samples, but not what the request suggests

| # | Setting | Reader expects | Both really use | Proof | Sure |
|---|---|---|---|---|---|
| 10 | Hadronization and shower cut-off under the label "7p1Settings" | Herwig 7.1 values, e.g. `ClMaxLight` 3.003, `PwtSquark` 0.666, `pTmin` 1.223 | the 7.2 Q2-tune values: 3.141, 0.737, 1.136 | Tune-Q2.in:10-25; Herwig 7.1.5 Hadronization.in and Shower.in (tag v7.1.5) [P] | 93% |
| 11 | Strange quarks from gluon splitting | none, as in 7.1 | **on**, weight 0.824 against 1 for u and d, about 29% of splittings | Hadronization.in:83-84, never reset; PartonSplitter.cc:215-231. In 7.1.5 the strange mass (0.50) is too heavy for the 0.95 GeV gluon [P] | 90% |
| 12 | Balance of the two strangeness weights | tuned together | 7.2 gluon weight 0.824 kept, but `PwtSquark` raised from the 7.2 default 0.292 to 0.737, so too many strange hadrons (INFERENCE) | Hadronization.in:83, 89; Tune-Q2.in:14; used at ClusterFissioner.cc:797 | 90% values, 70% consequence |
| 13 | Primordial transverse momentum in 7.1 | 1.3 GeV | not restored: 2.2 in S2, 0 in S1 | Shower.in:62; 7.1.5 Shower.in:63 [P] | 90% |
| 14 | `gaussWidth` (soft remnant model) | 0.03, UnderlyingEvent.in:63 | 0.1 (INFERENCE): the value is not written to the saved run file, so the built-in one returns | HwRemDecayer.cc:1744-1751, HwRemDecayer.h:77 [P] | 85% |
| 15 | Beam-energy lines (S1 `PPCollider.in`, S2 line 196) | set 13 TeV | no effect: they act on an unused event handler; the energy comes from the event file | S1: FxFxEventHandler.cc:124, 171; S2: LesHouchesEventHandler.cc:165-168 [P] | 88% |

## Intended differences
Hard process and event file (MadGraph QCD HT 300 to 500 against POWHEG top pairs), reader and merging code, 13156 against 10000 events, `crossSection` label 1 against -1.

## Checked and equal
CH3 underlying-event values (0.4712, 3.04, 1.284, 0.1362), Plain colour reconnection, Power extrapolation, soft-ladder values, 10 mm lifetime cut, NNLO set for the hard process and main shower, LO set for multiple interactions, partner choice, spin correlations, `Detuning 2.0` (speed only), Higgs mass.

## How to test
- **Items 1 to 9, 13:** add `get` lines at the end of `hw_user_settings` and run only the read step, e.g. `get /Herwig/Shower/AlphaQCD:AlphaIn`, `get /Herwig/Shower/FxFxHandler:EvolutionScheme`, also `:IntrinsicPtGaussian`, `:MaxPtIsMuF`, `:PDFARemnant`. In S2 ask `ShowerHandler`.
- **Item 5:** list the weight names in an existing output file. `RedHighAll` should be in S2 and missing in S1.
- **Physics size:** rerun S1 with `hw_7p1SettingsFor7p2` moved before the CH3 blocks (item 1). Separately, send the shower settings to `FxFxHandler` (items 2 to 6). Compare jet shapes and jet pT.
- **Sticking flag:** print the flag per event, or reset it to false before line 526, and compare the accepted fraction for 2 and 3 partons.
- **Items 11, 12:** set `PartonSplitter:Split ud` and compare kaon and Lambda rates.
- **Item 14:** print `gaussWidth_` in the run step.

## Outside support
The current CMSSW_10_6_X version of the merging block (https://raw.githubusercontent.com/cms-sw/cmssw/CMSSW_10_6_X/Configuration/Generator/python/Herwig7Settings/Herwig7MGMergingSettings_cfi.py) sends these settings to `FxFxHandler` (EvolutionScheme Q2, IntrinsicPtGaussian 2.2, MaxPtIsMuF, remnant densities). The CMSSW_10_6_30 version (same path, that tag) still sends MaxPtIsMuF to `ShowerHandler`, as in this request. So CMS later changed items 2, 3, 4 and 6. I saw no variation weights for `FxFxHandler` in that file.

## Could not determine
- The size of any effect on physics, since nothing was run.
- The gridpack contents: its matching cut, and whether it really has 4-parton events (the sticking flag needs them).
- The exact Herwig build used for these samples. I assumed 7.2.2 (configure.ac:4). The CMS patches I found (herwig_MB.patch and LHEEventNumFxFx.patch, https://github.com/cms-sw/cmsdist/tree/IB/CMSSW_10_6_X/gcc700) do not touch the shower, merging-veto or hadronization lines cited above.
- Whether the authors chose the sample 1 block order on purpose. Nothing in the files says so.

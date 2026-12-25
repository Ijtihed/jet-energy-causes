**Correction, 2026-12-24 after the full data (T24):** this note was written from the first look. With all pieces, the split-vertex loss differs between Herwig and Pythia by only -0.044 +- 0.037% (b) and -0.048 +- 0.025% (light), so it is **not** an established cause of the difference between the programs. It does explain most of the difference between multijet and top jets of the same program (-0.213 +- 0.019% removed energy). See REPORT.md.

# Check of the hunt by the main session (2026-12-24, time: see commit)
**Order of events, from the commit history of LOG.md** (snapshots taken by commits made for other reasons):
| Commit | Time | Idea "split vertices" (C15) | Prediction T24 | T24 result (-0.255) | CMSSW source found |
|---|---|---|---|---|---|
| 69ea64e | 23:12 | no | no | no | no |
| 073ce17 | 23:15 | yes | no | no | no |
| 8c9edf9 | 23:20 | yes | yes | no | no |
| dd16909 | 23:26 | yes | yes | yes | no |
| 98c1db7 | 23:34 | yes | yes | yes | yes |

So the agent had the idea, the prediction and the first result before it opened the CMSSW source.

**The source, read by me** (raw.githubusercontent.com/cms-sw/cmssw, `CommonTools/ParticleFlow/src/PFPileUpAlgo.cc`)
- CMSSW_10_6_25 and 10_6_30: a charged hadron whose best vertex is not the first one is thrown out. No protection. 12_0_0: the same.
- CMSSW_12_4_0: kept if the vertex is one of the first two others and the track is within `DzCutForChargedFromPUVtxs` of the main vertex. `pfNoPileUpJME_cff.py` sets 2 vertices and 0.2 cm for jets.
- Pull request 31494 (PUPPI, 2020): "The vertex association is adapted to deal with split vertices in high hadronic activity events ... when the PV is reconstructed as 2-3 split vertices. The overall impact on jet response ... is negligible."
- Pull request 36639, "CHS and PUPPI track-vertex-association for Run3", merged 2022-01-25: "Only meant for Run3."

**Reading.** The mechanism is known to CMS and repaired for Run 3. It is not a discovery. It is a real case in which experts had already confirmed the cause that the agent found. New, as far as I found in public: its size in the 2016 samples per process and its difference between Herwig and Pythia.

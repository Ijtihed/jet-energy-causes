# S1 result: EXPLAINS MOST (run once, 2026-12-24, committed 18:43)
Light jets (no b or c hadron) in multijet events, generated pT 70 to 300 GeV: 268,379 Herwig 7 CH3 (63116) and 352,751 Pythia 8 CP5 (63118).

| Herwig minus Pythia, mean response in % | slopes of Pythia | slopes of Herwig |
|---|---|---|
| D0, as simulated | -0.46 +- 0.03 | -0.46 +- 0.03 |
| D1, kaon shares of both programs scaled to the rates measured at the Z | **+0.04 +- 0.03** | +0.11 +- 0.03 |
| change | +0.50 +- 0.01 | +0.56 +- 0.01 |

Transfer check passed: kaon shares in jets, Herwig / Pythia = 1.364, 1.358, 1.369 (K0_L, K0_S, K+-), expected from the Z 1.32 to 1.33 (limit was 0.10).

What it says: the light-jet difference between the two CMS samples has the size and sign expected from the kaon excess of the CMS Herwig settings, an excess that the Z data rule out.

Second line (descriptive): scaling the baryons too gives +0.33 +- 0.03 (or +0.40). It fails as a description: protons and neutrons in jets are 27% lower in Herwig than in Pythia, while at the Z the two programs differ by 9%. So baryon production in LHC jets is not fixed by the Z data. **This is the part that needs a measurement at the LHC.**

Limits
- D1 near zero does not mean that all other contents agree. The missing baryons in Herwig (response up) and its higher particle number and harder shape (response down) cancel in part.
- A common factor from the Z is applied to jets that are mostly gluon jets at another energy. The transfer check supports the factor for the difference between programs, not for real jets.
- The errors are statistical. The measured kaon rates have errors of 2.6% (K+-) and 1.3% (K0): about 0.02% on D1. The two choices of slopes differ by 0.07%.
- Slopes come from simulation.
- ATLAS already showed that kaon and baryon energy drive the difference between programs (ATL-PHYS-PUB-2022-021). New here: the CMS samples, the link to rates measured at the Z, and that the excess comes from the settings.

# R9 result: the CMS Herwig settings are contradicted by LEP gluon jets, Pythia is not (2026-12-25)

Rules and amendment: `PREREG.md`. Output: `output.txt`. 250,000 e+e- events per program at 91.2 GeV, three-jet "Y" events selected as in DELPHI (arXiv:hep-ex/0106063).

| Simulation over measurement | Herwig 7, CMS settings | Pythia 8 CP5 |
|---|---|---|
| **Kaons per charged particle, gluon jets** | **1.41 +- 0.05, contradicted** | 1.03 +- 0.04, compatible |
| **Protons per charged particle, gluon jets** | **0.83 +- 0.04, contradicted** | 1.10 +- 0.05, compatible |
| Kaons, quark jets | 1.32 +- 0.05 | 1.07 +- 0.04 |
| Protons, quark jets | 0.79 +- 0.05 | 0.94 +- 0.05 |
| Charged particles per gluon / quark jet (check, limit 10%) | 0.92 / 0.95 | 0.96 / 0.95 |

Errors of the first four rows contain 3% for the simplified selection, as fixed in the rules. The first reading with 50,000 events had protons at 0.844 +- 0.054 (compatible by the rule, 2.9 errors); the amendment fixed 250,000 events as the final reading.

**What it means for the LHC (transfer from 24 GeV gluon jets to 100 to 200 GeV is an assumption).** Kaons, protons and neutrons of both programs set to the LEP rate of the same kind of jet, public multijet samples of R6:

| Herwig minus Pythia, 100 to 200 GeV, % | As simulated | With LEP rates |
|---|---|---|
| gluon | -0.27 +- 0.06 | **+0.04 +- 0.06 (stat) +- 0.12 (rates)** |
| quark | -0.84 +- 0.11 | -0.65 +- 0.11 +- 0.12 |
| gluon minus quark | +0.57 +- 0.12 | +0.69 +- 0.12 +- 0.18 |

So for gluon jets alone the difference is gone once both programs carry the measured rates. **This does not hold for the quantity CMS uses.** Relative to the Z + jet mixture the number changes by only +0.1 +- 0.13%, and gluon minus quark does not get smaller. I had first written that LEP rates bring the difference close to 0.1%. Two reviewing agents found that this was the wrong quantity.

**What was known.** ATLAS (ATL-PHYS-PUB-2022-021) found fewer baryons in gluon jets in Herwig 7 than in Pythia 8, linked baryon and kaon energy to the jet response, and asked for a "careful comparison to the LEP e+e- data". In the ATLAS Herwig 7 samples the kaon fraction is *lower* than in Pythia 8. In the CMS samples it is 41 to 44% higher (R6). DELPHI wrote in 2000 that Herwig 5.8 has too few kaons and protons in gluon jets. New here, as far as I found: the comparison for the CMS settings of Herwig 7 and what it does to the CMS flavour difference.

**Limits.** Protons stand for neutrons (isospin). The LEP numbers are counts, the response uses momentum shares. Gluon jets at LEP have about 24 GeV. The slopes come from simulation. The LEP selection is a simplified copy, without detector and without the tag purity unfolding.


**Coupling.** The LEP events use the value of the tune (0.118), the public Herwig multijet sample 0.1244. The rates change by less than 2% between the two, but the total response of gluon jets by -0.14 +- 0.07% (`../10_gluon_jets/RESULT_COUPLING.md`). At equal coupling the +0.04 could be up to 0.14 higher.

**u, d, s jets.** The quark row above contains b and c jets. With the DELPHI numbers for events without them: Herwig kaons 1.40 +- 0.06, protons 0.77 +- 0.06; Pythia 1.02 +- 0.05 and 1.06 +- 0.07 (`python -m jetscope.settings`). The quark number with LEP rates becomes -0.64 +- 0.11 +- 0.15. Where the extra kaons come from: [case 14](../14_strange_setting/RESULT.md).

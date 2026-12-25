# The open question of a CMS thesis (2026-12-24 and 25)

A. Potrebko (PhD thesis, Riga 2025, private work, section 6.4.5) found: for b jets of 750 to 1000 GeV the response in Herwig 7 rises by 6% with the distance the b hadron flies before it decays. In Pythia 8 it hardly moves. The reasons "are not yet known"; the thesis suspects "the detector simulation or reconstruction". This is the test of that suspicion.

![Response against flight distance](../../figures/fig_thesis.png)

| Rise of the median response, 10 to 20 cm over 0 to 0.5 cm | A: 750 to 1000 GeV, as in the thesis | B: 1000 to 1500 GeV |
|---|---|---|
| Herwig 7 as simulated | +6.3 ± 0.5% | +6.2 ± 0.5% |
| kaon copies taken out | +1.7 ± 0.3% | +1.9 ± 0.3% |
| **copies of kaons and other hadrons taken out** | **+1.2 ± 0.3%** | **+1.2 ± 0.3%** |
| Pythia 8 | +0.3 ± 0.2% | +0.3 ± 0.2% |
| Share of the extra rise, kaons only | 0.77 ± 0.06, **PART OF IT** | 0.73 ± 0.05, **PART OF IT** |
| Share of the extra rise, all copies | 0.85 ± 0.06, **EXPLAINS IT** | 0.84 ± 0.05, **EXPLAINS IT** |

**How it was decided.** Two tests, each with its rule committed first ([PREREG.md](PREREG.md)).
1. Kaons only, set A: "part of it". Jets without a kaon copy still rose 1.5 ± 0.6 points more in Herwig.
2. The first candidate for the rest was other hadrons with the same status code (mostly heavy rho mesons). Same rule, and a second set of jets (B) that had not been looked at for this question. "Explains it" in both.

The factor for the copies (0.925 of their momentum) comes from other samples and is not fitted here. That the same CMSSW setting removes both kinds of copies was tested with identical events: [kaons](../2_kaon/RESULT_C1B.md), [other hadrons](../2_kaon/RESULT_C1D.md).

**What stays.** After the correction Herwig still rises 0.9 ± 0.4 (A) and 0.9 ± 0.3 (B) points more than Pythia. The rule allows 1.5 points, but both sets agree in sign and size, so this is probably real. Not explained yet. So: the double simulation makes about 85% of the rise, not all of it.

**How this result was nearly lost.** The first draft of the proposal said that the kaon fault "is the cause" and did not mention the verdict "part of it". A reviewing agent found the omission. The second test was made after that.

Repeat it: `python -m jetscope.thesis` (one row per jet in `tables/thesis.npz`; made by `k5b_extract.py` from the public records 63100 and 63104).

Difference to the thesis: its Herwig slice comes from the early part of 2016, this one from the late part; its Pythia slice is from 2018. Bootstrap errors differ slightly between runs with 200 and 400 rounds.

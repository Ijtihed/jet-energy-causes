# Case 1: why do gluon jets respond 1.1% higher in `a` than in `b`?

**Short answer.** No fault in the detector chain is seen. The generated jets differ, and that explains +0.86 ± 0.09 of the +1.10 ± 0.18%. The leftover, +0.24 ± 0.15%, is compatible with zero. Best explanation: `a` turns partons into hadrons with other settings, namely a colour reconnection model that can form junctions (reconnection rearranges the strings between partons before they become hadrons), with less strangeness and fewer baryons. This is inferred from fingerprints in the tables; no simulation was run to test it.

Data: `a` 46,000 and `b` 158,000 independent events, probably top pairs. Jets 50 to 300 GeV, |eta| < 1.3. Differences are a minus b at equal jet pT, errors from leaving out event blocks.

## 1. Detector and reconstruction: alike within the precision
- Response per unit of momentum share, 13 truth features fitted together, all jets: chi2 11.8 for 13 (p = 0.55). Slope differences: K0L -0.007 ± 0.006, K0S +0.001 ± 0.005, neutron -0.003 ± 0.007, on slopes of -0.24 to -0.34. A change above about 6% in these slopes would have shown (3 sigma).
- The standard scan by species and distance of origin finds nothing (100 features in b jets, 26 in c, 8 in flavour 0).
- At equal content, all jets agree to +0.05 ± 0.06%, flat in pT, eta, phi and event number. The five reconstructed energy types follow the content (largest pull 1.8 of 20).
- **Loose ends**, which I read as fluctuations, unproven: in b jets alone the slopes disagree (p below 0.001 with block errors, 0.036 with per-jet errors; largest single pull 3.1; no effect on the mean). The resolution in `a` is 0.13 ± 0.06% narrower. The gluon leftover is uneven in isolation (p = 0.002, one of 16 maps).

## 2. How much is content

| jets | total % | content % | left % |
|---|---|---|---|
| gluon | +1.10 ± 0.18 | **+0.86 ± 0.09** | **+0.24 ± 0.15** |
| light quark | +0.28 ± 0.12 | +0.23 ± 0.05 | +0.04 ± 0.11 |
| c | +0.36 ± 0.16 | +0.13 ± 0.08 | +0.23 ± 0.14 |
| b | +0.02 ± 0.08 | +0.02 ± 0.03 | 0.00 ± 0.08 |

- Gluon content is 0.76 to 0.97 over four feature sets, slopes from `a` or `b`, with or without taus; reweighting `b` to look like `a` gives 0.89 ± 0.10. So about 80% is content.
- In the simplest fit (0.8 in total), 0.37 comes from species (fewer K0, neutrons, hyperons) and 0.44 from fewer, harder particles. The species changes seen in light jets, applied to gluon jets, give 0.30 ± 0.07; so roughly 60% is special to gluon jets.
- About 10% of the "gluon" jets are tau decays. Without them the effect is +1.12 ± 0.18.

## 3. What changes and what does not (ratios a/b)
- **All jet types, less strangeness:** Bs/(B0+B+) 0.926 ± 0.018; K±/pi in light jets 0.933 ± 0.010; phi/pi in light jets 0.83 ± 0.04 (two strange quarks: 0.93 squared is 0.86).
- **Fewer baryons, softer b:** b baryons/(B0+B+) 0.922 ± 0.023; Lambda/pi 0.85 to 0.94; b hadron momentum share -1.0 ± 0.15%.
- **Only gluon jets, fewer and harder particles:** number above 0.5 GeV -5.3 ± 0.3% (light +0.8 ± 0.3, b +0.3 ± 0.2); hardest particle +7.5%; width -2.9 ± 0.5% (b -0.1 ± 0.2).
- **Junctions:** quark pairs made at a string junction (status code 74) appear in 34 jets of 46,000 events in `a`, 3 of 158,000 in `b`: about 40 times the rate. In `a` 30 of 69 entries contain s, c or b quarks, in `b` 0 of 6.
- **Unchanged:** jets per event by flavour (within 1%, errors up to 1.4%), pT spectra, B*/B (1.002 ± 0.005), gluon splitting to b pairs (within errors).

## 4. Ranking (my judgement, as main cause of the gluon shift)
1. **Colour reconnection with junctions plus its retuned string parameters, about 85%.** *For:* the junction codes. A published CMS tune of this type uses 0.2 for strangeness and 0.078 for diquarks [1], the Pythia defaults are 0.217 and 0.081 [2]: ratios 0.92 and 0.96, matching the strangeness seen. Its string parameters also soften the b hadron (rough estimate -1.6%). Reconnection tunes give about 5% fewer charged particles in inclusive jets [1]. By default W and top decay products are not reconnected [3], which fits light, c and b jets barely moving. *Against:* heavy baryons fall more in gluon jets (Sigma 0.79 ± 0.03, Xi and Omega 0.70 ± 0.05) than in light jets (0.91, 0.89). *Guess:* shorter strings make heavy particles harder to produce.
2. **Another reconnection change (such as gluon-move) plus changed string parameters, about 6%.** Can also cut multiplicity by about 5% [1], but does not explain the junction codes. ***Test separating 1 and 2:*** simulate the same hard events with `b` settings, new string parameters only, new reconnection only, and both; repeat with gluon-move.
3. **String parameters alone, about 3%.** Explains strangeness and b hadrons, but should not move gluon jets by -5% and light jets by +1%. Same test.
4. **Parton shower change, about 3%.** Fits narrower gluon jets, but b and light jets do not narrow, and Bs/B should not change. *Test:* groomed subjets, shower-only variation.
5. **Changed flavour labels, about 2%; perhaps 25% as a contributor.** `a` has 6.6 ± 0.6 more gluon jets per 1000 events with under 11 particles, and 4.8 ± 1.9 fewer such light jets, so some relabelling is possible. Not everything: gluon jets with 17 or more particles drop by 11.7 ± 1.7 without a matching gain elsewhere, and light plus gluon jets together still show +0.52 ± 0.10%. *Test:* label by matching to hard-process partons.
6. **Detector or reconstruction fault, about 1%.** Could still hide in the leftover. *Test:* identical generated events through both chains.

## 5. What these tables cannot decide
- Whether the +0.24 ± 0.15% is a fluctuation, content missing from the table, or a small fault. This needs about 3.5 times more events in both samples, or identical events through both chains.
- How the gluon change divides between reconnection and string parameters, which changed together. The "60%" assumes light jets measure the second.
- The exact model and parameter values, and which sample is closer to real data.
- Pileup and calibration conditions directly (only indirect limits).

## 6. All tests made
Standard comparison (b, c, flavour 0); about 50 composition and shape variables per flavour; jet rates; pT spectra; status codes; decayed species; tau removal; content split and reweighting; species slopes; energy types; residual maps; resolution; particle ratios; b hadron share; losses by particle pT and distance; string-formula estimate; `b` against itself (gluon -0.09 ± 0.16; b-jet leftover +0.15 ± 0.09).
**Showed nothing useful:** W-mass pairs against unpaired light and c jets (too few jets); even or odd charged count in the extra few-particle gluon jets, a search for neutral systems (excess 3.3 ± 0.4 and 3.3 ± 0.5 per 1000 events); common events in `a` and `b` (none beyond chance); jet area; isolation.
After this many looks, single 2 to 3 sigma effects should not be trusted. The main claims rest on effects of 4 sigma or more, or repeated across jet types.

Prior knowledge used: that such tunes exist, and their published values. No dataset names or public event records were consulted.
[1] https://arxiv.org/html/2205.02905v3 (parameter table; text on Fig. 16, 7 TeV). [2] https://pythia8.web.cern.ch/manuals/pythia8319/FlavourSelection.html [3] https://pythia8.web.cern.ch/manuals/pythia8319/ColourReconnection.html (status codes: ParticleProperties.html, same manual). Scripts: `blind/case1/work/` on the VM.

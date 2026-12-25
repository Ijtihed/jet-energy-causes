# S2. Budget of the Herwig 7 minus Pythia 8 response difference, all jet types (2026-12-24, 19:25)
**Update (R4, same day):** the top-pair samples used here hold different W decays (Herwig all, Pythia one lepton). With equal processes and relative to light jets the split is in `../8_b_minus_light/RESULT.md`. That table replaces this one. The +0.30 rest of b jets alone becomes +0.25 +- 0.05 (55 terms).
Exploratory summary with the frozen script (`python -m jetscope.compare`), 200,000 events per sample, 50 to 300 GeV, |eta| < 1.3. Not a new hypothesis test. All in % of the mean response.
Second error on the rest: 10% of the content part (experiment E0).

| Jets | Total | Particle content | Kaon simulated twice | Unexplained rest |
|---|---|---|---|---|
| b, top pairs | **+0.02 +- 0.05** | -0.64 +- 0.03 | +0.34 +- 0.01 (+0.03 from other decays in flight) | **+0.30 +- 0.05 +- 0.06** |
| c, top pairs | -0.65 +- 0.11 | -0.70 +- 0.05 | +0.19 +- 0.02 | -0.14 +- 0.11 +- 0.07 |
| light, top pairs | -0.39 +- 0.06 | -0.59 +- 0.03 | below threshold | +0.19 +- 0.05 +- 0.06 |
| b, multijet | -0.36 +- 0.13 | -0.73 +- 0.06 | +0.45 +- 0.04 | -0.09 +- 0.14 +- 0.07 |
| c, multijet | -0.33 +- 0.11 | -0.46 +- 0.04 | +0.23 +- 0.02 | -0.09 +- 0.11 +- 0.05 |
| light, multijet | -0.43 +- 0.03 | -0.51 +- 0.01 | below threshold | +0.08 +- 0.02 +- 0.05 |

**Main point.** For b jets in top pairs the two programs agree within 0.05%, and that agreement is an accident: parts of -0.64, +0.34 and +0.30 cancel. Whoever takes the size of the total difference as the uncertainty would get zero.

**The rest in top pairs** (`answers/budget/rest3_*.txt` on the VM). +0.30 +- 0.05 does not depend on the distance to the next jet (0.32, 0.18, 0.43, 0.21), jet area, angle, number of jets in the event or momentum. So it is not crowding, although the two samples contain different W decays. Its cause is unknown. It is 2.6 errors away from the multijet value (-0.09 +- 0.14), so it may be special to top pairs. This is an open question, not a result.

The script also flagged a1 mesons made beyond 3.59 cm (12 sigma, effect 0.03%), status codes 2 and 11 against 2. INFERENCE: the same double simulation, for products of b hadrons or taus that decay in flight.

**Added 22:48.** Two causes excluded with rules (R1 pileup subtraction, R2 packing of tracks). With 55 content terms the rest is +0.28 +- 0.05 here and also +0.17 +- 0.02 in light multijet jets, so it may be common to all jets (R2, exploratory).

## Correction of an earlier claim (K4), found by this summary
K4 said that three quantities (long-lived neutral hadrons, baryons plus kaons in one number, particle count) leave +0.03 +- 0.07% for b jets in top pairs, that is, nothing. **That was an accident of the description.** With the same three quantities the new, larger sample gives -0.05 +- 0.05%. With seven finer descriptions it gives +0.30 to +0.39 +- 0.05%. The reason: Herwig has 3.3 points more hyperon momentum (Lambda and heavier) in these jets, and hyperons respond 0.22 lower per unit of share. Putting them in one number with protons and charged kaons, which respond normally, hides it: the content part drops from -0.64 to -0.29.
The K4 sentence "content explains all of it" is withdrawn for b jets in top pairs. For multijet jets it stands.

For light jets in top pairs the rest depends on the description: +0.01 (two shares) to +0.19 (all ten). Quoted as +0.19 with an extra error of 0.1.

Where the +0.30 sits: b-meson jets +0.37 +- 0.05; jets without a hyperon +0.32 +- 0.05; without a lepton +0.28 +- 0.07; the cleanest class (b meson, no hyperon, lepton or far kaon) +0.28 +- 0.07. So it belongs to all b jets of the top-pair pair of samples, not to one species. Files: `answers/budget/lists_*.txt`, `hyp.txt` (VM).

Lesson for the method: report the rest for several descriptions, never for one.

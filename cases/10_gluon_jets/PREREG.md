# R6. Gluon jets and light-quark jets by cause

Written 2026-12-24 (time: see commit), before any gluon label is joined to the particle tables.

**Why.** The supervisor names the gluon jet energy scale as the obviously badly modelled effect. In the flavour uncertainty in use, gluon jets carry the largest number: +1.25% at 100 GeV and +0.96% at 200 GeV (relative to the Z + jet mixture). So far this project treats gluon jets only inside "light jets" of multijet events, because the public Herwig files carry no parton label.

**Label.** Agent F found that Herwig multijet files store the matrix-element partons of the wrong event, and repaired this for 23 to 28% of the events (NanoAOD record 63117, `agents_raw/F_data.md` sec. 3.2; share of wrong pairs 3 to 4% by the model). Now:
- Herwig: jets of the MiniAOD tables (63116) are matched to jets of the repaired NanoAOD events by generated pT, eta and phi (same generated jets, so the match must be exact to rounding).
- Pythia: the matrix-element partons are read from the MiniAOD files of 63118 for the same events as in the tables. No repair needed.
- Both: a jet without b or c hadron gets the type of the nearest outgoing matrix-element parton within 0.25: gluon, or u, d, s ("quark"). Jets without a parton are left out.

**Measured,** Herwig minus Pythia, central jets, steps 50 to 100, 100 to 200, 200 to 300 GeV and all together, errors from 40 event blocks:
1. Total for gluon, quark, and gluon minus quark.
2. Gluon relative to the Z + jet mixture of R5 (-0.324 +- 0.126%), the CMS quantity, next to the number in use.
3. Split of each into content, kaon fault, rest (55 terms as in R4).
4. The effect of setting the kaon rates of both programs to the values measured at the Z (method of S1), for gluon, quark, and their difference. Baryons next to it, descriptive only (S1 showed that the Z rates do not transfer for baryons).

**Checks before reading a result.** (a) At least 95% of the jets of matched events agree in pT, eta, phi. (b) The labelled Herwig jets, all types together, have the same mean response as all Herwig light jets with a parton-like selection: the difference between labelled and unlabelled *events* is within 3 errors. (c) Share of gluon jets among labelled jets is printed for both programs. (d) Agreement with agent F's totals from NanoAOD (gluon -0.25 +- 0.06% at 100 to 130 GeV) within 3 errors.

**Rules.**
- NUMBER IN USE TOO LARGE FOR GLUONS (for these two programs) if the number in use at the step's momentum is above our value (2.) by more than 2 errors, statistical plus 0.1% for the label.
- CANCELLATION if setting the kaon rates to the measured values changes gluon minus quark by more than 3 errors *and* by more than 0.1%. Otherwise: kaon rates act on both types alike, and the statement "the programs agree on gluons" does not hide a kaon problem.
- The rest of gluon minus quark: OPEN above 2 errors, otherwise CONSISTENT WITH ZERO.
Whatever comes out is reported in the proposal's result list or in its limits.

**Seen before.** Agent F's totals (NanoAOD, same events in part): gluon -0.25 +- 0.06 (100 to 130), quark -0.78. So the size of the total is known. The split, the kaon part and the baryon part are not.
**Expected (INFERENCE):** kaon fault below 0.05%; kaon content moves both types by similar amounts.

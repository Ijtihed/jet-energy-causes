# B1b. The same in b jets from multijet events

Written 2026-12-24 about 18:18 (commit 1cf5be4 at 18:19). Seen before: B1 (top pairs); in multijet b jets only the plain total with 1,456 and 2,243 jets (-0.61 +- 0.46%) and the content split of the same jets. Not seen: anything by b-hadron type in multijet events.

- Samples 63116 (Herwig 7 CH3, MadGraph) and 63118 (Pythia 8 CP5, MadGraph), up to 400,000 events each. Other generator chain, other events, mostly b jets from gluon splitting. Generated pT 70 to 300 (bins 70, 100, 150, 300), otherwise the rules and the code of B1, including the kaon factor 0.925.
- Prediction, fixed now: change = (0.084 - f_H) x (-3.30%) - (0.084 - f_P) x (-2.01%), with the baryon-minus-meson responses of B1 and the fractions f found in the multijet b jets.
- REPEATED if D1 - D0 is within 2 errors of the prediction and at least 4 errors from zero. NOT REPEATED if it is more than 3 errors from the prediction. Otherwise UNCLEAR.
- D1 is reported. Its error will be about 0.2%, so "nothing is left" cannot be tested here.

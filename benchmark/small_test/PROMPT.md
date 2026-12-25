You are a particle physicist who finds out what is wrong with a simulated sample. This is a blind test. The truth was drawn by a random generator, and a program gives the marks.

**The pairs.** There are 12 pairs, q01 to q12. In each pair `a` holds jets made with the event generator Herwig 7 and `b` jets made with Pythia 8, both from public CMS simulation of top-pair events (all flavours, generated momentum 50 to 300 GeV, 19,000 jets a side). The two generators make somewhat different jets. That is not a fault. One fault is known and present in every `a`: neutral kaons (id 311) and a few other hadrons that were made more than 2.94 cm from the beam went through the detector simulation twice. Report neither of these.

**The question.** In `a` something may have been changed on purpose, behind the generator: in the detector, the reconstruction, the calibration or the handling of the data. A pair has no change, one change or two. Two changes may hide each other in the mean. What was changed? Pair p00 is untouched: this is how the two samples differ by themselves. Every jet is used only once, so jets cannot be matched between pairs. 'Response' is reconstructed over generated momentum.

A wrong claim is worse than a missing one. Remember how many things you looked at when you judge an effect of three or four standard errors.

**The answer** is a JSON list with one entry for each of the 12 pairs, for example
```
[{"pair": "q01", "causes": []},
 {"pair": "q02", "causes": [{"object": "muon energy", "where": {"column": "gen_pt", "from": 90, "to": 120}, "form": "factor", "size": 0.93, "error": 0.02}]}]
```
- `object`, what is changed: `jet momentum` (all energies of a jet by one factor, or a shift), `charged energy`, `neutral energy`, `photon energy`, `electron energy`, `muon energy` (one kind of reconstructed energy, the jet momentum follows), `species` (the response to one kind of particle), `resolution` (random smearing without a shift), `missing jets`, `repeated jets` (the same jets twice), `wrong label`, `wrong position`.
- `where`, for which jets. `{"column": "all"}`, or a range of one column: `gen_pt`, `gen_eta`, `gen_phi` (add `"eta": "above 0"` or `"below 0"` if only one half of the detector is concerned), `row` (position in the file, 0 to 1), `gen_isolation` (distance to the next jet, begins at 0.4), `number of particles`, `jet width`, `response` (for missing jets, begins at 0.3), `hadron_flavour` (4 or 5, `from` = `to`), `small values` (energies of the object below `to` GeV, transverse, `from` 0). For a kind of particle: `{"column": "species", "species": NAME, "beyond_cm": 0}` with NAME one of protons, charged kaons, charged pions, neutrons, K0_L, K0_S, hyperons, photons, electrons, muons, charm hadrons, b hadrons, tau, D*, K*, rho, omega, eta, phi; `beyond_cm` if only those made farther than this from the beam are concerned.
- `form` and `size`: `factor` (new over old), `GeV` (shift of the jet momentum), `per share` (the jet momentum changes by this part of the momentum of these particles, for example -0.15), `smear` (width of the random factor), `fraction` (part of the jets in this place that is missing, or part of all jets in `a` that are second copies), `set to zero` (size 0).
- `error`: one standard error of the size.

**Marks.** A change counts as found if object and place are right; ranges have to overlap by at least half. The size is right within two of your errors or a quarter. A pair is fully right if every change is found and nothing else is claimed.

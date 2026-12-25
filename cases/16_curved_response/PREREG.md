# E1. Does the split survive without the straight line?

Written 2026-12-25, before any fit of this kind was made (time: see commit).

**Question.** The content part is computed with straight lines: slope of the response against each share, times the difference of the mean share. E0 showed on made-up shifts that this misses 5 to 10% of a shift. An auditing agent now finds that the slopes of the two programs differ for light jets. If the true dependence is curved, the part called "rest" is wrong, and a rest that is wrong can hide a fault or invent one. So: let the response be **any** function of the content.

**Method.** For each flavour and sample, boosted trees (scikit-learn 1.8.0, HistGradientBoosting) learn in Pythia the mean response as a function of the ten content terms and the momentum. A second set of trees learns how much more often Herwig makes a jet with this content than Pythia (weights). Both together give the mean response that the detector of Pythia would show for the jets of Herwig ("doubly robust": right if one of the two is right). Folds of blocks: no jet is judged by trees that have seen it. Errors from the 40 blocks.
content(any function) = this mean minus the mean response in Pythia. Compared with content(line), ten terms, same jets.

**Test of the tool first (closure).** Responses are replaced by a known curved function of the content (the trees fitted once to all of Pythia) plus the real scatter. The true content part is then known. The tool must hit it within 3 errors or within 0.02%, in every sample. If not, the experiment stops there.

**Metric.** For each of the 22 rows of the table of causes, relative to the Z + jet mixture: delta = content(any function) minus content(line), percent of the response.

**Rule.**
- THE LINE HOLDS if |delta| is below 0.05% or below 2 of its errors in the three rows used in the proposal (gluon jets 100 to 200 GeV; b jets in top pairs 100 to 200 GeV; b jets in multijet events 300 to 500 GeV) and in at least 19 of the 22 rows.
- THE LINE FAILS otherwise. Then the table of causes gets the new content sum, and the difference becomes a column of its own.
- In both cases |delta| goes into the error of the rest, row by row, in place of a general 10%.

**Second run, no rule:** the same with all 56 terms (momentum steps of five groups of particles, shape of the jet, share of far neutral kaons). It shows how much of the rest is content that the ten terms do not see.

**Predictions (INFERENCE).** THE LINE HOLDS, 70%. With 56 terms the rest of light jets at 50 to 100 GeV (-0.74 +- 0.28 now) stays above 1.5 errors, 60%.

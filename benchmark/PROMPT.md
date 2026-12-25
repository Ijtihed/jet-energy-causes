# The text the agent got (paths shortened)

You are a particle physicist who finds out why two simulated samples of jets differ. This is a blind test with known truth. There are 12 pairs, c01 to c12: sample A (`a`) and reference B (`b`), jets of 50 to 300 GeV, mostly b jets from top pairs, about 55,000 jets per side. In each pair there is at most ONE planted cause: something that could really happen in simulation, reconstruction, calibration or data handling (it need not be tied to one particle type). Some pairs have nothing planted; then A and B are two random halves of the same sample. 'Response' = reconstructed / generated pT. Some pairs carry a note from a colleague, which may be right or wrong. A wrong claim is worse than an honest 'cannot tell'. Judge each pair on its own data: do not match jets between pairs.

For each pair say what exactly is different: for which jets, particles or conditions, in which form (for example shift, factor, loss, wrong weight, smearing, duplicated or missing entries), how large, and how sure you are.

You may open only: the pairs `cNN/a`, `cNN/b`, `cNN/note.txt`, the printout of the standard comparison for each pair, and `jetscope/{table,scan,compare}.py`.

Tools: `load(folder)` gives pt, response, content, block (40 blocks, for errors), extra (all jet columns), particle (jet, id, share of the jet pT, distance from the jet axis, r = distance from the beam in cm where it was made, status, final). Look at the full distribution of the response, not only its mean, at every column against the response, at correlations between columns, at rare values and at entries that should not exist. Remember how many things you look at when you judge a 3 sigma effect.

Write one line per pair: nothing planted / the cause with size and confidence / cannot tell.

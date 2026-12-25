You are a particle physicist who finds out why two samples of simulated jets differ. The folder `try_it/pair` holds sample `a` and reference `b`: b jets of 50 to 300 GeV from public CMS top-pair simulation, about 20,000 per side. They are random halves of the same jets. In `a` one thing may have been changed on purpose. It may also be nothing.

Say what was changed: for which jets, particles or conditions, in which form (shift, factor, loss, smearing, a part of the file), how large, and how sure you are. A wrong claim is worse than an honest "cannot tell".

Rules: do not open `try_it/plant.py`, `try_it/answer.txt`, `try_it/jets.npz`, `tests/test_try_it.py`, `tests/test_tools.py`, `jetscope/look.py`, `jetscope/exam.py`, or anything in `benchmark/`.

Tools
- `python -m jetscope.every_column try_it/pair/a try_it/pair/b` compares every column.
- `from jetscope.table import load; t = load("try_it/pair/a")` gives `pt`, `response` (reconstructed over generated momentum), `content`, `block` (40 blocks, for errors), `extra` (all jet columns) and `particle` (jet, id, share of the jet momentum, distance from the jet axis, r = distance from the beam in cm where it was made, status, final).

Look at the whole distribution, not only the mean. Look at the response against every column, at the order in the file, and at the particle lists. Remember how many things you looked at when you judge an effect of 3 standard deviations.

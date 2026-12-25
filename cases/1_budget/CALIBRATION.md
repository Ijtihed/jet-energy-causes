# E0. How good is the linear content estimate? (2026-12-24)
Written after a hint in the development set of the benchmark: content parts came out 0.07 to 0.13 points too small in five of five pairs. Exploratory, no rule set beforehand.

Test: slopes from one half of the Pythia top-pair sample; in the other half the share of one species is pushed up or down with weights, so the true shift is known and noise mostly cancels. 119,825 b jets and 102,648 light jets, 10 content columns, both directions.
- Largest miss: 0.07 points (hyperons in b jets, true shift -0.60).
- Typical miss: 5 to 10% of the shift, mostly towards zero when a share goes down.
- Kinks in every column, or slopes that change with momentum, repair part of it (light jets, shares going down) and not all.
**Use:** every content part carries an extra error of 10% of its size. Files: `content_bias.py`, `output_5.txt`, `output_0.txt`.

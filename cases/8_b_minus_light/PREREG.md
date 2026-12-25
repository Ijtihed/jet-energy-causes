# R4. The same top-pair process in both programs

Written 2026-12-24 (time: see commit), before the two new samples were read.

**Why.** Record 68046 (Herwig 7) holds all W decays. Record 67992 (Pythia 8) holds only events with exactly one leptonic W. So the top-pair comparison mixes two generators and two processes. I had noted this as a detail in S2. The agent of R3 put it first on its list. It has to be repaired whatever the size.

**Repair.** Read the two missing Pythia samples: 67840 (TTToHadronic) and 67800 (TTTo2L2Nu), same campaign and tune. Mix the three Pythia samples with the measured W decay fractions: hadronic 0.457, one lepton 0.438, two leptons 0.105, per generated event. Then repeat, with nothing else changed:
1. the budget of S2 for b, c and light jets in top pairs (ten terms),
2. the rest with 55 terms (R2 follow-up).

**What is decided by it.**
- The new table replaces the old one in the proposal, the note and the demo, whatever it says. The old one stays in S2 with a note.
- PROCESS MATTERS if the rest of b jets or light jets moves by more than 3 errors of the difference. PROCESS EXPLAINS THE REST if in addition the new rest (ten and 55 terms) is within 2 errors of zero (statistical plus 10% of the content part). Otherwise the rest stands as unexplained.
- Prediction, INFERENCE: b jets move little (the b jet does not know the W decay), light jets more.
**Null check:** Pythia hadronic against Pythia one-lepton, b jets, 55 terms: how large is the rest between two processes of the same generator? Reported, no rule.

## Amendment (2026-12-24, 23:01, while the samples are being read, nothing computed from them)
A sceptical reviewer pointed out: for a flavour uncertainty the quantity is the difference *between flavours* in the same samples, not the difference of one flavour. CMS uses it relative to the Z/photon + jet mixture (arXiv:1607.03663, sec. 7.3). The reviewer computed from the S2 table, without block errors: b minus light in top pairs +0.41 +- 0.08 = content -0.05, faults +0.37, rest +0.11 +- 0.07.
So this is now the **main quantity**: (Herwig minus Pythia for b jets) minus (the same for light jets), split into the same parts, errors from the event blocks with both flavours left out together.
- Top pairs with equal processes, 50 to 300 GeV, and in the bins 50-70, 70-100, 100-150, 150-300. Ten terms, and 55 terms next to it.
- Multijet events 63116/63118 the same way.
- High momentum: records 63076 (Herwig) and 63078 (Pythia), HT 1000 to 1500, jets of 500 to 1000 GeV, about 100,000 events each, to be read afterwards.
**Rule.** FAULT DOMINATES if, for b minus light in top pairs, the fault part is above 3 errors and larger than both the absolute content part and the absolute rest, with ten and with 55 terms. The rest is OPEN if it is above 2 errors (statistical plus 10% of the content part), otherwise CONSISTENT WITH ZERO. Whatever comes out goes into the proposal.
Seen before: the S2 table and the reviewer's arithmetic. So the direction is known; the size with equal processes and block errors is not.

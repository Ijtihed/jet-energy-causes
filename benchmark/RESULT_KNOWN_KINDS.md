# T1 result: planted causes of known kinds (2026-12-24)
Two sets of 16 pairs. Truth fixed before, seeds from a commit. "Fully right": every planted cause named, sizes within 2 errors, nothing accused wrongly, nothing invented.

| | Script | One-shot AI | Agent | Agent against script (rule: 3 more = better) |
|---|---|---|---|---|
| First set | 12 | 7 | 14 | tie |
| Second set, cleaned | 13 | 5 | **16** | **better** |
| Both | 25 of 32 | 12 of 32 | **30 of 32** | |
| Pairs with a false accusation | 0 | 0 | 0 | |
| Follow-up simulations used (units; 250 allowed per set) | 91, 174 | none | 206, 69 | |
| Time per set | under a minute | under a minute | 6 and 20 minutes | |

**The first set had a leak, and the agent reported it.** Planted effects changed the reconstructed momentum but not the energy columns beside it. The agent says it did not use this. The clean set has no such columns, and a new agent solved it.

Notes
- The two misses of the first set are w08 (planted size below 0.001%, out of reach for anyone) and w14 (a fault of 0.09% against an error of 0.08%).
- What the script misses and the agent finds: faults of particles that reach the detector when another part cancels them, a selection, a fault hidden behind a missing particle type.
- The agent lists further hints in the made-up data: sample sizes that show an enriched sample, notes that are always wrong, sharp edges at round numbers. A better set would hide these.
- The weakest answer of the second set is w08 (0.15%, third species tried).
- Transcripts were searched for forbidden files: none opened. Memory limit: the second agent went over its limit once and the machine ran out of memory at 22:47. An idle session of mine and some desktop services were stopped. Since then all runs share a hard cap.
- All solvers are Claude models. Two runs, one per set.

**Fair summary.** For causes of known kinds the agent is somewhat better than the script (30 against 25 of 32) and much slower. By the rule fixed beforehand it is "better" in the second set. An exact sign test gives p = 0.25 there (3 pairs to 0), so this is no evidence yet. An audit added on 2026-12-25: in the cleaned set the number of jets still gives away the pairs with an enriched sample, and script and agent could ask for new simulated samples (`probe`) while the one-shot AI could not.

# An open question, given to one agent (2026-12-24)

**Question.** With the same particle content, Herwig and Pythia jets still respond a little differently: +0.17 +- 0.02% (light jets in multijet events), +0.23 +- 0.05% (light jets in top pairs), +0.28 +- 0.05% (b jets in top pairs). Why? Nobody in this project knew.

**Work.** The agent had the particle tables and public source code. It had to write down each idea with a prediction before the test. It ran 31 tests in about an hour. Its log and report are here unchanged (`AGENT_LOG.md`, `AGENT_REPORT.md`).

| Idea | What the test said |
|---|---|
| The description of the content is too coarse | Right for light jets: a finer one halves the rest |
| The two top samples are not the same process | A small part for light jets, about 0.05% |
| Tracks are lost to a second vertex close to the main one | **A real effect**: b jets lose 6.4 +- 0.1% when a second vertex lies within 0.5 mm. But the loss differs between Herwig and Pythia by only 0.044 +- 0.037%, against a prediction of 0.12 to 0.30. **The prediction failed** |
| Wrong main vertex, tails, extra energy, decays far out, leptons, beam spot, pileup | Excluded, with numbers |

**What is left:** b jets in top pairs, +0.20 +- 0.06% in the cleanest selection. Cause unknown.

**Along the way.** Jets of the *same* program respond differently in multijet and in top-pair events (0.45% for light jets). Most of that comes from the lost tracks (0.21 +- 0.02% measured directly) and from the energy subtraction (0.15 +- 0.01%). CMS knew the track loss and repaired it for Run 3 (CMSSW pull request 36639). The agent had the idea, the prediction and the first result before it opened the CMSSW source; the commit history shows the order.

**What was checked.** `CHECK.md`: the order of events, the CMSSW source and the pull requests, read by the main session. My own first note called the difference between the programs new. That was wrong, it rested on a fifth of the data, and it is corrected at the top of the file.

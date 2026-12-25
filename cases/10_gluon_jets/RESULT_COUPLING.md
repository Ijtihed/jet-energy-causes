# R7 result: NEGLIGIBLE for b relative to light jets; light and gluon jets move by about 0.2% (2026-12-25)

Rules: `PREREG_COUPLING.md`. Herwig 7 with the CMS settings, plain jet production, 48,000 events per setting and process, coupling 0.1244 against 0.118. Setting C (multijet order, coupling set back) gives the same events as setting T, so in this set-up only the coupling differs.

| Change of the response through the content, 0.118 to 0.1244, % | Slopes of Pythia | Slopes of Herwig |
|---|---|---|
| b jets | -0.06 +- 0.05 | -0.08 +- 0.05 |
| light jets | **-0.18 +- 0.04** | -0.18 +- 0.04 |
| b minus light | +0.12 +- 0.07 | +0.10 +- 0.07 |
| share of far kaons in b jets, ratio | 0.95 +- 0.07 | |

**By the rule: NEGLIGIBLE** (b minus light below 2 errors with an error below 0.1%, far kaons changed by less than 10%).

**Pure gluon jets** (R8 set-up, `r8_coupling.py`, descriptive): the higher coupling lowers the response by **-0.14 +- 0.07%** at 100 to 200 GeV (-0.11 +- 0.05% for 50 to 300 GeV), quark jets by -0.13 +- 0.11%. Kaon and proton rates change by less than 2%. (Nine runs of 6,000 events per setting for gluon jets. A first look with three runs gave -0.24 +- 0.12%.)

**What it means.** The kaon fault and the b results do not depend on the coupling. The gluon numbers of R6 do a little: the Herwig multijet sample has the higher coupling, the Z + jet reference has the lower one. At equal coupling the gluon difference would be higher by the amount above, so relative to Z + jet about +0.2% instead of +0.06% at 100 to 200 GeV. The number in use is +1.11%.

**Order of events.** A first reading with 24,000 events per setting gave b minus light +0.17 +- 0.11%: UNDECIDED, because the error was above 0.1%. More events were made to reach the error that the rule asks for. This extension was announced but not written into PREREG_COUPLING.md beforehand. It was decided by the error, not by the value.

**Limits.** Plain 2 to 2 production, no merging. The merged samples differ in more settings (RESULT_T3). The response is not simulated, only its part through the content.

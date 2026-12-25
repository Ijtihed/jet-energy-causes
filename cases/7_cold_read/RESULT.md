# T3 result: cold read of two configurations (2026-12-24)
| | Coupling found | Both values | Cause named | Minutes | False claims after checking |
|---|---|---|---|---|---|
| Agent with tools, 1 | yes (99% sure) | 0.1244 and 0.118 | yes, file and line | 5.4 | none found so far |
| Agent with tools, 2 | yes (98%) | 0.1244 and 0.118 | yes, file and line | 6.2 | none found so far |
| One-shot, two files only | suspected (88%) | no ("probably 0.124 to 0.127") | order, yes | 1.5 | not checked |

Then the program itself was asked (published merged setup, CMSSW_10_6_30_patch1, `get` lines, `get_fx.py`). It confirms what both agents had read from the source for the merged multijet sample:

| Setting | Request suggests | Program runs with |
|---|---|---|
| Shower strong coupling | 0.118 | **0.1244** |
| Recoil scheme | Q2 | **DotProduct** |
| Primordial transverse momentum | 2.2 GeV | **0** |
| `MaxPtIsMuF` | Yes | **No** |
| Remnant parton densities | LO set | **not set** (falls back to the main set, by the source) |
| Kinematics options | same as top pairs | General / Rapidity |
| Gluon splitting to strange quarks | off in 7.1 | **on**, with PwtSquark 0.737 |

Agent 2 also wrote, from the settings alone, "too much strangeness is likely (70%)". Our runs at the Z pole (B2) had measured exactly that: kaons 28 to 35% above LEP data. The agent did not know this.

Fair reading
- The question mentioned the order in which blocks are applied. That helps, and the one-shot answer used it.
- Both agents had one line of campaign memory in their context (kaons simulated twice). It does not touch these settings.
- CMS has since changed recoil scheme, primordial momentum, `MaxPtIsMuF` and remnant densities for merged samples (pull request 52131, October 2026). So four of these are known and fixed there. The coupling: no public mention found.
- Not run: the size of these differences in jets. Not checked by running: the "highest multiplicity" flag that both agents say is never reset (`FxFxHandler.cc` lines 526 and 596).

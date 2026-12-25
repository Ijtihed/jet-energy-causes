# Unlisted causes, first round: agent BETTER than script and one-shot by the rule (2026-12-24, 22:44)
**Read together with RESULT_2_GENERAL.md:** a stronger baseline (general comparison read once by an AI) finds 7 of the 8. "Agent 8, script 0" alone misleads.
Twelve pairs of samples, about 55,000 jets per side. Eight have one planted cause that my script was not written for. Four have nothing planted. A designer agent invented the causes without seeing the script. A judge agent marked shuffled answers by the designer's rules without knowing who wrote them. Rule for "better" in PREREG.md: at least 3 more found than the script, at most one more false claim.

| Pair | Planted | Script | One-shot AI | Agent with tools |
|---|---|---|---|---|
| c01 | generated particles below 0.3 GeV missing | not found | not found | **found** |
| c03 | 18% of the events, one block, without the jet energy correction | not found | not found | **found** |
| c05 | constant extra 0.5 GeV per jet | not found | not found (close) | **found** |
| c06 | more baryons | not found | not found (close) | **found** |
| c08 | 13% of the "b jets" are not b jets | not found | partly | **found** |
| c09 | jets of low measured momentum missing | not found | not found, false claim (close) | **found** |
| c11 | photon energy lost in one slice of the calorimeter | partly | not found | **found** |
| c12 | tracks lost for charm hadrons made beyond 1.5 cm | partly (close) | found | **found** |
| c02, c04, c07, c10 | nothing | correct, 4 of 4 | correct, 4 of 4 | correct, 4 of 4 |
| | **found / partly / false claims** | **0 / 2 / 0** | **1 / 1 / 1** | **8 / 0 / 0** |

If every close decision is turned in favour of the other solvers: script 1 found, one-shot 1 found and 4 partly, no false claims. The verdict stays.

The agent also gave sizes: block 29,740 to 40,015 and "the reconstructed momentum there is exactly the raw sum" (c03), 0.49 +- 0.01 GeV (c05, planted 0.5), 13% (c08), threshold at 42 GeV (c09), a sharp start at 1.5 cm (c12). It rejected both wrong notes from the "colleague".
Cost: about 12 minutes, 11 computer calls, 243,000 tokens. The script takes seconds.

Checks: truth fixed before (md5 8738013590177fc65cb49bf8d562ca2f, committed). Script and one-shot answers stored before the agent finished. The agent's transcript shows no forbidden file.

**How far this carries**
- Designer, solver and judge are Claude models. A designer of the same kind may invent what a solver of the same kind thinks of. A set designed by a physicist would be the fair next test. That is a good first week with the group.
- One run, twelve pairs. Causes were made so that they leave a trace.
- The script could be extended for each of these causes now that they are known. That is the point: the agent finds the kind of cause, then a small test keeps it.
- With known kinds of causes the agent does not beat the script clearly (T1: 14 against 12 of 16, a tie by the rule).

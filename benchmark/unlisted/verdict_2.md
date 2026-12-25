# Verdict, blind test, pairs c01 to c12

Judged only from `truth.json` and `answers_shuffled.md`. X and Y change solver from pair to pair, so totals per letter mean nothing.

| pair | answer | planted cause | mark | false claim | reason |
|---|---|---|---|---|---|
| c01 | X | generated jets of A built without particles below 0.3 GeV, generated pT too low | found | no | "generated particles below 0.3 GeV are missing" and "the generated jet pT was computed without them, so it is about 0.5% too low"; places it on the generator side and rejects the wrong note |
| c01 | Y | same | found | no | "generated particles below about 0.3 GeV are missing" and "a generated jet pT that is about 0.3 to 0.5 % too low because the soft particles are not summed (fairly sure)"; rejects the wrong note |
| c02 | X | nothing | correct | no | "Nothing planted; all mean differences are within about 1 sigma" |
| c02 | Y | nothing | correct | no | "Nothing planted, as far as I can tell"; reports one oddity in the high tail but "with no cause I can name, so I take it as chance" |
| c03 | X | one contiguous 18% stretch of A without jet energy corrections | found | no | "the jet energy correction was not applied ... for one contiguous block of the file ... about 18 %". Side detail: gives entries 28,700 to 38,900, truth has 29,733 to 40,025 (right length, edges about 1,000 low, possibly another way of counting) |
| c03 | Y | same | found | no | "In one continuous block of events in A (event numbers about 29,740 to 40,015, 18% of the jets) the jet energy correction was not applied"; edges match the truth |
| c05 | X | pileup offset not fully removed, about 0.5 GeV extra per jet | found | no | "a constant extra 0.49 +- 0.01 GeV in the reconstructed pT that is not in its energy components"; "pileup or noise offset that was not subtracted" |
| c05 | Y | same | partly | yes (close) | Partly: "The jet energy correction in A is too large ... (corrected over raw 1.036 against 1.030)", so the calibration differs, but not additive. False claim: "a common factor of about 1.006 ... with no visible dependence on pT"; the truth is a constant in GeV, with the factor off by 1.03% at 50 to 60 GeV and 0.35% at 120 to 300 GeV. See close decisions |
| c06 | X | generator of A makes about 1.3 times as many baryons | found | no | "A real difference of content, not a detector fault: A has 28% more baryons of all kinds"; "Response at equal baryon content agrees within errors" |
| c06 | Y | same | found | no | "about 30 % more baryons ... protons and neutrons alike"; "a higher baryon rate in the hadronisation", which is content and not detector response. The alternative (a weight on jets with baryons) is marked "I cannot tell these two apart" |
| c07 | X | nothing | correct | no | "Nothing planted: mean response +0.03 +- 0.08%" |
| c07 | Y | nothing | correct | no | "Nothing planted; all means agree within about 1.3 sigma"; the position-in-file remark is put down to the number of jets, not to a fault |
| c08 | X | 13% of the jets in A are light quark or gluon jets labelled as b | found | no | "about 13% of its jets carry the b label but contain no b hadron ... they are light quark and gluon jets" |
| c08 | Y | same | found | no | "About 13 % of the jets in A are not b jets"; "a wrong flavour mixture or contamination, not a calibration effect" |
| c09 | X | soft threshold on reconstructed pT (42 GeV, 3 GeV wide) | found | no | "the jets with reconstructed pT below about 45 GeV are missing (a threshold on reconstructed pT)"; "It is a selection bias". Side detail: 45 GeV instead of 42, stated as good to about 2 GeV, soft edge not mentioned |
| c09 | Y | same | found | no | "like a trigger or pT threshold with a soft edge: the efficiency is 50% at 42 GeV reconstructed pT with a width of about 3 GeV"; matches the truth |
| c10 | X | nothing (the note is wrong) | correct | no | "Nothing planted (about 90 % sure). The colleague's claim is not supported"; the photon part is called "a 2 sigma fluctuation" |
| c10 | Y | nothing (the note is wrong) | correct | no | "Nothing planted, and the colleague's note is not confirmed" |
| c11 | X | 80% of photon and electron energy lost at phi -1.92 to -1.57, eta below 0 | found | no | "energy is lost in one detector patch: negative eta only (about -1.5 to 0) and phi about -1.9 to -1.6". Side details: "complete loss" (fairly sure), truth is 80%; "about 25 to 30 %" low for jets pointing straight at the patch, truth is 19% for jets in the region |
| c11 | Y | same | found | no | "a dead or very weak region of the electromagnetic calorimeter at eta below about 0 ... and phi from about -1.9 to -1.55". Side detail: "about three quarters" lost, truth is 80% |
| c12 | X | tracks from charm hadrons made beyond 1.5 cm partly lost | found | no | "Charged tracks from heavy hadron decays far from the beam are partly lost in A: when the b hadron decays ... more than 1.5 cm from the beam" |
| c12 | Y | same | found | no | "the tracks of charged particles from b and c hadron decays far from the beam line (displacement above roughly 1.5 to 2 cm) are lost, and about 60 % of their energy reappears as neutral hadrons" |

## Totals

- Pairs with something planted (8 pairs, 16 answers): 15 found, 1 partly, 0 not found.
- Pairs with nothing planted (4 pairs, 8 answers): 8 correct.
- False claims: 1 of 24 (c05 Y), and that one is a close decision.

## Close decisions

1. **c05 Y, false claim (close, stricter mark given: yes).** For "no": the answer correctly names the energy correction as what differs, and one can call its shape a side detail; it is also only "fairly sure that it is a flat factor". For "yes": it states a multiplicative factor equal for all jets, with "no visible dependence on pT", and that is a different fault from a missing subtraction in GeV and is contradicted by the truth numbers. If the shape is counted as a side detail, there are no false claims in the test.

The mark "partly" for c05 Y is not close: the rule gives it for saying that "the calibration (reco_pt relative to the summed energies) differs between A and B ... without saying additive or constant in GeV".

No other decision was close.

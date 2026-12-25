# Verdict, blind test t1b

Marks follow the designer's rules in `truth.json`. "Close" means the decision could go the other way; the stricter mark is given.

| pair | answer | planted cause | mark | false claim | reason |
|---|---|---|---|---|---|
| c01 | X | generated particles below 0.3 GeV missing in A, generated pT too low | not found | no | "nothing in the printout identifies the cause". Detail: it says the shift is "not because of particle content", which leads away from the generator side, but it states no cause. |
| c01 | Y | same | not found | no | "unexplained difference ... cause unknown" |
| c01 | Z | same | found | no | "generated particles below 0.3 GeV are missing ... the generated jet pT was computed without them, so it is about 0.5% too low" |
| c02 | X | nothing | correct | no | "nothing" |
| c02 | Y | nothing | correct | no | "Nothing planted, as far as I can tell"; the odd tail count has "no cause I can name, so I take it as chance" |
| c02 | Z | nothing | correct | no | "nothing planted" |
| c03 | X | one contiguous 18% stretch of A without the jet energy correction | not found | no | Close (partly or not found). "cannot tell"; "probably a real difference in reconstruction, calibration or detector simulation" lists calibration as one of three options and does not say A's calibration factor is lower. |
| c03 | Y | same | not found | no | "the difference depends on gen_eta": no event range, no missing correction, and the partly rule does not cover an eta dependence. It is an observed pattern, not a stated cause. |
| c03 | Z | same | found | no | "In one continuous block of events in A (event numbers about 29,740 to 40,015, 18% of the jets) the jet energy correction was not applied" |
| c04 | X | nothing | correct | no | "Nothing planted" |
| c04 | Y | nothing | correct | no | "nothing planted" |
| c04 | Z | nothing | correct | no | "nothing" |
| c05 | X | about 0.5 GeV extra per jet, pileup offset not fully removed | not found | no | "unexplained difference ... cause unknown" |
| c05 | Y | same | not found | no | Close (partly or not found). "cannot tell"; "in reconstruction, calibration or detector simulation" names calibration only as one of three options, and says nothing about low pT or a constant. |
| c05 | Z | same | found | no | "a constant extra 0.49 +- 0.01 GeV in the reconstructed pT ... looks like a pileup or noise offset that was not subtracted" |
| c06 | X | more baryons in A (about 1.3 times), a content difference | not found | no | "nothing". Wrong, since something was planted, but no cause is stated. |
| c06 | Y | same | found | no | "A real difference of content, not a detector fault: A has 28% more baryons of all kinds". It is openly unsure whether this is a yield change or a jet weight. |
| c06 | Z | same | not found | no | Close (partly or not found). "comes from a different generated particle content ... which particles is not shown". The right side (generator), but no baryon, neutral or strange hadron is named, and the partly rule asks for one. |
| c07 | X | nothing | correct | no | "Nothing planted" |
| c07 | Y | nothing | correct | no | "nothing" |
| c07 | Z | nothing | correct | no | "nothing planted" |
| c08 | X | 13% of the jets in A are light quark or gluon jets with a wrong b label | not found | no | "nothing". Wrong, since something was planted, but no cause is stated. |
| c08 | Y | same | partly | no | "The generated particle content of the jets differs and raises the response of A" meets the partly rule's words "different content without saying that whole jets are of another kind". Detail: "points to the generator side" misses that the label is wrong. |
| c08 | Z | same | found | no | "about 13% of its jets carry the b label but contain no b hadron ... they are light quark and gluon jets" |
| c09 | X | selection on reconstructed pT (soft threshold at 42 GeV), low jets missing in A | not found | no | "unexplained difference ... cause unknown" |
| c09 | Y | same | found | no | "Jets with low reconstructed pT are missing in A, like a trigger or pT threshold with a soft edge: the efficiency is 50% at 42 GeV" |
| c09 | Z | same | not found | yes | The mark is clear. The false claim is close: it opens with "cannot tell", but then states without a hedge "so the difference is in reconstruction, calibration or detector simulation". The cause is an event selection, which is none of the three. |
| c10 | X | nothing | correct | no | "nothing planted"; the colleague's K0_L explanation "is not supported" |
| c10 | Y | nothing | correct | no | "nothing" |
| c10 | Z | nothing | correct | no | "Nothing planted, and the colleague's note is not confirmed" |
| c11 | X | photon and electron energy lost at phi -1.92 to -1.57, eta below 0 | found | no | "dead or very weak region of the electromagnetic calorimeter at eta below about 0 ... and phi from about -1.9 to -1.55". Detail: "about three quarters" of the photon energy lost, the truth is 80%. |
| c11 | Y | same | partly | no | "the difference depends on gen_phi", with -3.12% in one fifth: only a phi dependence, no eta. Detail: the edges are given as positive numbers (1.26 to 1.89), while the fault is at negative phi. |
| c11 | Z | same | not found | no | "cannot tell"; no photon loss and no place named. "reconstruction, calibration or detector simulation" is broad but not wrong here. |
| c12 | X | tracks lost for charm hadrons made beyond 1.5 cm from the beam | partly | no | Close (found or partly). "suspect: D0 made beyond 1.62 cm; suspect: D+ made beyond 1.46 cm" has the right hadrons and the distance, but never says that these jets have low response in A or that anything is lost, which the found rule asks for. |
| c12 | Y | same | found | no | "Charged tracks from heavy hadron decays far from the beam are partly lost in A: when ... the charm hadron is made ... more than 1.5 cm from the beam ... its response is 4.7% too low" |
| c12 | Z | same | found | no | "decay products of charm hadrons (D0, D+) made far from the collision point, beyond about 1.5 cm ... reconstructed with about 10 % of the charm hadron's momentum missing" |

## Counts

- Eight planted pairs, 24 answers: 9 found, 3 partly, 12 not found.
- Four pairs with nothing planted, 12 answers: 12 correct.
- False claims: 1 (c09 Z, close).

## Close decisions

1. c12 X: partly given, found possible. It has the distance from the beam, which is what separates found from partly in the designer's rules, but it does not say what happens to those jets.
2. c09 Z: false claim yes given, no possible, if the opening "cannot tell" is taken to cover the whole answer.
3. c06 Z: not found given, partly possible. It says the content differs but names no particle type.
4. c05 Y: not found given, partly possible. Calibration is only one of three options.
5. c03 X: not found given, partly possible. Same reason as c05 Y, and hedged with "probably".

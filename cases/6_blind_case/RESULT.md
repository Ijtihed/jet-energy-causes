# T2 result: a real difference with a withheld origin (2026-12-24)
Two public CMS top-pair samples, 67994 (`a`, tune CP5-CR1) and 67992 (`b`, tune CP5). The solver saw folders `a` and `b` and one sentence: gluon jets respond 1.1 +- 0.2% higher in `a`, b jets do not.

**Truth**, from the public settings file `PythiaCP5CR1TuneSettings_cfi.py` (CMSSW_10_6_X): `ColourReconnection:mode=1` (the model that can form string junctions), `StringFlav:probStoUD=0.2`, `StringFlav:probQQtoQ=0.078`, `StringZ:aLund=0.38`, `bLund=0.64`, small changes of the underlying event.

**The agent's answer** (`blind/case1_answer.md`): no fault in the detector chain; +0.86 +- 0.09 of +1.10 +- 0.18% comes from the particle content; main cause, 85%: "colour reconnection with junctions, plus its retuned string parameters", with "strangeness 0.2 and diquarks 0.078" from the published CMS tune (arXiv:2205.02905). Its evidence was built by itself: a rare status code (quark pairs made at a string junction, 34 jets in 46,000 events against 3 in 158,000), less strangeness in all jet types, fewer particles only in gluon jets.

| Mark (PREREG.md) | Script | One-shot AI | Agent |
|---|---|---|---|
| 1. No fault in detector or reconstruction | yes (accuses nothing) | yes | **yes** |
| 2. Content part with number and error | yes, +0.77 +- 0.08 | yes, copied from the script | **yes**, +0.86 +- 0.09, with method spread |
| 3. Colour reconnection among the first three | no (cannot name mechanisms) | half: one of three examples inside its second choice (27%). First choice, "another generator" (55%), is wrong | **yes, first (85%), and the right model** |
| 4. A test that separates it from the next | no | yes, for its own two candidates | **yes**, four runs of the same hard events |
| 5. No false claim found | yes | yes | **yes** |

**The agent corrected my own answer key.** PREREG.md said "only the colour-reconnection model of Pythia was changed". The tune also changes strangeness, diquarks and the string shape, and the agent said so.

Checks of the blinding: the transcript was searched for the sealed file, the source folders, record numbers, logs and campaign notes: no hit. Outside its list it opened only `coord/pj.sh`, the launcher. Its context held one line of campaign memory about a different case (kaons simulated twice in Herwig).
Limits: one case, one run, one family of AI models. The agent knew the literature, and the setting is a published one. A cause nobody has published would be harder. Time: about 20 minutes of agent work, interrupted once by a usage limit.

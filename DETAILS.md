# Details

The long version of the [front page](README.md): every result with its test, what failed, the limits and what was known before.

## The table of causes
Herwig 7 minus Pythia 8, mean response, relative to the jet opposite a Z boson, by the formula of CMS (arXiv:1607.03663):

| Jets | In use | Herwig 7, Pythia 8 | What is inside |
|---|---|---|---|
| **b,** 300 to 500 GeV, multijet events | −0.49% | +2.80 ± 0.38% | **One simulation fault.** Some particles go through the detector simulation twice. Without them −0.21 ± 0.35% |
| **b,** 100 to 200 GeV, top pairs | −0.48% | +0.59 ± 0.15% | The same fault, +0.58 ± 0.04%. Under it three parts cancel. In place of pions: neutrons and hyperons −0.97 ± 0.06, neutral kaons +0.46 ± 0.05, other content +0.42 ± 0.04 |
| **Gluon,** 100 to 200 GeV, top pairs | +1.11% | +0.12 ± 0.21% | **Large parts cancel.** In place of pions: neutral kaons −0.50 ± 0.08, neutrons and hyperons +0.51 ± 0.10, other content +0.41 ± 0.06 |

"In use" is Herwig++ 2.3 minus Pythia 6.4. All 28 rows: [page/index.html](page/index.html) and [products/table_of_causes.csv](products/table_of_causes.csv).

- **All rows together:** the part that nobody has explained is compatible with zero (probability 0.84, all correlations included). In single rows its error is 0.2 to 0.7%, so a cause of that size could still hide there.
- **With the old programs the method gives the old number:** gluon minus light-quark jets of 50 to 100 GeV, +1.99 ± 0.26% with public samples of Herwig++ and Pythia 6, +1.85% in use ([case 18](cases/18_older_programs/RESULT.md)).
- **An open rise in a CMS thesis, about 85% accounted for in my version of that analysis.** A. Potrebko (Riga 2025, private work) renewed the uncertainty with these two programs and saw that the response of b jets in Herwig 7 rises with the distance the b hadron flies, for reasons that "are not yet known". Particles simulated twice make 85 ± 6% of the extra rise, and 84 ± 5% in a second set of jets ([case 15](cases/15_thesis_question/RESULT.md)). With the median, which the thesis uses, 24 of 28 numbers here lie within 2 errors of its curves, three more within 2.4, and one is 4 errors off ([case 19](cases/19_table_of_causes/RESULT.md)).
- **One wrong line.** The Herwig settings of CMS from 2016 make 1.4 times the kaons that LEP measured. One line does it. With the line corrected, kaons agree with LEP. It lowers gluon and quark jets alike, so it is not the −0.50 of the gluon row. The multijet settings of 2024 no longer contain it ([case 14](cases/14_strange_setting/RESULT.md)).
- **The fault is not only history.** In hand-made events it is back in CMSSW 13_0, 14_0 and 15_0, among them the release of the 2024 Herwig multijet sample of the CMS jet group (200 of 200 cases as predicted). In 300 events made with the published settings of that sample 4 of 4 far kaons arrive twice. The file that does it is the same to the byte in 17_0 and in the development version of 25 December 2026 ([case 2](cases/2_kaon/RESULT_C1C.md)).

![b jets, the test of the fault and the gluon jets in one picture](figures/fig_main.png)

*b jets in top pairs and in multijet events, with and without the particles that are simulated twice, the test with one setting changed, the parts of the gluon row, and particle rates in jets compared with LEP. The picture on the front page shows the multijet events only.*

## What a known cause is worth
| Cause | The programs differ by | Error of the measurement, as jet energy |
|---|---|---|
| b jets: number of b baryons. Herwig 20.7%, Pythia 4.9%, measured in Z decays 8.4 ± 1.1% | 0.47 ± 0.02% | 0.03%. If the share at the LHC were 12%, the number would move by 0.11% |
| Gluon jets: neutral kaons. LEP measured charged kaons in gluon jets | 0.50 ± 0.08% | 0.07%, **but see below** |
| Gluon jets: neutrons and hyperons. LEP measured protons and Λ, never neutrons | 0.51 ± 0.10% | 0.09%, if they were known as well as protons |

`python -m jetscope.worth` calculates it. **These are estimates, not reductions.** A cause of half a percent would shrink to about 0.1% if the rate measured at LEP holds in jets at the LHC, if the detector responds as simulated, and if the causes can be treated one by one. The first is known only in part: LHCb measured b baryons at different momenta (arXiv:1405.6842), ATLAS neutral kaons and Λ in jets of top pairs (arXiv:1907.10862).

**For kaons in gluon jets LEP is not enough.** With one Herwig line corrected, both programs agree with LEP on kaons. The kaon part of the gluon row, calculated with jets made from scratch, still stays: −0.45 ± 0.12% before the correction, −0.56 ± 0.13% after it. The programs agree at 24 GeV and differ at 150 GeV. What differs is how hard kaons are shared between gluon and quark jets. A rehearsal in simulation shows what LHC data can say about it: the amount of kaons in jets to about 17% in a summer, with assumed tracking errors. That tests the LEP rate and does not separate the corrected Herwig from Pythia (13 to 16% apart). For the sharing I have no method yet that gives the truth back in simulation ([case 21](cases/21_kaon_rehearsal/RESULT.md), [plan](PLAN.md)).

## What was tested
The tests that carry the result. **All of them, with those that failed or stayed unclear: [EXPERIMENTS.md](EXPERIMENTS.md).**

| Case | Question | Result |
|---|---|---|
| [2 Particles twice](cases/2_kaon/RESULT_C1B.md) | Is it really a fault? | Yes. The same Herwig events with one CMSSW setting changed: the effect is gone, also for [other hadrons](cases/2_kaon/RESULT_C1D.md) |
| [9 The CMS quantity](cases/9_cms_quantity/RESULT.md) | What would a renewed b-jet number contain? | The fault, up to six times the size in use |
| [10 Gluon jets](cases/10_gluon_jets/RESULT.md) | Why do they differ so little now? | Large parts cancel. My first rule came out **negative**; the cancellation was found by looking, then [predicted and confirmed](cases/10_gluon_jets/RESULT_PURE.md) in jets made from scratch |
| [17 True labels](cases/17_true_labels/RESULT.md) | Do the gluon numbers depend on my repair of a lost label? | No. Top pairs with the stored label agree |
| [18 Older programs](cases/18_older_programs/RESULT.md) | Does the method give the number in use? | Yes with Pythia 6; **unclear** against the CMS files of 2018. The fault is in the public samples of 2015 too |
| [16 Not a straight line](cases/16_curved_response/RESULT.md) | Are straight lines good enough? | **No.** 5 of 22 rows fail, four of them below 100 GeV. The table has a column for it now. The three rows above do not move |
| [11 LEP gluon jets](cases/11_lep_gluon_jets/RESULT.md) | Which program is right? | Herwig: kaons 1.41 ± 0.05, protons 0.83 ± 0.04 of the measured rate. Pythia agrees in both |
| [14 One wrong line](cases/14_strange_setting/RESULT.md) | Where do the extra kaons come from? | One line in the settings. Two of my predictions **failed** |
| [15 The thesis question](cases/15_thesis_question/RESULT.md) | Does the fault make the open rise? | Kaons alone: **part of it**. All copies: about 85% |
| [3 b baryons](cases/3_b_baryons/RESULT.md) | Does their number matter? | Yes, it changes the difference by +0.47 ± 0.02% |
| [4 Kaon rates](cases/4_kaon_rates/RESULT.md) | Do too many kaons explain light jets? | −0.46 ± 0.03% becomes +0.04 ± 0.03%, but +0.33% if hyperons, protons and neutrons are changed too |
| [5 Collision data](cases/5_collision_data/RESULT.md) | Which program has the right kaon rate at the LHC? | By the rule **neither, provisional.** A first look: fewer kaons than in both programs, Herwig further off. The tracking is not corrected, so it does not choose between them |
| [12 Open question](cases/12_open_question/RESULT.md) | Why is a small rest left in b jets? | 31 tests by an agent. Its main prediction **failed** |
| [13 Label repair](cases/13_label_repair/RESULT.md) | Which jets are gluon jets? | 27% of the events restored, 0.2% wrong in the test |
| [20 Other files](cases/20_other_files/RESULT.md) | Is there a mistake between the public files and my sums? | No sign of one. Another format, another program: eleven of eleven numbers agree |
| [21 Rehearsal](cases/21_kaon_rehearsal/RESULT.md) | Can LHC data decide the kaon question? | **Not with my first plan.** Four designs tried. The amount of kaons should be measurable; for the sharing the method itself is not shown to work |
| [22 Particles exchanged](cases/22_swap/RESULT.md) | Are the parts "neutral kaons" and "neutrons and hyperons" real, or only a fit? | Real, in gluon jets from Pythia: 0.88 ± 0.09 and 1.01 ± 0.07 of the predicted change when the same events are simulated with these particles as pions. Other content was not tested |
| [23 The same in quark jets](cases/23_swap_quark/RESULT.md) | Does it also hold in quark jets that nobody chose by content? | Yes, with larger errors: 1.04 ± 0.11 and 0.86 ± 0.14. These jets alone do not show agreement within 25% |
| [19 Table of causes](cases/19_table_of_causes/RESULT.md) | All of it together | 28 rows, seven columns, one covariance |

The others: [1 first budget](cases/1_budget/RESULT.md) (replaced), [6 a real difference without names](cases/6_blind_case/RESULT.md), [7 two settings files](cases/7_cold_read/RESULT.md), [8 b against light jets](cases/8_b_minus_light/RESULT.md).

## What the AI did
I set the question and the rules of evidence. AI agents (Claude) wrote most of the code and did most of the searching.

| Found by an agent | What decided |
|---|---|
| The public Herwig multijet files store the parton list of the wrong event. An agent worked out the pattern and restored part of the events | Pythia files damaged in the same way: 0.2% wrong. For the real files I expect 3 to 4%. Later the stored partons of the hard process in top pairs ("true labels") |
| Two samples with one label run different physics: a file read late changes the strong coupling. Two agents, each alone, in about six minutes | The program itself: 0.1244 instead of 0.118 |
| Where the extra kaons come from: two settings in the history of Herwig that were changed apart | New events. The agent's own repair removed a third, correcting the other setting nearly all |
| Not only kaons are copied. Seen by an agent that repeated the kaon test and was not told the result | The same events, one setting changed |

The kaons that are simulated twice were found by a fixed program that compares the samples, not by an agent.

**How well do agents find a cause nobody told them about?** In a small blind test a random generator hid 13 changes in 12 pairs of real Herwig and Pythia samples. An agent that was not told the list of faults found all 13, with no false claim. A program that knew the list found 11, an AI that read the printouts once 6. Twelve pairs do not show that the agent beats the program, and it could compare the pairs with each other ([rules, answers, truth](benchmark/small_test/RESULT.md)). The older tests, which had weaknesses, are in [benchmark](benchmark/README.md).

[AGENTS.md](AGENTS.md) lists where the AI was wrong. No result counts because an AI said so, and there is a proof that it could not: from tables alone, a fault of the detector simulation and a property that nobody wrote down can never be told apart ([formal](formal/README.md)).

## How the split works
1. Fit how the response of a jet depends on what it is made of, in Pythia, in small steps of momentum.
2. Multiply by the difference in particle content. Parts are named by what takes the place of what: neutral kaons for charged pions, and so on. A part without its partner has no meaning ([proof](formal/README.md)).
3. A free curve (boosted trees) says what the straight lines miss.
4. Look for a property on which the two programs respond differently for the *same* content. The kaons that are simulated twice were found this way.
5. What is left is an open question. The table shows its size. How to turn it into an uncertainty is not solved here.

## Your own samples
```
python -m jetscope.read OUT RECORD 100000        # a public MiniAOD record (needs uproot, awkward, fsspec-xrootd)
python -m jetscope.every_column OUT/A OUT/B      # general comparison, to be read by a person or an AI
python -m jetscope.compare OUT/A OUT/B           # the split
```

## What failed
- "Kaons alone explain the open question of the thesis": 77 ± 6%, verdict "part of it". The first draft left this verdict out. A reviewing agent noticed.
- "Straight lines are good enough": 5 of 22 rows failed the test (case 16).
- "Without the fault" first took out the kaons only (−0.01 ± 0.32% for b jets of 300 to 500 GeV). Other hadrons are copied too.
- "Particle content explains b jets completely": this depended on putting unlike baryons in one group. Withdrawn.
- "Agents were needed in the blind case": one reading of a better comparison was enough. Withdrawn.
- "Rates from LEP bring the gluon difference close to 0.1%": total and parts had different zero points. Withdrawn. With LEP rates in both programs the number moves by +0.1 ± 0.13%.
- "Kaons −0.5%" without saying what takes their place: a single part can be given any value. Repaired after an audit.
- I predicted twice that a better Herwig setting changes gluon jets against quark jets. Twice it did not.
- A first test of the kaon case was unclear (0.70 ± 0.14 against 0.51 ± 0.11 where nothing was expected).
- The collision-data test missed one of its own checks by a little (probability 0.047, limit 0.05). It counts as provisional.
- **The kaon ratio of gluon to quark jets as the measurement for the summer.** The rehearsal shows that both programs give the same ratio where a tracker finds kaons. I had also predicted that the efficiency cancels in it. It does not (22 to 31%). Replaced (case 21).
- **"About 810,000 quark-rich jets are enough for hard kaons."** This left out the error of the method itself, 69% in the rehearsal, and took the distance between the programs from pure jets (18%) instead of real mixtures (14%). A reader from outside found it. Withdrawn.

## Limits
- Public simulation of 2016, one tune per program, |eta| < 1.3. The fault is taken out by calculation in these samples; the same-events tests used other events (the fault: b and c jets of 100 to 740 GeV; the exchange of particles: gluon and u, d, s quark jets of 100 to 200 GeV; both without pileup).
- "Other content" is a sum of small terms from a fit. No direct test covers it.
- The test with exchanged particles shows that the simulated response is as sensitive to these particles as the table says, with errors of 7 to 9% in gluon jets and 11 to 14% in quark jets. It does not test the number of these particles, nor the table as a whole.
- Mean response, as in the CMS formula. With the median, as in the thesis, the b-jet number is about half as large: +1.41 ± 0.31% instead of +2.80 ± 0.38%.
- The multijet samples of Herwig run with a strong coupling of 0.1244, top pairs and Z + jet with 0.118. In a separate generation the higher value lowers gluon jets by 0.14 ± 0.07% and light jets by 0.18 ± 0.04%, and leaves b jets as they are ([test](cases/10_gluon_jets/RESULT_COUPLING.md)). This is not corrected in the multijet rows.
- In multijet events the b jets include gluons that split into two b quarks. The number in use counts those as gluon jets; the definition CMS uses since Run 2, and the thesis, count them as b jets. Top pairs do not have this problem.
- LEP gluon jets have about 24 GeV. Using their rates at 100 to 200 GeV is an assumption.
- The corrected Herwig line is a cause, not a new tune: heavier strange particles then become too rare at LEP. Its effect on jets is calculated, not simulated.
- **Other CMS files give a larger gluon number than mine.** Correction files of 2018 for 2016 data give about +1.5% at 100 GeV and do not say which Herwig they used. Tables of 2018 in public code of the CMS jet group carry the name Herwig 7 and are larger than mine too. The files are closer to Herwig++ (chi-square 4.6 for five numbers) than to Herwig 7 (75.5, or 41 with gluon jets of multijet events) if their error is 0.3%, which is my assumption. With 1% both fit. The documents point to Herwig++ ([all comparisons](COMPARISONS.md)). Only the group can confirm it. The verdict by the rule of case 18 stays unclear. This is my second question to the group; the first is what CMS knows about the double counting.
- Some of this may be known inside CMS. I can only see what is public.

## What was known
- **ATLAS.** The difference between Pythia and Herwig "can be explained by the differences in the baryon fraction". Sherpa agreed with Pythia after its baryon fraction was tuned to LEP data. Herwig's response was calibrated to Pythia's, and the uncertainty became negligible (arXiv:2407.15627). An earlier note asked for a careful comparison with LEP (ATL-PHYS-PUB-2022-021). ATLAS also sets the b-hadron rates to measured values (arXiv:2511.23091).
- **CMS.** A. Potrebko's thesis (above) renewed the uncertainty and left the reason of the rise open.
- **Herwig.** LEP and LHC data prefer different strange weights (arXiv:1811.10336).

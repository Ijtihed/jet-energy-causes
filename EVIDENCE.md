# What stands behind each sentence of the proposal

Written by `python -m jetscope.evidence write` from `evidence.json`. `python -m jetscope check` tests that every sentence and number of [PROPOSAL.md](PROPOSAL.md) is in this list, that the quotes are exact, and that the numbers are those of `claims.json`, with their signs. Whether a paper says what I say it says you have to read yourself; the place is given.

| Kind of evidence | Entries | Meaning |
|---|---|---|
| recomputed | 14 | A number that `python -m jetscope check` calculates again from the stored tables |
| stored result | 7 | The result of a test, with its rule and its output in the case folder. Not recalculated by the check |
| public source | 8 | A paper, a public file or public code. The address and the place are given |
| proof | 1 | Proved in Lean 4 |
| record | 4 | Seen in the files and commit times of the working project only. A reader from outside cannot prove it |
| plan | 11 | What I intend to do. Nothing to prove yet |
| judgement | 6 | My own reading or reasoning |
| about me | 2 | To be checked with the application |

## Header
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P01 | Project proposal for HIP-2027-063, Agentic AI: jet physics at the LHC | public source | Number and title of the position. [summies.hip.fi/?hip_job=63](https://summies.hip.fi/?hip_job=63) |
| P02 | Ijtihed Kilani, MSc Mathematics, Aalto University | about me | CV and transcript are in the application |
| P03 | Code and data: https://github.com/Ijtihed/jet-energy-causes | record | This repository. [PLAN.md](PLAN.md). [VERIFICATION.md](VERIFICATION.md) |

## Motivation
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P04 | CMS uses two simulation programs, Pythia and Herwig, to estimate how well it knows the energy of a jet. They do not fully agree, and CMS takes the difference between them as an uncertainty (arXiv:1607.03663). | public source | Section 7.3, equations 25 to 27: the flavour uncertainty is the difference between Pythia and Herwig itself. It is one part of the jet energy uncertainty. [arXiv:1607.03663](https://arxiv.org/abs/1607.03663) |
| P05 | In one top-mass measurement the b-jet part is the largest single item, 0.19 GeV (arXiv:2302.01967). | public source | Figure 7, "JEC flavor bottom", 0.19 GeV; the next single item is smaller. [arXiv:2302.01967](https://arxiv.org/abs/2302.01967) |
| P06 | The difference tells us how far apart the programs are, but not why. | judgement | Two programs can agree and both be wrong, or differ because one has a fault. Both happens in the first table |
| P07 | It could come from a bug, a wrong setting, or a particle rate that has not been measured well enough. | judgement | One example of each was found. [cases/2_kaon/RESULT_C1B.md](cases/2_kaon/RESULT_C1B.md). [cases/14_strange_setting/RESULT.md](cases/14_strange_setting/RESULT.md). [cases/3_b_baryons/RESULT.md](cases/3_b_baryons/RESULT.md) |
| P08 | I want to find these reasons and test them one at a time, with AI agents doing most of the searching. | plan | The rule is the one used so far. [AGENTS.md](AGENTS.md) |

## What I have so far
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P09 | I started with the public CMS simulation of 2016 and compared Herwig 7 with Pythia 8. | stored result | Equations 26 and 27 of the CMS paper: means, relative to the jet opposite a Z boson, measured in Z + jet events. With the median the first number is +1.41 ± 0.31%. Datasets with DOI in DATA.md. [cases/9_cms_quantity/RESULT.md](cases/9_cms_quantity/RESULT.md). [cases/19_table_of_causes/RESULT.md](cases/19_table_of_causes/RESULT.md). [arXiv:1607.03663](https://arxiv.org/abs/1607.03663). [DATA.md](DATA.md) |
| P10 | The clearest result is in b jets. Between 300 and 500 GeV the response in Herwig is 2.80 ± 0.38% higher than in Pythia. | recomputed | Multijet events. In use: public CMS files, `causes.IN_USE`. The effect is taken out by calculation; the test with the same events used other events. 2.80 ± 0.38% = `T_B_MULTIJET_300_500_TOTAL` (`cause hi 5 300-500 total`). [cases/19_table_of_causes/RESULT.md](cases/19_table_of_causes/RESULT.md). [cases/2_kaon/RESULT_C1B.md](cases/2_kaon/RESULT_C1B.md) |
| P11 | The number in use at CMS, which comes from older versions of both programs, is −0.49%. | public source | Section 7.3. The numbers are in the public CMS files, `Flavor` sources. [arXiv:1607.03663](https://arxiv.org/abs/1607.03663). [github.com/cms-jet/JECDatabase](https://github.com/cms-jet/JECDatabase) |
| P12 | Most of this comes from a fault. Some particles, mainly neutral kaons made more than 2.9 cm from the beam, go through the detector simulation twice. | stored result | Hadrons that are stored as intermediate (status 11). The others are a few short-lived hadrons, copied in the same way. [cases/2_kaon/RESULT_C1A.md](cases/2_kaon/RESULT_C1A.md). [cases/2_kaon/RESULT_C1B.md](cases/2_kaon/RESULT_C1B.md). [cases/2_kaon/RESULT_C1D.md](cases/2_kaon/RESULT_C1D.md) |
| P13 | When I simulated the same events again with one CMSSW setting changed, the effect disappeared. | stored result | Slope 0.899 ± 0.038 with the setting off, −0.007 ± 0.027 with it on. b and c jets of 100 to 740 GeV, no pileup. [cases/2_kaon/RESULT_C1B.md](cases/2_kaon/RESULT_C1B.md). [tables/same_events_off.json](tables/same_events_off.json). [tables/same_events_on.json](tables/same_events_on.json) |
| P14 | If I take its estimated effect out of the public samples, −0.21 ± 0.35% is left. | recomputed | Multijet events. In use: public CMS files, `causes.IN_USE`. The effect is taken out by calculation; the test with the same events used other events. −0.21 ± 0.35% = `T_B_MULTIJET_300_500_WITHOUT` (`cause hi 5 300-500 without`). [cases/19_table_of_causes/RESULT.md](cases/19_table_of_causes/RESULT.md). [cases/2_kaon/RESULT_C1B.md](cases/2_kaon/RESULT_C1B.md) |
| P15 | b jets in multijet events (a), the same events simulated with one setting off and on (b), and gluon jets of 100 to 200 GeV split into parts (c). | recomputed | Every point is calculated from the stored tables. [figures/fig_front.py](figures/fig_front.py) |
| P16 | CMS developers fixed this kind of double counting in 2022 (pull request 39427), but a change in 2023 brought it back in the settings I tested (40820, open issue 50253). | public source | "Fix double counting in HepMC to G4 handoff", merged 20 September 2022. [github.com/cms-sw/cmssw/pull/39427](https://github.com/cms-sw/cmssw/pull/39427) |
| P17 | My own test events still show it in CMSSW 15_0. | stored result | Also in 13_0 and 14_0. 14_0_22 is the release of the Herwig multijet sample JME-RunIII2024Summer24GS-00018. The code that does it is the same to the byte in 17_0_0_patch1. [cases/2_kaon/RESULT_C1C.md](cases/2_kaon/RESULT_C1C.md). [github.com/cms-sw/cmssw/blob/CMSSW_17_0_0_patch1/SimG4Core/G](https://github.com/cms-sw/cmssw/blob/CMSSW_17_0_0_patch1/SimG4Core/Generators/src/Generator.cc) |
| P18 | I could not check a Run 3 sample, so the first thing I would like to ask you is how much of this CMS already knows. | judgement | Run 3 samples are not public. I found no public note that the double counting hits Herwig samples or what it does to jet energy. It may be known inside CMS. [cases/2_kaon/RESULT_C1C.md](cases/2_kaon/RESULT_C1C.md) |
| P19 | The fault also matters for an open question in A. Potrebko's thesis (Riga, 2025), where the b-jet response rises more in Herwig when the b hadron flies further. | public source | PhD thesis, sections 6.4.4 and 6.4.5: the reasons "are not yet known". [inspirehep.net/literature/3111006](https://inspirehep.net/literature/3111006) |
| P20 | In my version of that analysis it accounts for 85 ± 6% of this rise. | recomputed | 84 ± 5% in a second set of jets. My jets and cuts, not those of the thesis. Neutral kaons alone: 77 ± 6%. 85 ± 6% = `THESIS_A_ALL` (`thesis A all share`). [cases/15_thesis_question/RESULT.md](cases/15_thesis_question/RESULT.md) |
| P21 | Gluon jets are different. Between 100 and 200 GeV the programs differ by only +0.12 ± 0.21%, but that is because larger effects cancel. Herwig has more neutral kaons, which lowers its response by about half a percent, and fewer neutrons and hyperons, which raises it by about the same. | recomputed | Top pairs. Parts count in place of charged pions. Small parts: simulated twice −0.13, unexplained −0.14, curved −0.03. The cancellation was found by looking, then predicted and confirmed in jets made from scratch. +0.12 ± 0.21% = `T_GLUON_TOP_100_200_TOTAL` (`cause tl 21 100-200 total`). [cases/19_table_of_causes/RESULT.md](cases/19_table_of_causes/RESULT.md). [cases/10_gluon_jets/RESULT.md](cases/10_gluon_jets/RESULT.md) |
| P22 | I also found that the CMS Herwig settings of 2016 make 1.41 ± 0.05 times as many charged kaons in gluon jets as LEP measured, and that one line causes it. | recomputed | Per charged particle. Measurement: DELPHI, Table 3, three-jet events. 1.41 ± 0.05 = `LEP_HERWIG_K` (`gluon lep herwig g K`). [cases/11_lep_gluon_jets/RESULT.md](cases/11_lep_gluon_jets/RESULT.md). [arXiv:hep-ex/0106063](https://arxiv.org/abs/hep-ex/0106063) |
| P23 | These effects come from a fit, so I tested the two largest ones directly. I replaced the particles with charged pions in new simulated events and ran the detector simulation again. | stored result | The two largest of the gluon row. The exchange is artificial: neutral particles become charged. "Other content" was not tested. [cases/22_swap/RESULT.md](cases/22_swap/RESULT.md). [cases/23_swap_quark/RESULT.md](cases/23_swap_quark/RESULT.md) |
| P24 | In gluon jets the response changed by 0.88 ± 0.09 times the predicted amount for kaons, and 1.01 ± 0.07 times for neutrons and hyperons. In light-quark jets I got 1.04 ± 0.11 and 0.86 ± 0.14. | recomputed | Two tests, 480 events each, every event simulated three times: 605 gluon jets, chosen for a large share, and 548 u, d, s quark jets, not chosen by content. Rules written before the events existed: confirmed in all four. The quark jets alone do not show agreement within 25%. `python -m jetscope.swap`. 0.88 ± 0.09 = `SWAP_K` (`swap K`). 1.01 ± 0.07 = `SWAP_N` (`swap N`). 1.04 ± 0.11 = `SWAPQ_K` (`swap quark K`). 0.86 ± 0.14 = `SWAPQ_N` (`swap quark N`). [cases/22_swap/RESULT.md](cases/22_swap/RESULT.md). [cases/22_swap/PREREG.md](cases/22_swap/PREREG.md). [cases/23_swap_quark/RESULT.md](cases/23_swap_quark/RESULT.md). [cases/23_swap_quark/PREREG.md](cases/23_swap_quark/PREREG.md) |

## What I want to do
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P25 | I want to turn this into a table of causes that CMS can use. For each type of jet it would say what makes the programs differ, by how much, and how we know. | plan | [PLAN.md](PLAN.md). [products/table_of_causes.csv](products/table_of_causes.csv) |
| P26 | The first step is to check the Run 3 Herwig samples for the double simulation. | plan | [PLAN.md](PLAN.md) |
| P27 | The second is the full table, where every large effect is tested by changing only that one thing. | plan | The first version has u, d, s together. The full one has s apart from u and d. [PLAN.md](PLAN.md) |
| P28 | The third step is harder. Kaons in gluon jets keep the programs half a percent apart, and LEP cannot settle this, because both programs can come close to the LEP data and still disagree at the LHC. | recomputed | Kaon part of the gluon row in jets made from scratch, content only: −0.45 ± 0.12 before, −0.56 ± 0.13 after the correction. LEP: 1.09 ± 0.04 and 1.03 ± 0.04 of the measured rate. `python -m jetscope.worth`. [cases/19_table_of_causes/RESULT.md](cases/19_table_of_causes/RESULT.md). [cases/14_strange_setting/RESULT.md](cases/14_strange_setting/RESULT.md) |
| P29 | I would like to measure the amount of kaons in CMS open data. | plan | A first look (tracking not corrected, provisional) finds fewer than in both programs. [PLAN.md](PLAN.md). [cases/5_collision_data/RESULT.md](cases/5_collision_data/RESULT.md) |
| P30 | I rehearsed this in simulation and expect an error of about 17%, with tracking errors that I had to assume. | recomputed | One program is pretend data, the other one gives the corrections. Gluon-rich jets 16.7%, quark-rich jets 18.2%. My first plan, a ratio of gluon to quark jets, showed nothing. `python -m jetscope.kaons`. 17% = `KAON_SOFT_TOTAL_G` (`kaons soft total_G`). [cases/21_kaon_rehearsal/RESULT.md](cases/21_kaon_rehearsal/RESULT.md). [cases/21_kaon_rehearsal/PREREG.md](cases/21_kaon_rehearsal/PREREG.md) |
| P31 | That would be a first test of whether settings that fit LEP also work at the LHC. | recomputed | Pythia and the Herwig settings of 2016, which do not fit LEP, are 47% apart. That is 2.8 errors, just below the 3 that my rule asked for. [cases/21_kaon_rehearsal/RESULT.md](cases/21_kaon_rehearsal/RESULT.md) |
| P32 | It is not enough to choose between today's programs. | recomputed | They are 13 to 16% apart in the amount. Hard kaons might decide, but the method for them did not pass its rehearsal. [cases/21_kaon_rehearsal/RESULT.md](cases/21_kaon_rehearsal/RESULT.md). [PLAN.md](PLAN.md) |
| P33 | Once a cause is known it can often be measured, and then the uncertainty does not have to be the whole difference. | judgement |  |
| P34 | ATLAS explained its own difference by baryons, and its flavour uncertainty "was reduced to a negligible level" (arXiv:2407.15627). | public source | The quote is exact. ATLAS also calibrated the response of Herwig to that of Pythia. [arXiv:2407.15627](https://arxiv.org/abs/2407.15627) |
| P35 | I cannot promise that here, but it is where this could lead. | judgement | The share at the LHC depends on momentum (LHCb). A share of 12% would move the number by 0.11%. [arXiv:1405.6842](https://arxiv.org/abs/1405.6842). [cases/19_table_of_causes/RESULT.md](cases/19_table_of_causes/RESULT.md) |

## How I use AI agents
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P36 | The agents read code, version histories and data, and suggest causes. A cause only counts once a new simulation or a measurement confirms it. | record | The kaons that are simulated twice were found by a fixed program, `jetscope/scan.py`. [AGENTS.md](AGENTS.md). [jetscope/scan.py](jetscope/scan.py) |
| P37 | For example, one agent went through the history of Herwig and found the two settings behind the extra kaons, and new simulations then showed which one mattered. | stored result | The agent proposed the setting that removes a third. The other one removes nearly all. [cases/14_strange_setting/RESULT.md](cases/14_strange_setting/RESULT.md). [cases/14_strange_setting/AGENT_REPORT.md](cases/14_strange_setting/AGENT_REPORT.md) |
| P38 | To see how far I can trust this, I let a random generator hide 13 changes in 12 pairs of samples. The agent found all 13 and made no false claim. | recomputed | `python benchmark/small_test/marks.py` gives the marks again from the stored answers. The check sum of the truth was fixed before the first solver started. One AI reading without tools: 6. [benchmark/small_test/RESULT.md](benchmark/small_test/RESULT.md) |
| P39 | This was a small test, so I would like you to hide something in a sample yourself. | stored result | p = 0.50 for agent against program. The agent could also compare the pairs with each other. [benchmark/small_test/RESULT.md](benchmark/small_test/RESULT.md) |
| P40 | For most tests I fixed what counts as a success before looking at the result, and the tests that failed are in the repository too. | record | `PREREG.md` in every case folder. The commit times are those of my working folder and are listed there; nobody outside can check them. [HOW_IT_WAS_CHECKED.md](HOW_IT_WAS_CHECKED.md). [cases/README.md](cases/README.md) |
| P41 | A second program gives the same table. | recomputed | `python verify/second_implementation.py`: 280 values, largest difference 0.00005%. [verify/second_implementation.py](verify/second_implementation.py) |
| P42 | My model of the fault is proved in Lean 4 and matches real CMSSW in all 360 cases I tried. | proof | The proofs are about the model, the 360 cases tie it to CMSSW: 40 decays in nine versions of the code, `python -m jetscope.handover`. [formal/JetFormal/HandOver.lean](formal/JetFormal/HandOver.lean). [formal/README.md](formal/README.md). [formal/BUILD.txt](formal/BUILD.txt). [tables/handover_cmssw.json](tables/handover_cmssw.json). [cases/2_kaon/RESULT_C1A.md](cases/2_kaon/RESULT_C1A.md) |
| P43 | With the older programs my method gives +1.99 ± 0.26% for gluon minus light-quark jets, where CMS uses +1.85%. | recomputed | Herwig++ and Pythia 6 samples of 2015, 50 to 100 GeV. Rule written first. +1.99 ± 0.26% = `OLD_CONTROL` (`older pythia6 difference total`). [cases/18_older_programs/RESULT.md](cases/18_older_programs/RESULT.md). [cases/18_older_programs/PREREG.md](cases/18_older_programs/PREREG.md) |

## Plan
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P44 | 1 to 3 / You hide something in a sample and I look for it. First table on samples you choose. Check of the Run 3 Herwig samples. / | plan | [PLAN.md](PLAN.md) |
| P45 | 3 to 8 / Full table of causes, with a direct test of each large effect. / | plan | [PLAN.md](PLAN.md) |
| P46 | 8 to 12 / Kaons in CMS open data. We decide together in week 8 if this is the right next step. / | plan | Published rates: ATLAS, LHCb, LEP. [PLAN.md](PLAN.md). [cases/21_kaon_rehearsal/RESULT.md](cases/21_kaon_rehearsal/RESULT.md) |
| P47 | 12 to 13 / Comparison with your flavour response from data. Short note and handover. / | plan | [PLAN.md](PLAN.md) |
| P48 | If access to CMS samples takes time, I can do the first weeks with public ones. If the tracking errors are still too large in week 10, I will use published kaon rates instead. The first eight weeks are useful either way. | plan | [PLAN.md](PLAN.md) |
| P49 | The project also continues work in your group. A. Pirttikoski's thesis (2021) wanted its study of b-hadron rates repeated with Herwig 7, and your pfnano note "needs a second generator". | public source | Thesis, section 7.5. Note: `tex/note.tex` on the branch `ue-methods-and-jes`. [hdl.handle.net/10138/333726](http://hdl.handle.net/10138/333726). [github.com/miquork/pfnano/blob/ue-methods-and-jes/tex/note.t](https://github.com/miquork/pfnano/blob/ue-methods-and-jes/tex/note.tex) |

## Limits
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P50 | This is public CMS data. More could be known inside CMS, but I wanted to follow the instructions by showing results in existing work. | judgement | The instructions: the page of the position asks for a public demonstration, for example on CERN open data. The full list of technical limits is in DETAILS.md, section Limits. [summies.hip.fi/?hip_job=63](https://summies.hip.fi/?hip_job=63). [DETAILS.md](DETAILS.md). [DATA.md](DATA.md) |

## About me
| | Sentence | Kind | What stands behind it |
|---|---|---|---|
| P51 | I am an MSc student in mathematics at Aalto. I have taken courses in Monte Carlo particle transport, computational physics, numerical methods, finite elements and parallel programming, and I work in Linux with C++ and Python, also on supercomputers. | about me | CV and transcript are in the application |
| P52 | In this project I set the question and the rules, and AI agents wrote most of the code under my direction. | record | [AGENTS.md](AGENTS.md) |
| P53 | What I would most like to learn from you is when to call an effect real. Once a week I would like to explain one row of the table to you without the AI. | plan | [PLAN.md](PLAN.md) |

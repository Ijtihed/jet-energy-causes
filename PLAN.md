# Plan

There are two plans. The realistic one is what I would do in thirteen weeks. The ambitious one is where it could go. It is not promised, and every idea in it has a first step and a reason to stop.

| | Realistic, June to August 2027 | Ambitious, if it works |
|---|---|---|
| **Question** | What are the causes of the difference, on the samples you use now, and which of them survive a direct test? | Can LHC data decide which program describes strange hadrons in jets, and with that the gluon jets? |
| **Result** | Blind test marked by you. List of Run 3 samples with the double simulation. A table of causes with correlations, as a tested package, each large part tested by changing that one thing. First answer to whether LEP rates hold in LHC jets | A joint measurement of K0S and Λ in multijet, Z + jet and photon + jet events. A table with every new sample. A list of measurements ordered by what they are worth |
| **A success if** | the attribution is right, also if no uncertainty gets smaller | the method gives the truth back in simulation, and its error is smaller than the distance between today's programs |
| **What it needs** | Your samples, an hour a week | Much larger simulated samples, tracking corrections, photon + jet events, more time |
| **What is shown already** | A first table from public data; the known number comes out; other files and another program agree; a direct test of two parts in gluon and quark jets (cases [22](cases/22_swap/RESULT.md) and [23](cases/23_swap_quark/RESULT.md)) | Where the programs differ. **Not shown: that the measurement works** |
| **What can go wrong** | Samples too small, no access yet | The method does not give the truth back, or tracking stays the largest error |

## The realistic plan. June to August 2027

![Thirteen weeks](figures/fig_plan.png)

### Weeks 1 to 3: your test, your samples
| | |
|---|---|
| **Goal** | You can judge the method before you rely on it. And the group knows which Run 3 samples have the double simulation |
| **Steps** | 1. You hide something in a sample, or nothing. The program and an agent look for it. You give the marks. 2. The table of causes for one pair of samples that you choose. If a Herwig++ sample is at hand: the same kind of events, label and cuts with Herwig++ and Herwig 7, so that only the program changes ([why](COMPARISONS.md)). 3. For each Herwig sample in use: release, settings, and a count of far kaons that arrive twice. 4. If a sample is affected: simulate a small part of it again with the repair and measure the change |
| **Result** | Marks of the test. A list of samples: affected, not affected, unknown. The size of the effect in Run 3 |
| **Done when** | Every Herwig sample on your list has one of the three marks, with the count behind it |
| **If it does not work** | No access yet: public samples of 2015 and 2016, and my own events in current releases. This already runs. Hand-made decays in five releases took 21 minutes on one computer ([case 2](cases/2_kaon/RESULT_C1C.md)) |

### Weeks 3 to 8: the full table
| | |
|---|---|
| **Goal** | A table of causes that the global fit could use |
| **Steps** | 1. All flavours in steps of momentum, s apart from u and d. 2. Below 100 GeV replace the straight lines, which fail there ([case 16](cases/16_curved_response/RESULT.md)). 3. Split "other content", +0.4% in gluon jets, into named parts. 4. **Test each large part directly:** the same events simulated again with one kind of particle exchanged, and new events with one setting changed, against the prediction of the table. 5. With you: which causes move together from one momentum to the next, and how each becomes one uncertainty |
| **Result** | The table with its covariance, and a package with tests that makes it for any pair of samples |
| **Done when** | Somebody else in the group makes the table for a new pair of samples without my help. A second program gives the same numbers. Every part above 0.3% has a direct test, passed or failed |
| **If it does not work** | Samples too small: fewer steps in momentum. The parts then keep a larger error, and the table says so |

### Week 8: decision with you
One page with the size and the error of each cause. You choose which open part comes next. My proposal is below. If the ambitious measurement looks better to you by then, this is where to start it.

### Weeks 8 to 12: do the rates of LEP hold at the LHC?
This is the part that can fail. I have played it through in simulation, with one program as pretend data and the other one for the corrections ([case 21](cases/21_kaon_rehearsal/RESULT.md)). **My first plan did not survive:** the ratio of kaons in gluon jets and in quark jets is the same in both programs where the tracker finds kaons, 1.24 ± 0.01 and 1.25 ± 0.02 for kaons of 1 to 20 GeV. What replaced it:

![Two questions](figures/fig_question.png)
*a: share of the momentum of gluon jets in K0S of 1 to 20 GeV, for four settings. b: the ratio for hard kaons, as expected for the real mixtures of jets. The black bars are the errors from the rehearsal. `python -m jetscope.kaons`*

**What can be done in the summer: how many kaons are there in LHC jets?** The Herwig settings that LEP excludes put 4.1% of the momentum of a gluon jet into these kaons. The three settings that agree with LEP put 2.8 to 3.3% there. So the amount says whether the rate measured at LEP holds in LHC jets. **It does not tell today's programs apart:** the corrected Herwig settings lie 13 and 16% above Pythia in multijet jets, about one error.

| Error on the amount of kaons | Gluon-rich jets (multijet events) | Quark-rich jets (opposite a Z boson) |
|---|---|---|
| Efficiency for all kaons, assumed | 10% | 10% |
| Loss that grows with the flight distance, assumed | 11% | 11% |
| Loss that depends on the momentum, assumed | 8% | 8% |
| Correction taken from the other program, seen in the rehearsal | 2% | 6% |
| Number of events | 2% | 4% |
| **Together** | **17%** | **18%** |
| Distance between Pythia and Herwig, settings of 2016 | 47% | 47% |

That is 2.8 and 2.6 errors. My rule asked for 3, so by the rule it does not decide yet. The first two lines are the ones to attack. For the second the data can help: the lifetime of the kaon is known, so the distribution of flight distances shows how the loss grows with the distance. It says nothing about a loss that is the same everywhere. The first line needs the track corrections of CMS, or a decay that is known. CMS sees 10% at large distance in the later part of 2016 and 50 to 60% in the earlier part ([public page](https://twiki.cern.ch/twiki/bin/view/CMSPublic/TrackingPOGDisplacedVtxKsRun2)), so only the later part is used.

**How pure are the samples?** Two thirds of the jets in multijet events are gluon jets. Opposite a Z boson 22% are gluon jets, 54% u or d, 13% s, 10% c, from public simulation, without b jets. The amount is measured in both samples and compared with each program for the same mixture. No jet has to be labelled in data.

**Is there enough data?**
- Gluon side: a first look at multijet data used 39,940 jets from 2.4 million events ([case 5](cases/5_collision_data/RESULT.md)). The record has 120.7 million.
- Quark side: I counted 21,515 central jets of 70 to 300 GeV opposite a Z boson in 12.0 million events with two muons. The two public muon records of 2016 together have 94.1 million events, so about 168,000 jets, 68,900 of them between 100 and 200 GeV.

**What it gives for the jet energy.** It tells with which error a rate from LEP may be used at the LHC. It does **not** settle the gluon row. A common error in the amount drops out there, because every number is relative to the jet opposite a Z boson. For that row see the ambitious plan.

| | |
|---|---|
| **Steps** | 1. Kaons in multijet data with the standard track corrections. 2. The flight distance against the known lifetime. 3. The same opposite a Z boson, first with muons. 4. b baryons: published LHCb rates in place of the rate at the Z. This needs no new measurement and is worth up to 0.47%. 5. If time is left: DELPHI open data, which your talk of August 2026 names |
| **Result** | For kaons and b baryons: the error that carrying the rate from LEP to the LHC costs |
| **Done when** | The amount has a total error below 15%, the flight distance agrees with the lifetime, and the result is compared with ATLAS (arXiv:1907.10862) and ALICE (arXiv:2211.08936) |
| **Reason to stop** | The lifetime test still fails in week 10. Then only published rates are used (ATLAS, LHCb, LEP), and the cause keeps its full size as uncertainty |

### Weeks 12 and 13: against your data, and handover
Compare the table with the flavour response that the group measures in data. Write down what it means for the top-mass work, also if it means nothing. A short note, the package, and an example in JitJet if you want one.

### What I need from the group
- The names of the Herwig samples in use, and of the program behind the flavour uncertainty.
- One hour a week. I explain one row of the table, without the AI. You say what is wrong with it.
- Something hidden in a sample, in week 1.
- Your flavour response from data, in week 12.

### What agents do, and what decides
| Work | Agent | Decides |
|---|---|---|
| Compare two samples and name suspects | yes | a new simulation with one thing changed, or a measurement |
| Read settings, release notes and code for the origin of a difference | yes | the program run with the setting changed |
| Write analysis code | yes, reviewed by me | made-up data with known answers, and a second program |
| Set the rule for a test | no, that is mine | written down before the result |
| Say that an effect is real | no | you and the data |

## The ambitious plan. If it works

**The idea in one sentence.** Today an uncertainty is often the difference between two programs. It could be a list of causes, each tested, with measured errors where a measurement exists, kept up to date by agents and decided by experiments.

**The first goal: which program describes strange hadrons in jets?** With Herwig corrected both programs agree with LEP on kaons, and their gluon jets still differ by half a percent. Jets made from scratch show where: in kaons above 20 GeV. Pythia puts 0.44 times as much into gluon jets as into quark jets, Herwig 0.64 to 0.72 times. In real mixtures 14% remain between the programs.

**I do not have a method for this yet.** My ratio of two samples did not give the truth back well enough to be judged: 0.7 ± 0.6 too much in one direction, because the simulation held only 60 hard kaons that a tracker finds. An earlier version of this plan named a number of jets that would be enough. It left this error out and is withdrawn ([case 21](cases/21_kaon_rehearsal/RESULT.md)). So the order is:

| Step | What | Go on if |
|---|---|---|
| **1. A method that closes** | One joint fit in place of a ratio. It takes the spectra of found K0S and Λ in multijet, Z + jet and photon + jet events and compares them with simulated events of each program, with u/d, s, c, b and gluon jets apart, the detector included. Tested with one program as pretend data. With the simple ratio an error of 3.5% needs roughly 25 to 275 times the simulated jets of the rehearsal, which used about 160,000 top pairs from each program. That is up to 45 million events. The public samples have 76 million from Herwig and about 300 million from Pythia ([DATA.md](DATA.md)), but reading them needs a computing cluster | the difference to the truth and the error of this comparison, added in squares, are below 5%, for each program as pretend data. Zero difference with an error of 30% does not pass |
| **2. Is the detector under control?** | Λ and K0S lose tracks in different ways, softer kaons and the lifetime give the loss with distance. An error for how close the two pions of a hard kaon fly | the error of the efficiency is below a third of the distance between the programs |
| **3. Only now: how many events?** | Count multijet, photon + jet, and Z bosons with muons and electrons | they are enough for three errors |
| **4. The measurement** | With the group, against ATLAS and ALICE where they overlap | |

**What it would be worth.** If the data choose one of the programs in this one thing, the kaon part of the gluon row (0.50 ± 0.08%) can be held against a measurement in place of a difference. How much that is worth, step 1 has to show.

| Where it could go | Why | First step | Reason to stop |
|---|---|---|---|
| **1. A table with every new sample.** A program makes it, an agent looks at what is new in it, a person decides | Programs, settings and releases change every year. Nobody has time to compare all of them by hand | The package of week 8 on two samples of the next production | Physicists find that most suspects of the agent are not worth a test |
| **2. A watch on the software.** The same 40 hand-made decays run in every new CMSSW release | The double simulation was repaired in 2022 and came back in 2023, in the configurations I tested. I found no public sign that anyone noticed it in Herwig samples. The test takes minutes | Offer the test to the developers, with the open issue 50253 | They have a test already |
| **3. Measured errors in place of differences,** cause by cause | Estimate: a cause of half a percent would be worth about 0.1% if its rate is measured, the measurement holds in LHC jets and the detector responds as simulated ([table](DETAILS.md#what-a-known-cause-is-worth)). None of these three is shown yet | The amount of kaons and the b baryons of weeks 8 to 12 | Rates at the LHC and at LEP disagree. The cause then keeps its full size |
| **4. A list of measurements, ordered by what they are worth** in jet energy | Neutrons and hyperons make as much as kaons in gluon jets, 0.5%, and I know of no measurement of neutrons in jets. A measurement that would shrink an uncertainty is easier to argue for | The list from the table of week 8 | The unknown rest is larger than all entries |
| **5. What ATLAS and CMS share** | The common top-mass result assumes "a strong correlation" for the b-jet and gluon-jet energy, because both experiments compare programs (arXiv:2402.08713). A fault in CMSSW is not shared. The number of b baryons is | One table with the published ATLAS causes next to these | The causes of ATLAS are not public in enough detail |
| **6. From LEP to a future e+e− collider** | At the Z there are clean gluon jets with identified particles. Your talk calls LEP data an easy entry to FCC-ee physics. The list of point 4 says which rates such a machine should measure for the LHC | DELPHI open data: repeat one published rate | The published rate cannot be reproduced |
| **7. Other uncertainties that are a difference of two programs** | The method only needs two samples and a list of what is in them | One case chosen by the group, with the same blind test first | The blind test fails |

**What I do not know.** How small the whole flavour uncertainty can get. "Other content" has no measurement behind it yet, the errors of single rows are 0.2 to 0.4%, and an error of the calorimeter model that both programs share does not show here at all. I would rather find out than promise it.

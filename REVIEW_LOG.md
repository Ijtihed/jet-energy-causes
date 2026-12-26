# Review log

Every correction that was made to this project, who found it and what changed. It is kept so that nothing gets lost. The current results are in [README.md](README.md) and [AGENTS.md](AGENTS.md), and the limits in [DETAILS.md](DETAILS.md#limits).

## 1. Two audits by AI agents, and what they changed
Two agents that had not taken part attacked the first version, one the physics, one the software and the AI tests. What they found:

| Found | Changed |
|---|---|
| Mean and median differ by a factor of two for b jets, and no text said which was used | both are in the table |
| The kaon part depends on what replaces the kaons | parts are named by the exchange, neutrals grouped by how badly the detector measures them |
| The error of the gluon number was too small (0.14) | now 0.21, from top pairs with true labels, no repaired label |
| The zero point was calculated from assumed flavour shares | measured in Z + jet events |
| "19 of 22 rows within two errors" is not a test | joint test with all correlations |
| The sentence "8 against 0" for the agent came from a weak opponent | removed; new small test |
| The fault was found by a program, and the text suggested an agent | said openly |
| Withdrawn numbers stood in the claims file as valid | every claim has a status |

## 2. The last two checks of the proposal
Two AI agents that had not taken part, one task each. More checks were possible; two were agreed beforehand.

1. Every number and statement. 95 statements of the proposal were held against the tables, the papers, the CMSSW code and public CMS files. 63 were right, 17 too strong, 10 unclear, 5 could not be checked by the agent, none was wrong. What changed:
- "half a percent can become less than 0.1%" became "about 0.1%, if rates measured at LEP hold at the LHC", with the measurements that say something about this
- each part is named together with the particles it replaces
- the proposal names the CMSSW pull requests and the open issue
- it says that newer CMS files give a larger gluon number, and asks why
- "audits" are called audits by AI agents

2. A critical reader. The agent was asked to read the proposal as a supervisor would, then to run the repository as a reviewing AI would. All commands passed. It tried to break things, and took the hidden-fault test blind (half right: it saw that all jets were too low, but took a constant shift for a factor). It gave this earlier version 8 of 10 for potential and 6 of 10 each for realism, quality and trust. Its condition: I have to be able to explain the fault and the gluon row without the AI.

| Its strongest objections | What changed |
|---|---|
| The kaon row was not honest. LEP cannot remove the half percent in gluon jets | The proposal says so. New calculation: where the two programs differ at the LHC, and what a measurement needs ([PLAN.md](PLAN.md)) |
| Weeks 8 to 12 were three analyses | one measurement; the others only if time is left |
| An error of the calorimeter model is shared by both programs and does not show | stated under Limits |
| 0.1% is the error of one cause, not of the total | stated, with what is not known about the total |
| Three changes that it made on purpose were not noticed: two in the texts, one by the second program | signs are now compared, the proposal has an evidence list, and the second program is now compared with the first directly |
| Rule and result are sometimes two minutes apart: who wrote the rules? | The AI wrote them, under my standing order that every test has a rule before its result. In the summer I write them ([PLAN.md](PLAN.md)) |

## 3. A reading from outside, and what it changed
After the two checks another AI assistant, which had no part in the project, read my summary of the findings. It did not see the repository or the PDF. It named three weak points. I agreed with all three.

| Weak point | What was done | What came out |
|---|---|---|
| Why is my gluon number so far from the one of CMS? | All comparisons side by side: programs, settings, definitions, labels, samples ([COMPARISONS.md](COMPARISONS.md)) | The CMS files of 2018 are closer to Herwig++ than to Herwig 7. Only the group can confirm it. (My first wording was too strong, see section 4) |
| The kaon measurement had no convincing design | Four designs played through in simulation, with impure samples, tracking errors and the number of events ([case 21](cases/21_kaon_rehearsal/RESULT.md)) | My plan would have failed. Weeks 8 to 12 are new, and the harder question moved to the ambitious plan |
| Both programs start from the same sums, and a fresh folder is not a clean computer | Other files read with another program ([case 20](cases/20_other_files/RESULT.md)), and a clean container | Agrees. The gluon number becomes +0.33 ± 0.14% |

I also took over its advice to promise causes that can be tested, not a full replacement of the uncertainty.

## 4. A second reading from outside, and what it changed
The same AI assistant then read the repository, the text of the PDF and the logs of the automatic checks. It did not run the code. It wrote: keep the project, but separate what is estimated from what is shown. It was right in every point that I could check.

| What it found | What I did |
|---|---|
| "About 810,000 quark-rich jets are needed" left out the 69% error of the method itself. My own output said so, my text did not | Withdrawn in all texts. I went back to the stored sums: the simulated samples hold only 60 and 111 hard kaons that a tracker finds, so the method was never really tested. The distance between the programs was also too large, 14% in real mixtures and not 18%. The plan now asks for a method that gives the truth back first, and a count of events last ([case 21](cases/21_kaon_rehearsal/RESULT.md)) |
| The parts of the table come from a fit. The independent checks cover only the totals | A direct test, with the rule written first: the same events simulated again with neutral kaons, or neutrons and hyperons, handed over as charged pions. The response changes by 0.88 ± 0.09 and 1.01 ± 0.07 times what the table predicts. Both confirmed. Other content (+0.41% in the gluon row) was not tested ([case 22](cases/22_swap/RESULT.md)) |
| The comparison with CMS left out my own multijet value and the verdict UNCLEAR, and one chi-square depended on an assumed error | Both are in the table now, with the chi-square for five assumed errors ([COMPARISONS.md](COMPARISONS.md)) |
| The known lifetime of the kaon tests how the loss grows with the distance, not a loss that is the same everywhere | Corrected. A public CMS page on exactly this is cited now |
| Today's programs are only 13 to 16% apart in the amount of kaons, about one error of the planned measurement | Said openly: it tests whether settings that agree with LEP also fit LHC jets, it does not choose between today's programs |
| Published measurements of strange particles in jets were missing (ATLAS, ALICE) | Named in the plan as the first comparison. Not used yet |
| Sentences in the proposal were too strong: "still does it", "shrinks to 0.1%", "gets the error of its measurement", "answers", "can be measured to 17%" | Rewritten. The gain is called an estimate now, and the first goal is an attribution that can be trusted |

## 5. A third reading from outside, and what it changed
The same AI assistant read the repository again. This time it took the stored numbers of the 605 jets, wrote its own calculation and got my values: 0.881 and 1.014, with errors of 0.093 and 0.074 (mine: 0.089 and 0.075). It did not run the detector simulation. Its points were limits and wording, not errors in the numbers.

| What it found | What I did |
|---|---|
| Over 95% of the information comes from jets rich in the exchanged particles | Calculated for ordinary gluon jets: 0.85 ± 0.10 and 1.03 ± 0.08. Then a new test in quark jets that were not chosen by content, with its own rule: 1.04 ± 0.11 and 0.86 ± 0.14, both confirmed ([case 23](cases/23_swap_quark/RESULT.md)). There, too, the rich jets carry the information |
| The line is forced through zero | With a free line 0.79 ± 0.13 and 0.88 ± 0.10 in gluon jets, 1.08 ± 0.14 and 0.81 ± 0.16 in quark jets. All agree with 1 within 1.7 errors. Reported next to the result |
| The exchange changes more than the kind of particle: energy, charge, tracks, particles outside the jet | Said in the result. It is an artificial change at the entrance of the detector, not a change of nature |
| Agreement is not the same as accuracy | Intervals are given. The new test asked beforehand whether agreement within 25% is shown. In quark jets alone it is not. Gluon and quark jets together lie within it, calculated afterwards |
| The slopes of the table have errors too | They add 0.01 to 0.02 |
| Nine sentences of the proposal were still too strong or unclear | Rewritten, among them "after its estimated effect is taken out" and "u, d, s together" |
| A test that gives the truth back with a large error must not pass | The rule in the plan now asks that difference and error together stay below 5% ([PLAN.md](PLAN.md)) |

A fourth reading followed the new test. The same AI assistant calculated the quark jets again from the stored numbers: 1.041 and 0.858, with errors of 0.114 and 0.140 (mine: 0.113 and 0.138). It proposed the plain average as one more check. It agrees: measured minus predicted −0.21 ± 0.56% and +0.17 ± 0.57%. Eight more sentences of the proposal were made exact, among them which particles are simulated twice, and that the first look at LHC data does not choose between the programs. Its advice was to stop here: a physicist's reading is worth more now than another simulation. After that the proposal was rewritten to be simpler and shorter. The sentences quoted in sections 2 to 5 are from earlier versions.

A fifth reading looked at the short proposal and the front page (version f67f59c). It asked for more exact words, and these changed:
- the b-jet number is named as a mean, relative to the jet opposite a Z boson, with the median next to it
- the test with one setting changed is described as new events without pileup
- the double counting is called known, and the effect on the difference between the programs is named as the contribution
- the parts of the gluon number name charged pions as the reference
- the kaon rate at LEP is given with one line changed, too
- the result of the program stands next to that of the agent
- weeks 8 to 12 are a feasibility study first
- the CMS files of 2018 are back in the proposal, as a question to the group

It also asked for a longer paragraph on limits in the proposal. The full list stays in [DETAILS.md](DETAILS.md#limits).

## 6. Corrections of the AI's own work
- It dropped its own caveat. The output of the rehearsal said that 810,000 quark-rich jets are needed "without the error of the rehearsal". That error was 69%. The proposal, the plan and the result gave the number without the caveat. It also took the distance between the programs from pure jets, not from the real mixtures. A second reading from outside found it ([case 21](cases/21_kaon_rehearsal/RESULT.md)).
- It left out a number that did not help. The comparison with CMS did not mention its own multijet value for today's programs (+1.42 ± 0.34), nor that the rule of case 18 had said UNCLEAR. It called a fit "Herwig++ and not Herwig 7" that depends on an assumed error. Same reader ([COMPARISONS.md](COMPARISONS.md)).
- It planned a measurement that would have shown nothing. The ratio of kaons in gluon and quark jets was to decide between the programs. Where a tracker finds kaons, both programs give the same ratio. It also expected that the tracking efficiency cancels in the ratio; it does not. And it forgot that 28% of the light quarks from W decays are strange. The rehearsal showed all three ([case 21](cases/21_kaon_rehearsal/RESULT.md)), after a reader from outside had asked for a design.
- It called a fresh folder a clean environment. The checks now ran in a container without network.
- It let LEP decide a question that LEP cannot decide. The proposal put the 0.50% of neutral kaons in gluon jets next to "Herwig makes 1.41 times the kaons of LEP" and promised 0.07%. Its own tables say that the 0.50% stays when Herwig is corrected. The second of the two last checks found it.
- It wrote "27 of 28 within 2.3 errors" where the value was 2.32, and a round "24 of 28 within 2" looked less good. Corrected.
- It wrote that the second program would notice a flipped sign in `causes.py`. It did not: it read a stored file. There is a test for it now, and check 1 notices it.
- In an earlier version of the proposal 32 of 95 statements were too strong, unclear or could not be checked. The first of the two last checks found them (section 2).
- It wrote that the kaon fault "is the cause" of the rise in a CMS thesis, although its own test had said "part of it", and left that test out of the text. A reviewing agent found the omission. The follow-up test found the next part (`cases/15_thesis_question/`).
- It took only the kaons out when it wrote "without the fault". Other hadrons are copied as well.
- It wrote "kaons −0.5%" without saying what takes their place. With another zero point the same data give another number, even another sign. Found by an audit, then proved (`formal/`).
- It gave the gluon number an error that was too small (0.14, now 0.21).
- It did not say that its numbers are means. With the median the b-jet number is half as large.
- It claimed that straight lines are good enough and predicted that the test would say so. The test said no, below 100 GeV (`cases/16_curved_response/`).
- It claimed that an agent with tools was needed for the blind case. One reading of the general comparison was enough (`cases/6_blind_case/RESULT_ONE_READING.md`).
- It compared the agent with a weak script and wrote "8 against 0". A reviewing agent objected. A stronger baseline found 7 of 8.
- Its test data gave part of the answer away, twice. The tested agent reported the first case, an audit the second.
- It gave a total and its parts relative to different zero points, and concluded that LEP rates bring the gluon difference close to 0.1%. Two reviewing agents found it (`cases/10_gluon_jets/RESULT_FORMULA.md`).
- It predicted twice that another Herwig setting would change gluon jets against quark jets (`cases/14_strange_setting/`). The second time the first failure already held the reason.
- It predicted that lost tracks explain the rest in b jets. They do not. It also noted a difference in lost tracks from a fifth of the data that all the data do not show.
- It compared top pairs with all W decays in one program with one-lepton top pairs in the other. An agent that looked for the cause of the rest noticed it. Repaired in `cases/8_b_minus_light/`.
- It claimed that particle content explains b jets in top pairs completely. Unlike baryons had been put in one group.
- It expected that Lambda baryons would tell how many neutrons are in a jet. The test failed.
- Its answer key for the blind case was incomplete. The blind agent was right and the key was not.
- An analysis script dropped decayed kaons without a warning. Found because a count did not match.
- Without tools (one-shot), its first guess in the blind case was wrong (55% sure of "another generator").
- Clock times in its notes were wrong. The order of rules and results was taken from the commit history instead.

## 7. Open questions for a reviewer
- The rules. For each case compare `PREREG*.md` with `RESULT*.md`. Was the rule followed? Was an amendment made after a result was seen? Each amendment says what was known at that time.
- b jets. The size of the fault in the public samples is calculated, not simulated. The mechanism was tested in other events. Is the size right for a second copy? Leave out blocks, exchange the samples, change the content terms.
- Gluon jets. The cancellation was found by looking. Is the later prediction in jets made from scratch (`cases/10_gluon_jets/PREREG_PURE.md`) a real test of it? How much do the parts change with another zero point (`python -m jetscope.identify`)?
- The parts. They come from a fit. Two of them have a direct test in simulated gluon jets ([case 22](cases/22_swap/RESULT.md)) and quark jets ([case 23](cases/23_swap_quark/RESULT.md)). Nearly all of its information comes from jets where these particles carry more than 15% (21% of all gluon jets for kaons); below that it finds 0.30 ± 0.36 for kaons. The line is forced through zero; with a free line both values of the gluon jets drop by about 0.1, those of the quark jets move by less than 0.05. In quark jets without kaons the response moved by two errors where it should not move, and with the slopes of multijet events the kaons give 1.26 ± 0.14. The exchange itself is artificial: charge and energy of the event are not kept. Is that the right test? And what is in "other content"?
- Kaons in gluon jets. With one Herwig line corrected both programs agree with LEP, and the kaon part of the gluon row stays (`python -m jetscope.worth`). So LEP does not decide it. Can LHC data? In my rehearsal none of four designs reaches three errors, and for hard kaons the method itself is untested ([case 21](cases/21_kaon_rehearsal/RESULT.md)). Are the assumed tracking errors too large or too small? Would the joint fit of the [plan](PLAN.md) give the truth back?
- The files of 2018. They are closer to Herwig++ than to Herwig 7 ([COMPARISONS.md](COMPARISONS.md)). With an assumed error of 1% both fit. All numbers were known before I calculated this. What is the right error of these files?
- LEP. How much of the comparison depends on my simplified copy of the DELPHI selection? May a rate from 24 GeV jets be used at 100 to 200 GeV? I do not know, and the project says so.
- The small AI test. The agent could compare 13 samples of the same program with each other. How much of its 13 of 13 is left with one pair alone?
- The weakest claims. My candidates: the kaon rate in collision data (tracking not corrected, one check missed), what the CMS files of 2018 contain (they do not name their samples), and the 17% expected for the kaon measurement (it rests on assumed errors).

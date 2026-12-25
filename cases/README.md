# Cases

One folder per question. `PREREG*.md` is the rule, written before the result. `RESULT*.md` is the result, with the verdict by that rule. What each case found is in [DETAILS.md](../DETAILS.md#what-was-tested), all verdicts are in [EXPERIMENTS.md](../EXPERIMENTS.md).

The files are copied from the working project without polishing. So they name folders that are not here (`experiments/`, `agents_raw/`, `results/`) and use short names for the tests (K5, R6, ...).

## When was the rule written, when the result?
Taken from the commit history of the working project, 24 and 25 December 2026, with the short hash of each commit. That history is not public. **So from here you cannot verify these times;** take them as my statement. "Changed" lists later changes of the file with the rule. Each file says what was changed and what was known then; some changes only corrected clock times.

| Test | Rule, day and time | Result | Case |
|---|---|---|---|
| K1_kaon_duplicate | 24, 11:55 (3b9563a), changed 12:02 | 24, 12:39 (48b66c9) | [list](../EXPERIMENTS.md) |
| K3_flavour_closure | 24, 12:10 (37b7048), changed 12:11, 12:24, 12:27 | 24, 12:45 (2e2aba2) | [list](../EXPERIMENTS.md) |
| K1b_kaon_energy | 24, 12:40 (baa0fe8), changed 12:45 | 24, 12:59 (346fcf9) | [2_kaon](2_kaon/RESULT_C1B.md) |
| K3b_transfer_to_top | 24, 12:45 (2e2aba2), changed 12:46, 13:01 | 24, 16:57 (f08e482) | [list](../EXPERIMENTS.md) |
| K1c_kaon_in_top | 24, 13:00 (0c7c28e) | 24, 13:08 (69bbc38) | [list](../EXPERIMENTS.md) |
| K4_particle_content | 24, 13:08 (fb8140a), changed 17:00 | 24, 17:01 (35df749) | [list](../EXPERIMENTS.md) |
| C1_same_events | 24, 15:41 (b247917), changed 16:16, 16:32<br>C1C 24, 16:29 (34c93a2), changed 16:29, 16:38, 16:50 | C1A 24, 16:12 (ab206c4)<br>C1C 24, 17:11 (9ce1886)<br>C1B 24, 22:22 (8e2907f) | [2_kaon](2_kaon/RESULT_C1B.md) |
| K5_thesis_distance | 24, 16:20 (54a1102), changed 16:34 | 24, 17:35 (40a8109) | [15_thesis_question](15_thesis_question/RESULT.md) |
| G1_visible_to_invisible | 24, 17:53 (9bbca6c), changed 18:04, 18:45, 19:15 | 24, 18:46 (e48ba8a) | [list](../EXPERIMENTS.md) |
| B1_b_baryons | 24, 18:04 (5c8a6e5)<br>B1B 24, 18:19 (1cf5be4), changed 19:15 | 24, 18:06 (2abb4d0) | [3_b_baryons](3_b_baryons/RESULT.md) |
| B2_lep | 24, 18:14 (3291bcb), changed 18:30, 19:15 | 24, 18:20 (6ec9944) | [4_kaon_rates](4_kaon_rates/RESULT.md) |
| S1_kaons_and_response | 24, 18:34 (65165de), changed 19:15 | 24, 18:43 (f5d67aa) | [4_kaon_rates](4_kaon_rates/RESULT.md) |
| D1_collision_data | 24, 18:46 (e48ba8a), changed 19:15, 19:15 | 24, 22:22 (8e2907f) | [5_collision_data](5_collision_data/RESULT.md) |
| E0_calibration | no rule | 24, 19:15 (54b9b15) | [list](../EXPERIMENTS.md) |
| A1_agent_tests | 24, 19:17 (8ac1c44), changed 19:23, 22:28, 22:36, 23:00<br>T2B 24, 23:51 (f8f06a3) | T3 24, 22:22 (8e2907f)<br>T2 24, 22:26 (bfb3529)<br>T1B 24, 22:44 (8ba674c)<br>T1 24, 22:59 (8fda7d2)<br>T1B2 24, 23:06 (92a62a0)<br>T2B 24, 23:53 (6dae73b) | [list](../EXPERIMENTS.md) |
| S2_budget | no rule | 24, 19:23 (1908b21) | [1_budget](1_budget/RESULT.md) |
| R1_rest_top_pairs | 24, 22:36 (6b3e2a3), changed 22:49 | 24, 22:40 (05b105c) | [list](../EXPERIMENTS.md) |
| R2_track_density | 24, 22:42 (d87fafc), changed 22:49 | 24, 22:47 (f5cf3a7) | [list](../EXPERIMENTS.md) |
| R4_same_process | 24, 22:55 (b85b27a), changed 23:00 | 24, 23:05 (f2fe684) | [8_b_minus_light](8_b_minus_light/RESULT.md) |
| R5_cms_quantity | 24, 23:15 (073ce17), changed 23:26, 23:34 | 24, 23:26 (ce254f9) | [9_cms_quantity](9_cms_quantity/RESULT.md) |
| R6_gluon | 24, 23:51 (f8f06a3) | 25, 00:05 (701b247) | [10_gluon_jets](10_gluon_jets/RESULT.md) |
| R7_coupling | 24, 23:53 (6dae73b) | 25, 00:34 (b4590dd) | [10_gluon_jets](10_gluon_jets/RESULT.md) |
| R8_pure_gluon | 25, 00:02 (3cc80c4) | 25, 00:22 (ecefb18) | [10_gluon_jets](10_gluon_jets/RESULT.md) |
| R9_lep_gluon | 25, 00:05 (8817b91), changed 00:07, 00:55 | 25, 00:14 (ec461f2) | [11_lep_gluon_jets](11_lep_gluon_jets/RESULT.md) |
| R10_strangeness | 25, 00:37 (c0a67eb), changed 00:45, 00:55, 03:25 | 25, 03:24 (7db2434) | [14_strange_setting](14_strange_setting/RESULT.md) |
| R11_reference | 25, 00:45 (951e6cc) | 25, 03:24 (7db2434) | [10_gluon_jets](10_gluon_jets/RESULT.md) |
| K5b_other_hadrons | 25, 04:03 (c5bc44e) | 25, 05:20 (cbd9db2) | [15_thesis_question](15_thesis_question/RESULT.md) |
| C1d_other_hadrons | 25, 05:08 (7fbed02) | 25, 05:20 (cbd9db2) | [2_kaon](2_kaon/RESULT_C1B.md) |
| G2_older_programs | 25, 07:51 (69c0f3d), changed 08:55, 09:16, 09:18, 09:27 | 25, 09:28 (ccda948) | [18_older_programs](18_older_programs/RESULT.md) |
| E1_nonlinear | 25, 08:45 (558ddaa) | 25, 09:04 (2823869) | [16_curved_response](16_curved_response/RESULT.md) |
| E2_top_labels | 25, 08:51 (afb9204), changed 09:11 | 25, 09:13 (eb79115) | [17_true_labels](17_true_labels/RESULT.md) |
| small_test | 25, 10:01 (cc0fecb) | 25, 11:44 (f6c3883) | [small_test](../benchmark/small_test/RESULT.md) |
| H1_from_nanoaod | 25, 15:31 (560da35), changed 15:44 | 25, 16:09 (0fd4dfa) | [20_other_files](20_other_files/RESULT.md) |
| H2_kaon_design | 25, 15:31 (560da35), changed 15:47, 15:52, 15:53 | 25, 16:09 (0fd4dfa) | [21_kaon_rehearsal](21_kaon_rehearsal/RESULT.md) |
| H4_swap | 25, 17:03 (bd94d2a) | 25, 19:31 (cb1b3c4) | [22_swap](22_swap/RESULT.md) |
| H5_swap_quark | 25, 19:48 (82177c1) | 25, 22:32 (5a8bb96) | [23_swap_quark](23_swap_quark/RESULT.md) |

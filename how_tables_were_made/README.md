# The scripts behind the tables, as they were run
They are here so that a reader can see what went into each table. They expect the folders of the full project (particle tables of some GB read from the CMS open data, CMSSW for the generator runs), so they do not run from this folder alone.

| Table | Made by |
|---|---|
| `flavours_tt`, `flavours_mj`, `flavours_hi` | `python -m jetscope.read` (particle tables from public MiniAOD), then `r2_sums.py` (sums of products per block), `r4_export.py`. Result: `r4_result.py` |
| `flavours_gl` | `r6_labels.py` (parton label), `r6_sums.py`, `r9_export.py` |
| `pure_jets` | `r8_cfg.py` (generator configuration), `r7_table.py` (jets to particle tables), `r9_export.py` |
| `lep_three_jet` | `cases/4_kaon_rates/lep_cfg.py`, `cases/11_lep_gluon_jets/lep3.py`, `r9_export.py` |
| `reference` | `cases/9_cms_quantity/r5_ref.py`, `r5_export.py` |
| `mixture.json` | `r11_fractions.py`. Result with the CMS formula: `r11_result.py` |
| `settings` | `cases/14_strange_setting/r10_mods.py` (the changed settings), `r8_cfg.py`, `cases/4_kaon_rates/lep_cfg.py`, `r10_n.py` |
| `thesis`, `copies` | `k5b_extract.py`, `k5b_export.py`, `copies_table.py` |
| `same_events_*` | `cases/2_kaon/` (generator, simulation and reconstruction with the setting off and on), `c1d_meas.py` |
| `flavours_tl` | `e2_partons.py` (true parton label in top pairs), `e2_table.py` |
| `curved` | `e1_fit.py` (boosted trees), `v2_curved.py` |
| `responses`, `others`, `reference_hist`, `number_of_b` | `v2_sums.py`, `v2_extra.py` |
| `thesis_curves.json` | the curves of Figure 6.17 of the thesis of A. Potrebko, read from its vector graphics |
| `nanoaod` | `python verify/from_nanoaod.py read` for each record of case 20, then `pack` |
| `kaon_rehearsal` | `cases/21_kaon_rehearsal/h2_export.py` |
| `handover_cmssw.json` | outcomes of the hand-made decays of case 2 in nine versions of CMSSW |
| `look_limits.json` | `python -m jetscope.look limits` on 60 untouched pairs |
| `budget_*`, `b_baryons`, `collision_data` | `python -m jetscope.export_tables` (in the project: `export_tables.py`) |

`tables/SHA256SUMS` holds the check sums. `python -m jetscope check` compares them.

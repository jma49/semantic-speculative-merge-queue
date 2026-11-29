# When Does Separating Likely-Interfering Changes Help a Merge Queue?

The current anonymous IEEEtran manuscript is **When Does Separating Likely-Interfering Changes Help a Merge Queue? A Load-Aware Simulation Study with Native Queue Observations** (response to the blind review in `reports/review_fable52_blind_v9.md`; see `reports/response_fable52_v10.md`). Its evidence: 600 public merged PRs; a discrete-event simulator whose CI verdicts depend only on the full candidate tree, swept from each trace's observed merge rate to 90 PRs/h; a warm-up horizon sweep on 1,000-PR cohorts; a 30-day time-sampled audit of native GitHub merge queues in TypeScript and Cargo; and executable Git and QuixBugs experiments. Queue arrivals and interference in the public projects are modeled; the Git and Python experiments execute real tests.

From the repository root, verify the current release offline with Python and Git:

```sh
python3 eval/verify_submission.py --verify-only
python3 -W error -m unittest discover -s tests
```

Regenerate the manuscript macros, tables and figures with `python3 eval/export_v10_displays.py` (and `python3 eval/export_v7.py` for the trace and executable totals), and the AI disclosure with `python3 scripts/gen_ai_disclosure.py`. Build the PDF with `latexmk -pdf main.tex` in `paper/`. Create the companion anonymous review supplement with `python3 scripts/build_review_zip.py --output ../ssmq-review.zip`. The builder verifies a freshly extracted copy.

The paper's sealed runs are `runs/v10_load_sweep`, `runs/v10_tree_controlled`, `runs/v10_warmup_expansion`, `runs/queue30` and the executable `runs/v7_exp0`, `v7_exp10`, `v7_exp11`, `v7_exp12`. Runs under the superseded batch-membership fault model (`runs/v7_sim_*`, `runs/v8_*`, `runs/v9_sensitivity`), the eight-day queue audit, and earlier numbered runs (`runs/v2_*` through `runs/v6_*`) are retained unmodified and verified but are not cited by the manuscript; the review package ships only the runs its verifier needs.

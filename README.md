# When Does Separating Likely-Interfering Changes Help a Merge Queue?

The current anonymous IEEEtran manuscript is **When Does Separating Likely-Interfering Changes Help a Merge Queue? A Load-Aware Simulation Study with Native Queue Observations** (response to the blind review in `reports/review_fable52_blind_v9.md`; see `reports/response_fable52_v10.md`). Its evidence: 600 public merged PRs; a discrete-event simulator whose CI verdicts depend only on the full candidate tree, swept from each trace's observed merge rate to 90 PRs/h; a warm-up horizon sweep on 1,000-PR cohorts; a 30-day time-sampled audit of native GitHub merge queues in TypeScript and Cargo; and executable Git and QuixBugs experiments. Queue arrivals and interference in the public projects are modeled; the Git and Python experiments execute real tests.

From the repository root, verify the current release offline with Python and Git:

```sh
python3 eval/verify_submission.py --verify-only
python3 -W error -m unittest discover -s tests
```

Regenerate the manuscript macros, tables and figures with `python3 eval/export_v10_displays.py` (and `python3 eval/export_v7.py` for the trace and executable totals), and the AI disclosure with `python3 scripts/gen_ai_disclosure.py`. Build the PDF with `latexmk -pdf main.tex` in `paper/`. Create the companion anonymous review supplement with `python3 scripts/build_review_zip.py --output ../ssmq-review.zip`. The builder verifies a freshly extracted copy.

## Generalization and robustness runs (v11)

Five further sealed runs answer the remaining requests of the blind review (results: `reports/generalization_v11.md`; generated tables: `reports/generalization_v11_tables.md`, rebuilt with `python3 eval/v11/report.py`). Every command below works from a clean shell in the repository root; the scripts set their own import paths, so `python3 -I` works too.

| Run | Harness | Cells | Re-simulation cost (CPU time, Apple M-series) |
|---|---|---|---|
| `runs/v11_matched_arms` | `eval/v11/matched_arms.py` | 8,880 | about 7 CPU-min |
| `runs/v11_latency_export` | `eval/v11/latency_export.py` | 19,680 (per-PR vectors in `latencies.jsonl.gz`) | about 13 CPU-min |
| `runs/v11_capacity_bound` | `eval/v11/capacity.py` | 114,960 | about 2.9 CPU-h |
| `runs/v11_predictor_sweep` | `eval/v11/predictor_sweep.py` | see manifest | about 3 CPU-h, up to 2.2 GB RAM per worker (TypeScript, uncapped cones) |
| `runs/v11_bugsjs_express` | `eval/bugsjs_v11/harness.py` | real JavaScript faults | about 15 min wall; needs git, Node and npm and network access |

Checks without re-running (seconds to a few minutes; included in `eval/verify_submission.py --verify-only`):

```sh
python3 eval/v11/matched_arms.py --verify-only
python3 eval/v11/latency_export.py --verify-only
python3 eval/v11/capacity.py --verify-only
python3 eval/v11/predictor_sweep.py --verify-only
python3 eval/bugsjs_v11/harness.py --verify-only
```

Each `--verify-only` checks the manifest, input and output hashes, the full cell grid, regenerates `summary.json` byte for byte, and compares every cell that overlaps an earlier sealed run (`v10_tree_controlled`, `v10_load_sweep`, `v10_warmup_expansion`) on accepted count and P95. Add `--resimulate` to any of the four simulation harnesses to re-run every cell and compare byte for byte, or run them all with `python3 eval/verify_submission.py --verify-only --full-resimulation` (about 6 CPU-hours; use `--jobs N` per harness for parallelism, default 8). `python3 eval/bugsjs_v11/harness.py --verify-only --reexecute` fetches the pinned BugsJS commits into `.cache/bugsjs` (or `$SSMQ_BUGSJS_WORKDIR`), installs dependencies with `npm ci --ignore-scripts` from the frozen lockfiles in `data/bugsjs_express/locks`, and re-executes everything; the green test set depends on the Node major version, so compare under the version recorded in the manifest. Re-fetch the benchmark metadata with `python3 eval/bugsjs_v11/fetch.py`.

The pair-conflict rate is a parameter: `--rates` (default `0.005 0.001 0.0003`) and `--repos` (any `data/traces` or `data/warmup_expansion` file stem) select the grid, and `--run-id` names a new run, e.g. `python3 eval/v11/predictor_sweep.py --rates 0.0004 --run-id v11_predictor_sweep_calibrated`. Seal only committed code: the harnesses refuse to seal when an input file is modified or untracked.

The paper's sealed runs are `runs/v10_load_sweep`, `runs/v10_tree_controlled`, `runs/v10_warmup_expansion`, `runs/queue30` and the executable `runs/v7_exp0`, `v7_exp10`, `v7_exp11`, `v7_exp12`. Runs under the superseded batch-membership fault model (`runs/v7_sim_*`, `runs/v8_*`, `runs/v9_sensitivity`), the eight-day queue audit, and earlier numbered runs (`runs/v2_*` through `runs/v6_*`) are retained unmodified and verified but are not cited by the manuscript; the review package ships only the runs its verifier needs.

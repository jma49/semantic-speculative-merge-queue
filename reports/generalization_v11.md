# Generalization and robustness experiments (v11)

This report covers the experiments that the response to the blind review (`reports/response_fable52_v10.md`) left partial or open: review changes 5, 7, 8, 9 and 12, and figure request F-3. Each experiment is its own sealed run. Every run's manifest has `run_id`, `timestamp_utc`, `git_commit`, `harness_sha256`, `dataset_sha256`, `command`, `seeds` and `artifact_sha256`, and each run was sealed only after its code was committed (the harnesses refuse to seal otherwise). Full tables generated from the sealed summaries are in `reports/generalization_v11_tables.md` (`python3 eval/v11/report.py`). Numbers quoted below are copied from those tables and summaries. Nothing here has been written into `paper/` yet.

| Run | Review item | Cells | Re-uses / checked against |
|---|---|---|---|
| `runs/v11_predictor_sweep` | change 8 (predictor, P3-a/b, P5-e) | 67,680 | `v10_warmup_expansion` (sealed predictor cells reproduced exactly) |
| `runs/v11_matched_arms` | change 9 (P6-b) | 8,880 | `v10_tree_controlled`, `v10_load_sweep` (1,080 cells reproduced exactly) |
| `runs/v11_capacity_bound` | change 7 (P6-c) | 114,960 | `v10_load_sweep` summary (bound vs sealed throughput) |
| `runs/v11_latency_export` | change 12, F-3 | 19,680 (2.95 M per-PR values) | `v10_tree_controlled`, `v10_load_sweep` (6,240 cells reproduced exactly) |
| `runs/v11_bugsjs_express` | change 5 (P9-b) | 27 bugs, 82 cases | method of `v7_exp12_quixbugs` |

**Conventions.** Simulation contrasts use the same statistics as `eval/baselines_v8/export_v8_baselines.py:paired_contrast`. The unit of inference is the seed block: 20 seeds (1001–1020), each block the mean of the three repositories (n = 20 paired blocks, 60 paired cells). Intervals are 95% percentile bootstrap intervals over blocks (10,000 draws, seed 11629), and p is the exact two-sided sign test over blocks. There is no multiplicity correction, and inference is conditional on the three traces. "Accepted" counts are out of 150 PRs (out of the 250-PR suffix for the cohort runs). Survivor P95 is over accepted PRs only, so it is always read alongside accepted counts.

**Fault rate as a parameter.** Every experiment that depends on the pair-interaction rate runs at 0.005, the current sparse setting, and at 0.001 and 0.0003, which bracket the per-repository point estimates in the exploratory calibration (`reports/conflict_calibration_feasibility.md`: about 3e-4 to 5e-4 for the nominal placement). The dense 0.18 stress row is kept where earlier runs had it. To rerun with a calibrated value, pass `--rates <p> --run-id <new id>`. Repositories are named by file stem (`--repos`), so cohorts fetched by the parallel calibration task can be added without code changes.

---

## 1. Predictor sweep (review change 8): `runs/v11_predictor_sweep`

**Design.** The sweep uses the 1,000-PR cohorts (`data/warmup_expansion`, any cohort file accepted by stem), the fixed last 250 PRs as the evaluation suffix, and warm-up W ∈ {200, 750}. There are 22 predictors, all learned from warm-up PRs only (`eval/v11/predictors.py`):

- touched files only (no history);
- the filtered co-change cone over max_files ∈ {5, 10, 20, 50, 100, no cap} × min_support ∈ {1, 2, 3};
- the sealed filter (20, 1) with two-level directory cliques added back;
- directory cliques alone;
- the unfiltered v7 cone.

This separates the two changes bundled in the sealed filter (P3-b): `cochange_minf_s1` keeps the mega-PRs and drops directory cliques, `cochange_m20_s1+dir` drops mega-PRs and keeps directory cliques, and `full_v7` keeps both. Ground truth is never generated from a predictor's graph. It is either directory-proxy pairs (both PRs touch a common immediate parent directory in the evaluation window) or uniform pairs, at 0.005, 0.001 and 0.0003, with unary defects 0.08 and flakes 0.05. For a given repository, placement, rate and seed it is identical across W and predictors. Loads are 30 PRs/h (×5, as in `runs/v10_warmup_expansion`) and 6 PRs/h (×1). Each predictor drives a stacked-batch arm and the unstacked SSMQ-FilteredCone arm, in which packing, gate and ranker all read the predictor. These are compared with StackedBatch-FIFO, FIFOBatchRetry and SSMQ-NoCone; the baselines do not depend on the predictor. Grid: 2 W × 2 placements × 3 rates × 2 loads × 3 repositories × 20 seeds × 47 policy arms = 67,680 cells. The 240 cells that coincide with `runs/v10_warmup_expansion` (sealed predictor, directory proxy, 0.005, ×5) reproduce its accepted count, P95, overlap share and recall exactly. The lazy co-change cone used here is tested equal to the sealed `FilteredConeGraph` (`tests/test_v11_predictors.py`); the sealed class's pair table does not fit in memory once the file cap is lifted on TypeScript.

**Predictor quality against independent truth** (pooled over 60 cells; full tables in the generated file, section 1).

- **Directory proxy, 0.005, W = 750** (1,068 injected pairs):
  - files only: recall 0.51 (540/1,068), precision 0.0052, lift 9.1;
  - sealed filter: recall 0.76 (807/1,068), precision 0.0015, lift 2.6, overlap share 0.297;
  - unfiltered v7 cone: recall 1.00, precision 0.0007, lift 1.2, overlap share 0.851.
- Lowering the file cap or raising the support moves predictors along the same frontier, from high recall and low precision to the reverse. No setting gets both.
- A longer history raises recall and lowers precision. For the sealed filter, W = 200 → 750 takes recall from 0.71 to 0.76, lift from 3.1 to 2.6, and overlap share from 0.229 to 0.297.
- The directory proxy is partly structural and still correlated with path-based predictors: files-only predictors reach 51% recall, because two PRs touching the same file share its parent directory.
- **Uniform truth**, the null control: every predictor has lift between 0.89 and 1.16 in every block (e.g. 0.97–1.04 at 0.005, W = 750, 9,352 injected pairs). This is expected, since uniform pairs carry no path information.
- Denominators at 0.0003 are small: 70 injected directory-proxy pairs and 560 uniform pairs over 60 cells.

**Effect on the queues.**

- **Unstacked queue: no predictor helps, at any setting.** In all 24 blocks (W × placement × rate × load), 0 of 22 predictors give the unstacked filtered-cone queue a P95 interval below FIFO. Against the cone-off arm, the P95 difference ranges from −1.5 to +582.5 min. The penalty grows with overlap share: at W = 750, directory proxy, 0.005, 30 PRs/h it is +64.9 min for files only, +134.1 for the sealed filter, and +530.6 for the v7 cone, all against NoCone. The narrowest predictors cost least, and none removes the penalty. The negative unstacked result therefore does not depend on the single post hoc filter setting (P3-b).
- **Stacked batch queue: the gain tracks how much a predictor narrows batches, not what it predicts.**
  - Across the 22 predictors, the stacked-batch P95 change is rank-correlated with overlap share at ρ = −0.85 to −1.00 in 22 of 24 blocks (−0.52 and −0.60 in the two uniform 0.005, 6 PRs/h blocks).
  - Under uniform truth, where every predictor's lift is about 1, the broadest cones still give the largest gains. At W = 750, 0.005, 30 PRs/h: the v7 cone −1,194.6 min [−1,212.0, −1,178.3] with accepted −2.17; the sealed filter −435.7; files only +11.9 [−10.8, +34.9].
  - Under the directory proxy, the sealed filter gives −222.9 [−252.7, −193.6] and the v7 cone −386.3, at a cost of −1.72 and −5.42 accepted PRs.
  - Broader cones put fewer PRs in each stage and cut the cancellations caused by failing stage heads. They do this whether or not the separated pairs are the interfering ones.
- **At the calibration-band rate the stacked gain depends on the predictor and placement.** At 0.0003 and 30 PRs/h:
  - the sealed filter gives +6.8 (W = 200) and +2.5 [−25.3, +28.7] (W = 750) under the directory proxy, and −28.1 and −56.2 [−80.9, −31.4] under uniform truth;
  - 8 of 22 predictors are significantly worse than FIFO at W = 750 under the directory proxy, and 6 of 22 under uniform truth; narrow predictors are worse (files only +29.6 and +33.0) and broad ones better (v7 cone −86.0 and −229.0, with −6.60 and −6.03 accepted PRs).
  - At 6 PRs/h, all 22 predictors lower stacked P95 in every 0.0003 and 0.001 block. The largest gains, all from the v7 cone, are 36.7–129.6 min, and they cost 3.4–4.3 accepted PRs. Those cohort streams are past the stacked-batch capacity at 6 PRs/h (section 3).
- **Separating the bundled components.** With the file cap removed (`cochange_minf_s1`), the sealed filter's stacked gain at W = 750, directory proxy, 0.005, 30 PRs/h grows from −222.9 to −353.5, and its unstacked penalty against FIFO from +374.2 to +589.5. Adding directory cliques back (`cochange_m20_s1+dir`) gives −381.3 and +650.0. Both components act through overlap share in the same direction, and neither is a better predictor (lift 1.47 and 1.40, against 2.55).

---

## 2. Matched arms (review change 9): `runs/v11_matched_arms`

**Design.** In the sealed runs the unstacked filtered-cone arm (SSMQ-FilteredCone) and the cone-off arm (SSMQ-NoCone) differ in more than packing. The retry gate (`_failure_risk`) and the suspect ranker (`_rank_suspects`) read each arm's own cone map. We added two matched variants that keep packing unchanged and swap only those inputs: FilteredCone with the gate and ranker reading the unfiltered cones (matched to NoCone), and NoCone with the gate and ranker reading the filtered cones (matched to FilteredCone). The wrapper (`eval/v11/common.py`) copies the two engine methods verbatim, substituting the input map. With default inputs it reproduces `run_tree` exactly for all 17 policies (`tests/test_v11_common.py`). The grid covers 3 placements × 3 rates × 4 loads (trace rate, 6, 30 and 90 PRs/h), plus the dense row: 37 conditions × 60 cells × 4 arms. Every FilteredCone and NoCone cell that overlaps the sealed v10 runs reproduces their accepted count and P95 exactly (1,080 cells).

**Results.** Matching changes the primary contrast very little.

- At 30 PRs/h, 0.005, parametric placement, FilteredCone minus NoCone survivor P95 is +43.6 min [+26.9, +60.0] (p = 0.0026) unmatched, +43.0 [+26.8, +59.3] with unfiltered inputs in both arms, and +45.3 [+28.5, +61.6] with filtered inputs in both arms. The paired effect of matching is −0.5 min [−2.7, +1.4]. 8 of 60 cells change trajectory.
- At 90 PRs/h the contrast is +34.9 [+13.4, +56.0] unmatched and +36.8 [+15.3, +57.9] matched; the matching effect is +1.9 [−1.0, +5.0].
- Across all 37 conditions the absolute matching effect on P95 is at most 2.4 min (unfiltered inputs) and 1.7 min (filtered inputs). Its interval excludes zero in 1 and 2 conditions respectively, with point effects of 1.6 min or less.
- Whether the contrast's interval excludes zero changes in one condition only (directory proxy, 0.005, 6 PRs/h: +11.6 [−0.1, +23.2] unmatched vs +12.8 [+2.4, +23.2] matched).
- Accepted-PR, FRR, CI-minutes-per-merge and throughput contrasts move by similar small amounts. At 30 PRs/h, 0.005, the CI-minutes-per-merge contrast is +3.36 [+2.12, +4.63] unmatched and +3.33 [+2.09, +4.60] matched, and throughput is −0.52 and −0.51 PRs/h (summary.json; accepted PRs in the generated tables, section 2).
- Matching mainly removes multi-PR retries that the filtered gate grants. At 30 PRs/h, 0.005, multi-PR retries per run fall from 0.40 to 0.25, while singleton retries stay at 34.3.

**Reading.** The reviewer's re-run (15 of 60 cells changed, −15.6 → −13.6 min under the old fault model) is confirmed in kind under the candidate-tree model: the gate and ranker difference is real but second order. The unstacked cone penalty is a packing effect.

---

## 3. Throughput bound (review change 7): `runs/v11_capacity_bound`

**Derivation** (`eval/v11/capacity_bound.py`). Notation: d is the mean CI duration, σ its standard deviation, K the batch-size cap, W the number of workers, and D the speculation depth.

- **Unstacked exact-tree queues** (all SSMQ variants, FIFOBatchRetry, StaticBatchBisect, BatchStop4). A pass commits only if mainline has not moved since the run started, and every commit makes other in-flight passes stale, so they are re-dispatched. Between two commits, some run must start after the earlier commit and finish. The cycle is therefore at least the shortest duration among the at most 2W − 1 runs that start in it. This gives μ ≤ 60·K/(d − σ·e₂W₋₁), where eₙ is the expected maximum of n standard normals; we call this the strict bound. The nominal form is 60·K/d, or 60·w̄/d with mean committed width w̄. W enters only through the order-statistic term.
- **Serial queue** (Bors-BatchBisect, one staging run at a time): μ ≤ 60·K/d.
- **Stacked queues** (StackedBatch-*, PRediBatch, FIFOOutcomeTree; StackedSingle-*, GitHubMQ, SpeculativeLinear, Aviator). Each committed stage consumed one run on one of at most min(W, D) concurrent stage slots, so μ ≤ 60·min(W, D)·k/d, with k = K for batch stages and k = 1 for single-PR stages. Aviator's lanes share one mainline, so its entry is an approximation.

All bounds ignore failures.

**Check against simulation.** At burst load (×100, so the queue always works from a backlog), the service rate is the number of PRs merged per hour between the first and last commit. Grids: d ∈ {6, 12, 24} min × K ∈ {1, 2, 4, 8, 16}, and W ∈ {1, 2, 4, 8, 16} × D ∈ {2, 4, 8}. All 17 policies were run (FIFOOutcomeTree only on the first grid), fault-free and under the nominal fault model at the three rates; 60 cells each.

- **Fault-free.** The bounds hold, and the stacked and serial ones are nearly tight.
  - Default shape (d = 12, K = 8, W = 8, D = 4): stacked single-PR stages reach 19.1 of 20 PRs/h (0.95), stacked batch stages 134.6 of 160 (0.84), and serial bors 39.2 of 40 (0.98).
  - Across the duration × width grid (fault-free means over 60 cells), stacked single-PR stages reach 0.95–0.96 of the nominal bound and serial bors 0.93–1.00. Stacked batch stages reach 0.91–0.95 for K ≤ 4 but only 0.71–0.72 at K = 16, because a 150-PR burst fills few 16-PR stages. Single cells exceed the serial bound by up to 10% because duration draws vary, which is why the bounds hold in expectation, not per cell.
  - For unstacked queues the nominal 60·K/d is not a strict bound. At K ≤ 2, FIFOBatchRetry exceeds it slightly (1.01–1.07), because the first of several concurrent runs finishes early. Every unstacked policy stays below the strict order-statistic bound at every grid point (at most 0.98 of it on average, at W = 1). Across all policies and grid points, the highest mean ratio to the applicable bound is 1.01 (SpeculativeLinear, W = 4, D = 8). That is within the end effect of the burst estimator, whose last commits arrive in quick succession.
- **Unstacked queues saturate well below 60·K/d, and adding workers lowers their capacity.**
  - FIFOBatchRetry reaches 30.3 of 40 PRs/h (0.76) at W = 8.
  - By W: 39.2 at W = 1, 37.1 at W = 2, 34.0 at W = 4, 30.3 at W = 8, 24.2 at W = 16. More concurrent root batches split the backlog into narrower batches, so the mean committed width falls (5.77 at W = 8), and every extra commit cuts the others' passes.
  - Against the width-adjusted bound 60·w̄/d the unstacked FIFO queue is at 1.05. The width-adjusted form explains its capacity; the full-width form does not.
  - Filtered-cone packing commits 2.21 PRs per commit (fault-free), versus 2.60 for the NoCone arm and 5.77 for FIFO, and reaches 11.9 PRs/h. This is the structural reason for the unstacked cone penalty.
- **With faults, failure handling, not the bound, sets capacity.**
  - At the default shape, with defects 0.08, flakes 0.05 and pair rate 0.005, StackedBatch-FIFO serves 4.7 PRs/h (3% of its bound), FIFOBatchRetry 8.7 (22%), StackedSingle-FIFO 8.7 (44%), and serial bors 3.3 (8%).
  - At pair rate 0.0003 these rise to 12.4, 13.3, 13.1 and 7.5.
  - Batch stages lose the most because one head failure cancels and rebuilds every stage behind it.
- **Sealed load sweep against the bound.** With 12 ± 2 min jobs, throughput at 90 PRs/h (`runs/v10_load_sweep`) is 3–44% of each policy's nominal bound: 0.03 for both stacked-batch arms, 0.21 for FIFOBatchRetry, 0.20 for SSMQ-FilteredCone, 0.43 for stacked single-PR stages, and 0.08 for bors.
  - Taking "falls behind" to mean throughput below 0.9 × the accepted-PR arrival rate, most policies fall behind from 12 PRs/h (×2). StackedBatch-FIFO and bors already fall behind at 6 PRs/h (×1); StaticBatchBisect and the outcome tree hold out until 18 PRs/h.
  - With Cargo-like jobs (34 ± 4 min), every policy falls behind at 6 PRs/h or below; bors falls behind even at 1.5 PRs/h.
  - At the traces' own rates (0.27–0.68 PRs/h) every policy keeps up under all three duration profiles.

**Reading.** The paper's statement, "at most about one batch commits per job duration, so throughput ≤ 60·w̄/d", is confirmed as the operative constraint for the unstacked family, and is sharpened in two ways. First, the full-width form 60·K/d overstates that family's capacity by about a quarter at W = 8, because concurrent batches narrow each other. Second, adding workers reduces capacity. The stacked bounds are tight without faults but irrelevant with them: under the nominal fault model, stacked batch stages have less capacity than the unstacked FIFO queue. So whether a queue keeps up is decided by failure handling, not by the architecture's structural capacity.

---

## 4. Per-PR latency export (review change 12, F-3): `runs/v11_latency_export`

**Export.** The run covers the eight policies of the five primary contrasts. Conditions are 12 ± 2 min jobs at 3 placements × 3 rates × 4 loads, plus the dense row, and Cargo-like jobs at the parametric placement, 0.005, four loads: 41 conditions × 60 cells. `latencies.jsonl.gz` (5.8 MB) holds one JSON line per cell, with each PR's arrival-to-resolution time in integer seconds and its outcome (merged / defective / persistent conflict / false rejection), aligned with the PR numbers. The verifier recomputes seven quantiles of every vector and checks them against the exact per-cell quantiles in `metrics.jsonl.gz` (within the 0.5 s rounding). It also checks those exact P95 values against the sealed v10 runs (6,240 cells). ECDFs can be drawn directly from the file.

**Results** (paired differences of per-cell quantiles, minutes, 20 blocks; the full set is in the tables).

- **At the traces' observed rates** (12-min jobs) every contrast is within 3 min at P50, P90, P95 and P99 at all three rates and placements. The largest is P99 of filtered cones minus FIFO, unstacked, parametric 0.0003: +2.7 min. This confirms the "barely changes latency" claim for the whole distribution, not just P95.
- **Cargo-like jobs at trace rate.** The stacked-batch cone gain is a tail effect: P50 −0.2 [−0.3, −0.1], P90 −31.3 [−45.2, −18.8], P95 −31.1 [−45.7, −18.3], P99 −29.7 [−45.5, −16.5]. The unstacked filtered cone costs +7.1 [+0.6, +13.8] at P95 against FIFO.
- **At 6 PRs/h (×1, near saturation), stacked batch cones trade median for tail.** At 0.005 parametric: P50 −22.9 [−31.6, −14.1], P95 +14.4 [−2.8, +31.1], P99 +54.6 [+37.5, +73.4]. The same holds under uniform placement (P50 −20.0, P99 +88.1) and at 0.0003 (P50 −6.2, P99 +5.1 [−7.5, +17.5]). A survivor-P95 summary hides this crossing.
- **Stacked single-PR cones cost tail latency above the trace rate.** P99 rises in all 30 non-dense conditions above the trace rate: by +6.2 to +28.6 min, and by +90.3 for Cargo-like jobs at 6 PRs/h (for example +20.4 [+11.9, +27.9] at 30 PRs/h, 0.005). The interval excludes zero in 28 of the 30. P50 is unchanged or slightly lower.
- **The unstacked cone penalty grows as the pair rate falls.** FilteredCone minus FIFOBatchRetry at 30 PRs/h, parametric: P95 +52.2 [+31.5, +72.0] at 0.005, rising to +150.6 [+133.9, +166.3] at 0.0003. The directory-proxy and uniform placements look the same (+146.2 and +27.3 at 0.005; +189.2 and +171.1 at 0.0003). With fewer real conflicts, separation buys nothing and only narrows batches. About 40–50% of the penalty is the overlap slow lane (FilteredCone minus NoOverlapPromotion: +27.1 of +52.2 at 0.005, +61.2 of +150.6 at 0.0003).
- **The stacked-batch cone gain beyond capacity depends on the rate.** At 30 PRs/h:
  - parametric: P95 −40.0 [−61.5, −19.2] at 0.005, −13.3 [−29.1, +1.6] at 0.0003;
  - directory proxy: −51.2 [−67.4, −34.5] at 0.005, +15.0 [+3.1, +27.4] at 0.0003;
  - uniform: −52.2 [−70.6, −33.1] at 0.005, +10.6 [−3.1, +26.1] at 0.0003.
  - At 90 PRs/h a gain remains at 0.0003 (parametric −34.6 [−53.4, −16.2], directory proxy −12.5 [−26.1, −0.4], uniform −20.0 [−32.1, −8.9]).

**Reading.** Per-PR distributions confirm the trace-rate null result and the unstacked penalty. They weaken the stacked-batch claim. At pair rates in the calibration band, the 30 PRs/h stacked-batch gain is uncertain under the parametric placement and reverses under the directory proxy. The claim survives only at 90 PRs/h or at the 0.005 setting. At 6 PRs/h the stacked-batch gain is a median gain bought with a heavier tail.

---

## 5. Executable ranker on non-authored code (review change 5): `runs/v11_bugsjs_express`

**Benchmark.** BugsJS (Gyimesi et al., ICST 2019) provides real faults mined from express's history; none were authored for this paper. The mirror `github.com/BugsJS/express` (MIT, as is express) is pinned per bug by SHA in `data/bugsjs_express/bugs.json`. For each of the 27 bugs, the base is `Bug-N-full` (the developer's fix plus the tests it added), and the fault PR is the fix reverted in `lib/`. All 27 faults touch a single `lib/` file. Licenses allow redistributing the small patches, which are stored with the MIT LICENSE. Source trees and `node_modules` are fetched at run and verify time and are not redistributed. Dependencies install with `npm ci --ignore-scripts` from lockfiles frozen at fetch time, one per base (`data/bugsjs_express/locks`), because BugsJS-era `package.json` files use ranges and wildcards.

**Port** (`eval/bugsjs_v11/ranker.py`, `tools/jsfacts.js`). The scoring formulas, weights and PR-ID tie-break are those of `src/ssmq/blame_bench.py` (`rank_ast_stack_causal` and the matched `rank_file_trivia_filtered`). Only the front end is new, built on acorn 8.15.0, pinned:

- a function counts as changed when its source text differs (compared per function name);
- Node stack frames are mapped to the innermost named function containing the frame line in the executed tree, with depth numbered outermost-first as in Python tracebacks;
- mocha tests are matched by full title;
- direct calls include member calls `x.f()` as well as bare calls, because express's API is method-based, and one-hop calls are added as in the original.

The regimes mirror `eval/quixbugs_v7.py`:

- **sibling**: fault plus a neutral `void 0;` statement in the nearest other named function of the same file;
- **same_function**: the neutral edit is in the faulty function;
- **two_faults**: a second real express fault that applies cleanly to this base and fails the suite on its own, plus a neutral edit in a third function.

Every case runs under both ID polarities, with and without the failure report.

**Suite on modern Node.** The tests date from 2013–2017 and some fail or flake on Node 26. The suite is mocha over `test/*.js`, run twice per tree. A tree fails only if a test that passed in both base runs fails in both runs on the tree.

**Denominators.**

- 16 of 27 bugs are exposed by the green suite. Nine faults fail no green test on Node 26; their target tests are among those already failing on this Node version. Two faults change no uniquely named function.
- That leaves 16 bugs × 2 polarities = 32 sibling cases, 13 bugs (26 cases) for same_function, and 12 bugs (24 cases) for two_faults.
- Three same_function cases could not be built because the neutral edit overlapped the fault's lines at both ends of the body. Four bugs had no second fault applying to their base.

**Results** (top-1 = the top-ranked PR is a fault; "both polarities" = correct with the IDs either way, i.e. not decided by the tie-break):

| regime | cases | AST top-1 | file top-1 | AST / file correct in both polarities (bugs) | discordant AST:file | sign p |
|---|---|---|---|---|---|---|
| sibling, with failure report | 32 (16 bugs) | 23/32 | 16/32 | 8 / 0 of 16 | 8:1 | 0.039 |
| same_function, with report | 26 (13 bugs) | 14/26 | 13/26 | 1 / 0 of 13 | 1:0 | 1.0 |
| two_faults, with report | 24 (12 bugs) | 20/24 | 14/24 | 9 / 2 of 12 | 7:1 | 0.070 |
| any regime, no report | 82 | 41/82 | 41/82 | 0 / 0 | 0:0 | 1.0 |

The file-level ranker's top two are tied in all 32 sibling cases, and its 16/32 is the lexicographic tie-break, exactly as the reviewer found for the authored fixture (P9-b). The function-level port breaks the tie in 18 of 32 sibling cases. It is right under both polarities for 8 of 16 bugs. It is wrong under both for 1 (Bug-14, where the neutral edit lands in a function that the failing test reaches more strongly than the faulty one). The remaining 7 bugs are ties, because the failure's stack and the failing test's calls never reach the faulty function. Removing the AST top-1 makes the remaining batch pass in 23/32 sibling cases. No complement passes in the two-fault regime, since a second fault always remains. Without a failure report every ranking is a tie, as designed.

**Reading.** This confirms on real, non-authored JavaScript faults the paper's claim that function-level ranking beats file-level ranking only when competing edits share a file. The sibling advantage is 8 discordant bugs to 1 (sign p = 0.039 over cases), where the QuixBugs result rested on authored distractors and a tie-break. It also bounds the claim: in 7 of 16 sibling bugs the function-level signal is absent, and in one it points the wrong way. The sample is one project, single-file faults, mechanically inserted neutral distractors, and 16 exposed bugs. Go was not attempted. The port shares only the scoring with the Python ranker; the front end is new code.

---

## 6. Replication ergonomics (review change 12)

- **Clean shell and `python3 -I`.** `eval/verify_submission.py` now puts the repository and `eval/` on `sys.path` before its import of `export_v8_displays`, which failed under `-I` (the reviewer's P10-b). All new harnesses set their own paths.
- **Verifier entries.** `eval/verify_submission.py --verify-only` runs the four simulation harnesses with `--verify-only`, the BugsJS harness with `--verify-only`, and the new unit tests. Each check covers manifest fields, input and output hashes, the full cell grid, byte-identical summary regeneration, and the cross-run cells (the latency vectors also against their exact quantiles).
- **Full re-simulation (opt-in).** `--full-resimulation` adds `--resimulate` to the four simulation harnesses: every cell is re-run and compared byte for byte, about 6 CPU-hours in total, mostly the capacity grid and the TypeScript cells of the predictor sweep. Each harness also accepts `--verify-only --resimulate` on its own.
- **BugsJS re-execution.** `python3 eval/bugsjs_v11/harness.py --verify-only --reexecute` re-fetches and re-executes; it needs network, git, Node and npm, and should be compared under the Node version recorded in the manifest.
- **Costs** are listed in the README.
- **Compressed outputs.** Large row sets are stored as `metrics.jsonl.gz`. The manifest's `artifact_sha256` hashes the decompressed bytes, so verification does not depend on the zlib build.

---

## 7. What these results do to the current paper's claims

| Claim in the current manuscript | Evidence here | Verdict |
|---|---|---|
| At the traces' observed rates every policy keeps up and separation barely changes latency (12-min jobs) | Capacity check: all policies keep up at trace rates under every duration profile. Latency export: every contrast within 3 min at P50–P99 at all three pair rates | **Confirmed**, now for the whole latency distribution and the calibration-band rates |
| Beyond capacity, cone packing slows the unstacked queue; the slow lane explains about half | Larger at lower rates (+52 → +151 min P95 at 30 PRs/h, parametric); slow lane 41–52% of it; matched arms change the cone-off contrast by ≤ 2.4 min; capacity grid shows the mechanism (committed width 2.21 vs 5.77) | **Confirmed and strengthened** |
| The filtered vs cone-off arms also differ in gate/ranker inputs | Matched re-run: P95 effect −0.5 [−2.7, +1.4] min at 30 PRs/h; at most 2.4 min in 37 conditions | **Resolved**: the difference is second order and the wording can be dropped |
| In a stacked batch queue filtered cones lower P95 and CI cost beyond capacity, independent of placement | Holds at 0.005 and at 90 PRs/h. At 0.0003 and 30 PRs/h: parametric −13.3 [−29.1, +1.6], directory proxy +15.0 [+3.1, +27.4], uniform +10.6 [−3.1, +26.1]. At 6 PRs/h a median gain comes with a heavier P99 | **Weakened**: depends on the pair rate. The calibration-band rates remove or reverse it at 30 PRs/h |
| With Cargo-like jobs the stacked-batch gain appears at trace rates | P90–P99 −30 min with P50 unchanged | **Confirmed** (a tail effect) |
| Stacked single-PR stages do not gain from cones | No median gain; P99 higher in all 30 non-dense conditions above the trace rate (+6.2 to +28.6 min; +90.3 for Cargo-like jobs at 6 PRs/h) | **Confirmed, with a new cost** (tail) |
| Capacity bound 60·w̄/d for the unstacked family | Holds; the full-width 60·K/d overstates it by about a quarter; more workers lower capacity; stacked bounds near-tight without faults | **Confirmed and refined** |
| Capacities "differ sharply" by family | Fault-free the stacked families have 4–5× the unstacked capacity. Under nominal faults stacked batch stages serve 4.7 PRs/h vs 8.7 for unstacked FIFO | **Qualified**: capacity under faults is set by failure handling |
| Longer co-change history strengthens the stacked-batch effect | W 200 → 750: sealed-filter stacked P95 −201.5 → −222.9 min (directory proxy, 0.005, 30 PRs/h); recall 0.71 → 0.76 but lift 3.1 → 2.6, and the change follows overlap share 0.229 → 0.297 | **Confirmed descriptively, reinterpreted**: history widens cones, and the effect follows width, not predictive quality |
| Filtered co-change cones do not reliably help the unstacked queue (single filter setting) | 22 predictors × 24 blocks: none beats FIFO; penalty monotone in overlap share | **Confirmed over the whole grid** |
| Stacked-batch cones help because they keep likely-interfering PRs apart | Gain ρ = −0.85 to −1.00 with overlap share in 22 of 24 blocks; as large or larger under uniform truth, where no predictor beats chance (lift 0.89–1.16); at 0.0003 narrow predictors hurt | **Overturned as a mechanism**: cones act as a batch-width limiter; separating predicted pairs adds nothing detectable |
| Function-level ranking improves on file-level ranking only when competing edits share a file | BugsJS express, real JS faults: sibling 23/32 vs 16/32, 8:1 discordant, p = 0.039; same_function 14/26 vs 13/26; no-report all ties | **Confirmed** on non-authored code; 7 of 16 sibling bugs give no signal and 1 misleads |

## 8. Infeasible, deferred, or still open

- **Go benchmark.** Not attempted. The Go toolchain is not installed here, and an established executable Go fault benchmark with per-fault test isolation was not available within scope. JavaScript (BugsJS) was feasible and is reported. No TypeScript benchmark was added.
- **BugsJS coverage.** One project (express). The other BugsJS projects need services (redis), browsers (karma) or heavier toolchains (eslint, hexo, pencilblue, shields). Nine express faults are not exposed on Node 26 because their target tests already fail there; running under a period Node version (≤ 8) would recover them, but that runtime is not available here.
- **Calibrated pair rate.** The 0.001 and 0.0003 points come from the exploratory calibration, which is not sealed. When the parallel calibration task fixes a rate, rerun any harness with `--rates <p> --run-id <id>`.
- **Python 3.11 byte identity.** Not tested here (only Python 3.9.6 is installed). The new code avoids `statistics.pstdev`/`stdev`, uses `math.fsum`-based means and `random.Random.choices`/`gauss` as in the sealed engine, and hashes decompressed bytes for gzip outputs. Running `--verify-only` under 3.11 would settle it.
- **Root-width metric.** The engine's `mean_root_batch_size` still counts re-dispatches (P7-c). The capacity run reports distinct committed batches (`mean_commit_width`) from the commit log instead; the engine is unchanged.
- **Pre-existing verifier failure.** `scripts/gen_ai_disclosure.py --check` already failed on the base commit (`5bd703a`): the calibration study added an `AI_USAGE.md` row without regenerating `paper/sections/ai_disclosure.tex`. This task adds another row. Regenerating the disclosure belongs to the manuscript integration step, because `paper/` was out of scope here.

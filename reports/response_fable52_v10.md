# Response to the blind review of the v9 submission (reports/review_fable52_blind_v9.md)

Reviewer score 2/5, confidence 4. Each finding was checked against the code and the sealed data before we decided. "Section" refers to the revised manuscript (`paper/`), whose title is now *When Does Separating Likely-Interfering Changes Help a Merge Queue? A Load-Aware Simulation Study with Native Queue Observations*.

Evidence used in this revision (all sealed, manifests with run_id, timestamp_utc, git_commit, harness_sha256, dataset_sha256, command, seeds, artifact_sha256):

- `runs/v10_tree_controlled`: candidate-tree faults (verdict depends only on the full tree), sparse pair rate 0.005, dense 0.18 kept as stress, stacked batch/single variants with and without cones, slow-lane ablation. 5,100 cells.
- `runs/v10_load_sweep` (**new in this revision**, `eval/load_sweep/`): offered load from each trace's observed merge rate to 90 PRs/h, three CI-duration profiles (synthetic 12±2 min; TypeScript-like and Cargo-like moments read from `runs/queue30`), throughput, makespan, drain time, P50/P95. 24,480 cells. Its 30 and 90 PRs/h synthetic cells reproduce the `v10_tree_controlled` nominal and saturated cells exactly (2,040 checked by the verifier).
- `runs/v10_warmup_expansion`: 1,000-PR cohorts, fixed 250-PR suffix, warm-up W ∈ {50, 200, 500, 750}.
- `runs/queue30`: 30-day time-sampled native merge-queue audit of TypeScript and Cargo.
- Executable runs `runs/v7_exp0`, `v7_exp10`, `v7_exp11`, `v7_exp12` (unchanged), re-analysed per stream.

All paper numbers, tables and figures now come from `eval/export_v10_displays.py` (plus `paper/generated/v7.tex` for trace and executable totals); `python3 eval/verify_submission.py --verify-only` regenerates and byte-compares them.

## Summary of decisions

| | Accept | Partially accept | Decline |
|---|---|---|---|
| Page findings (35) | 29 | 6 | 0 |
| Requested changes (12) | 6 | 6 | 0 |

Main points not fully addressed: (i) we did not test whether merge-group runs can be attributed to PRs through queue-branch names and commit parents (that needs a new API collection); we withdrew the claim instead. (ii) No new non-authored benchmark in Go or TypeScript for the ranker. (iii) No sweep of the cone-filter threshold and support. (iv) No per-PR latency export and no default full re-simulation in the verifier. (v) Root width is still counted per dispatch (re-dispatches included); we now say so. (vi) The sparse rate is 36× below the old one, not the two orders of magnitude requested.

## Page-by-page findings

**P1-a (abstract, discordant heads) — Accept.** Verified: `eval/queue_events_v8/episode_align.py:214-239` compares the PR head with the synthetic merge-group SHA and hard-codes `attribution_eligible: False` and `attribution_eligible_run_count: 0`. The count is a tautology. Removed from the abstract, tables and conclusion. Section II-B now says only that branch names associate runs with PRs and that logs do not identify which change caused a failure; the audit is used for rates, removal reasons and durations.

**P1-b (abstract, "saves 8 tests") — Accept.** Reproduced with the reviewer's `a7.py`: FIFO AST−file per-stream differences −4, −2, −2 and 17 zeros, sign p = 0.25. Removed from the abstract; Section V-D and Fig. 5 report all per-stream paired differences with sign tests (macros `GitFifoAstFile*`).

**P1-c (title and naming) — Accept.** The policy is unstacked and its predictor is path-based. New title (above); the prose calls the policy the "cone-disjoint queue" and notes that artifact identifiers start with `SSMQ` (Section III).

**P1-d (version jargon, number-dense abstract) — Accept.** No "v7/v8/v9", "schema", "sealed", "frozen" or "errata ledger" in the manuscript (checked by grep). The abstract carries six results.

**P2-a (Table I overlap column, Gini) — Accept.** Table I now lists PRs, unique files, files/PR, observed merge rate and Disj.-4, all defined in the caption; the constant overlap column and Gini are gone.

**P2-b (discordant heads table row; attribution routes) — Accept.** See P1-a. We also confirmed the Cargo count was workflow runs. The suggested recovery of enqueue-time heads is discussed under requested change 3.

**P2-c ("pre-registered", PR-number sampling) — Accept.** Verified: `sample_spec.json` has `frozen_at_utc` 22:15Z after `raw_records.json` `collected_at_utc` 14:15Z. The 8-day PR-number-interval audit is withdrawn from the paper and replaced by `runs/queue30`, which samples by time (every PR open at collection or closed after the window start, every in-window `merge_group` run). "Pre-registered" no longer appears in the paper. Note: the docstrings of the sealed `eval/queue30/analyze.py` and `eval/warmup_expansion/harness.py` still say "preregistered"; they are hashed inputs of sealed runs and were not edited, and the paper does not make that claim.

**P2-d ("unissued" NOT_FOUND IDs) — Accept.** Moot: the 8-day audit and its NOT_FOUND counts are no longer in the paper.

**P2-e (small sample, burstiness, infrastructure failure) — Partially accept.** The audit now covers 30 days (TypeScript 216 admissions, Cargo 120) and is used only descriptively (Table II, Fig. 1 ECDFs with n). It remains two repositories; Section VII says so. We no longer interpret individual failed runs.

**P3-a (50-PR warm-up) — Accept.** Section IV-C and Fig. 4 use `runs/v10_warmup_expansion`: cones from 50 to 750 preceding PRs over a fixed 250-PR suffix. Recall of injected pairs rises from 40–84% to 64–96%; the stacked-batch P95 gain grows from −128.3 to −222.9 min while accepted PRs fall by 1.0 to 1.7 and clean FRR rises by 0.49 to 0.81 pp.

**P3-b (post hoc filter threshold, bundled changes) — Partially accept.** Section III-A now states that the 20-file cut-off and support 1 were chosen after unfiltered cones were found to cover most pairs and are not swept; Section VII repeats this. We did not run a threshold/support sweep (not approved in this round).

**P3-c (Beta-Binomial gate nearly inert) — Accept.** Checked analytically from the priors: after a second failure a singleton's transient posterior reaches 0.25 only if q̂ < 0.015; a multi-PR batch qualifies on first failure only if q̂(B) ≤ 0.048. Section III-B describes the gate as close to "retry a low-risk singleton, usually once" and no longer presents it as a contribution.

**P4-a (ranker scope) — Accept.** Section III-B and VII state that simulations use fixed hit probabilities (0.85/0.95) and that the executable ranker covers synchronous Python and one-hop bare calls, while traces are Go and TypeScript.

**P5-a (Proposition 1 premise violated; partition-dependent outcomes) — Accept.** Verified with `eval/tree_faults/partition_audit.py`: under the old `GroundTruth`, a pair fails when co-batched and passes when split. All simulation results now use the candidate-tree oracle (`eval/tree_faults/engine.py:TreeTruth`), unit-tested in `tests/test_tree_faults.py` for every role assignment. Propositions are removed (the uncommitted edit that removed them was kept); Section IV-A explains why the batch-membership model makes "zero escapes" true by construction and why we do not use it.

**P5-b (13% pair-conflict density) — Partially accept.** The primary rate is now 0.005 (36× lower); 0.18 is reported only as an artificial stress row in Fig. 3. Two predictor-independent placements (directory proxy, uniform pairs) are kept. We found no published rate of pairwise test conflicts among merged PRs to calibrate against (Section VI says so) and did not sweep further down.

**P5-c (permanent overload) — Accept.** Verified: at 30 PRs/h all policies merge 3.3–10.8 PRs/h, the queue drains for hours after the last arrival, and P95 tracks backlog. The new `runs/v10_load_sweep` covers the trace rates (0.27, 0.47, 0.68 PRs/h, now disclosed in Table I) and 1.5–90 PRs/h with throughput and makespan (Fig. 2, Table III). At trace rates every policy keeps up and cone separation moves P95 by at most 0.5 min with 12-minute jobs. Section V-A states that contrasts at 30/90 PRs/h describe how fast a burst is cleared.

**P5-d (priors not independent of injected rates) — Accept.** Section IV-A now says the priors are fixed but close to the injected rates (flake mean 0.05 = injected 0.05; defect 0.10 vs 0.08).

**P5-e (circular "plausible" regime) — Accept.** The two predictor-independent placements appear in every contrast of Fig. 3, and the text notes the circularity. The warm-up sweep uses the directory-proxy placement.

**P5-f (Propositions 2–3) — Accept.** Removed. The FIFO dispatch bound and fixed-base recovery remark were dropped from the paper.

**P6-a (unit of inference) — Partially accept.** Section IV-D states that the 20 seed means are the unit, describes the bootstrap and sign test, and notes the absence of multiplicity correction and that inference is conditional on three traces. Fig. 3 shows per-repository means for every contrast. We did not add 60-block sign tests.

**P6-b (FilteredCone and NoCone arms differ in gate/ranker inputs) — Accept.** Section V-B and VII now say that this contrast changes more than packing. The primary unstacked comparisons are against the FIFO baseline (described in Section III-C as differing in cones, risk lanes and ranker) and the slow-lane ablation, which changes a single rule and uses identical inputs.

**P6-c (unstacked architecture makes the negative result structural) — Accept.** Section IV-B gives the bound 60·w̄/d (40 PRs/h at full width); Section V-A compares it with measured width and throughput. Stacked batch and single-PR variants with cones were added (Section III-C) and give a different answer: cones help stacked batch stages beyond capacity, not stacked single-PR stages.

**P7-a (Table IV P95 with different denominators) — Accept.** Table III reports accepted PRs and FRR next to P95 at three loads, plus throughput and CI/merge; Fig. 2 shows throughput against offered load; the text notes accepted counts range 97.2–110.6 at 30 PRs/h.

**P7-b (recall sweep precision) — Accept.** The fixed-budget recall sweep under the old fault model is removed. Predictor recall and overlap share are now reported against the predictor-independent directory-proxy truth across warm-up horizons (Section V-C).

**P7-c (root width counts re-dispatches) — Partially accept.** Verified in `simulator.py` (stale re-dispatch keeps `is_root`). Section V-A now labels the width "re-dispatches included". Recomputing over distinct batches would require changing hashed engine code; not done.

**P7-d (duplicated tables) — Accept.** Old Tables II–VI (8-day audit, filtered-cone contrast, comparators, recall, sensitivity) are removed; Fig. 3 replaces the contrast tables without duplication.

**P8-a ("zero escapes" across 2,880 records) — Accept.** Removed. Under the candidate-tree model every run asserts a fault-free final main branch; this is stated as an invariant check (Section IV-A), not as a result.

**P8-b (BatchStop4 claim) — Accept.** Section V-B now only says that this adaptation, which expands small failing batches into singletons without retry, rejects the most clean PRs, and Section III-C says comparators model rules, not products.

**P8-c (duration variance not tested) — Accept.** The load sweep adds TypeScript-like (19.8 ± 6.8 min) and Cargo-like (34.0 ± 4.3 min) profiles, moments read programmatically from `runs/queue30`. Fig. 2(c) shows Cargo-like P95; Section V-B reports that with Cargo-like jobs the stacked-batch cone gain appears even at trace rates (−31.1 min, [−45.7, −18.3]). Section VII notes the Gaussian shape does not reproduce TypeScript's tail.

**P9-a (Table VII totals from 3 of 20 streams) — Accept.** Fig. 5 shows all per-stream differences with counts and sign tests; the text reports AST−file as small and uncertain (p = 0.25) and the rankers-vs-bisection gap (p = 0.004 and < 0.001).

**P9-b (file ranker 50% is a tie-break) — Accept.** Verified: in all 22 co-file sibling batches the file ranker's top two are tied and it picks the lexicographically smaller ID (exporter macro `SibFileLexFirst` = 22); it is right in the 11 batches where counterbalancing put the culprit first. Section V-D says so and calls these mechanism checks, not accuracy estimates; QuixBugs is described the same way.

**P9-c (6/6 stale pairs guaranteed) — Accept.** Section V-D: "because the pairs were written to be incompatible, this demonstrates the protocol rather than measuring a rate."

**P9-d (missing co-change and conflict literature; unverifiable references) — Accept.** Added Gall et al. 1998, Zimmermann et al. 2005, Brun et al. 2011, Kasi and Sarma 2013, each verified by DOI against Crossref. `reports/citation_report.md` re-checks all 55 entries live (49 DOI-verified, 6 documentation URLs), including the six the reviewer could not check offline. Section VI states that this literature gives no calibrated pairwise test-conflict rate.

**P10-a (conclusion scope) — Accept.** The conclusion names the conditions (candidate-tree simulator, synthetic sparse faults, three traces, load dependence, 12-minute default jobs) and ends with what field data would be needed.

**P10-b (artifact) — Partially accept.** The verifier now sets its own import path (it already did for subprocesses) and passes from a clean extraction; the README documents rerun costs; the bilingual erratum is no longer shipped (the anonymous package omits the superseded 8-day audit, legacy runs and their displays; the repository keeps them verifiable). Full re-simulation is still opt-in and per-PR latencies are not exported.

## Requested changes

1. **Fix or justify the fault model — Accept.** Candidate-tree oracle for all simulation results; safety/zero-escape claims dropped; rate lowered to 0.005 with 0.18 as stress (Sections IV-A, V-B; Fig. 3).
2. **Evaluate below capacity — Accept.** New `runs/v10_load_sweep`; trace rates disclosed; throughput and makespan reported; 30/90 PRs/h described as overload, not as two independent "loads" (Fig. 2, Table III, Section V-A).
3. **Withdraw the discordant-heads claim or test attribution — Partially accept.** Withdrawn everywhere. We did not run the suggested recovery of enqueue-time heads from merged heads, queue branch names and merge-group parents; it needs a new API collection that was not part of this round. Section II-B notes that branch names identify the tail PR and base.
4. **Correct the audit's scope — Accept.** Time-sampled 30-day audit replaces the 8-day PR-number audit; "pre-registered" and "unissued" removed.
5. **Restate the executable results — Partially accept.** Per-stream differences and sign tests (Fig. 5); 50% and 6/12 described as tie-break outcomes; "saves 8 tests" removed from the abstract. No new non-authored Go/TypeScript benchmark was added; Section VII states the language gap.
6. **State the unit of inference — Partially accept.** Stated (Section IV-D), per-repository means shown for every contrast (Fig. 3), no-shift language for uncertain contrasts. Block-level (n = 60) tests not added.
7. **Justify the unstacked family / add stacked cone variant / analytic bound — Accept.** Stacked batch and single-PR cone variants evaluated; capacity bound given (Sections III-C, IV-B, V-A–B).
8. **Strengthen the predictor — Partially accept.** History extended to 750 PRs and recall reported against the predictor-independent directory-proxy truth (Section V-C, Fig. 4). Threshold and support not swept.
9. **Align the primary contrast — Partially accept.** The difference in gate/ranker inputs between the filtered and cone-off arms is described (Sections V-B, VII); the slow-lane ablation provides a single-rule contrast with identical inputs. The arms themselves were not re-run with matched inputs.
10. **Rewrite for readers — Accept.** Jargon removed; columns defined (Tables I–III); abstract reduced; Tables III, V, VI, VII of the reviewed version replaced by Figs. 2–5.
11. **Scope the conclusion and retitle — Accept.** See P1-c and P10-a.
12. **Artifact — Partially accept.** See P10-b.

## Figures added and tables removed

Added (all generated by `eval/export_v10_displays.py`, checked byte for byte by the verifier):

- Fig. 1 `v10_ecdf`: ECDFs of successful `merge_group` CI durations (n = 207 TypeScript, 99 Cargo) against the simulator's 12 ± 2 min band (review F-6).
- Fig. 2 `v10_load`: throughput and P95 against offered load with 95% seed-block intervals, y = x reference and trace-rate markers; Cargo-like duration panel (review F-3).
- Fig. 3 `v10_forest`: forest plot of four paired contrasts × seven conditions for ΔP95, Δaccepted PRs and ΔCI/merge, with per-repository marks (review F-1).
- Fig. 4 `v10_warmup`: warm-up horizon trend with pooled intervals and per-repository lines.
- Fig. 5 `v10_git`: per-stream paired differences with counts and sign tests (review F-7).

Removed from the manuscript: the 8-day observation table, the filtered-vs-no-cone contrast table, the 12-policy comparator table under the batch-membership fault model, the recall/per-repository table, the CI-duration/persistence sensitivity table, the Git factorial totals table, the attribution accuracy table, and the architecture diagram. New compact tables: traces (I), 30-day audit (II), policy profiles with denominators (III).

## Verification

- `python3 eval/verify_submission.py --verify-only`: passes (all sealed runs, regenerated summaries, display stale checks, manuscript lineage check, AI disclosure check).
- `python3 -m pytest -q tests`: 48 passed.
- `latexmk -pdf main.tex` in `paper/`: 0 undefined references or citations, 0 overfull boxes; 9 pages (body ends on page 8; budget 10 + references).
- `python3 scripts/build_review_zip.py --output ../ssmq-review.zip`: builds, scans for identity strings and local paths (including inside `.gz` data), and re-runs the verifier inside a fresh extraction.

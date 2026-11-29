<!-- Archived verbatim. Reviewer: claudeAgent/claude-fable-5-2 (effort high), independent double-blind; inputs: ssmq-paper.pdf sha256 093ec28e…, ssmq-review.zip sha256 20c18ed6…; archived 2026-11-28 -->
# Review: "Semantic Speculative Merge Queues: When to Separate Changes and When to Retest"

Double-blind review for an IEEE software-engineering research track (ICSE/ASE/ICST standard).
Inputs: the 12-page manuscript (`input/paper.pdf`) and the anonymous replication package (`input/artifact.zip`, 150 files).

## 1. Summary of claims and contributions

The paper studies SSMQ, an unstacked merge-queue policy that commits a batch only if it passed CI on exactly the current mainline ("exact-tree"). It combines co-change/directory "impact cones" for disjoint batch packing, a Beta-Binomial retry gate, and a one-step traceback/AST culprit ranker. The contributions are mostly negative results:

1. **Trace characterisation.** 600 merged PRs from Kubernetes, TypeScript and Next.js (Table I).
2. **Observational audit.** Eight days of native GitHub Merge Queue events for TypeScript and Cargo: 83 PRs, 100 admissions, 17 evictions, and "45/45 and 114/114 discordant heads" said to preclude PR-causal attribution (Table II).
3. **Primary simulation contrast.** Unfiltered cones slow survivor P95 latency by 105 min and raise the clean false-rejection rate (FRR). Filtered cones recover most of that, but give no reliable gain over disabling cones (Table III; sensitivity in Table VI).
4. **Comparators.** Twelve policies, including adaptations of BatchStop4, bors-ng, GitHub MQ, PRediBatch and Aviator, with a warning that cross-family numbers are not causal (Table IV).
5. **Executable experiments.** On an authored Python fixture and six QuixBugs faults, AST ranking beats a file ranker only for co-file sibling edits, "saving 8 tests" under FIFO packing (Tables VII–VIII).

## 2. Scores

**Overall: 2 (reject).**
The engineering discipline is unusually good: the package verifies offline, and the cells I re-ran reproduce the sealed numbers exactly. The scientific content does not support the claims at research-track level, for four reasons I confirmed in the code and data. First, the simulator's fault model makes 13% of all PR pairs "conflict" and lets a test outcome depend on how a tree is partitioned into batch and base, so the "exact-tree safety" and "zero escapes" claims are definitional. Second, every policy runs in permanent overload at 40–320 times the real merge rate of the traced repositories, so "nominal" and "saturated" are one experiment and survivor P95 is a drain-time proxy. Third, the headline observational finding (100% discordant heads, zero attribution-eligible runs) is a tautology whose zero is a constant in the code. Fourth, the positive executable results rest on 3 of 20 streams (sign p = 0.25) and on a tie-break artefact. What remains is that narrowing batches hurts a queue whose throughput is proportional to batch width, which follows from the architecture without simulation. The presentation is also dense and written in internal version jargon.

**Confidence: 4 (high).**
I read the simulator, the v8 engine, the statistics and export code, and the audit pipeline. I ran the offline verifier (all five stages pass) and the unit tests (35 + 16 pass). I recomputed the headline numbers from sealed metrics and ran about 420 simulations with small probes. I could not check the raw GitHub records or the bibliography against live sources, because the review was offline. I am not a specialist in GitHub Merge Queue internals, so one remark in finding P2-b is marked as my understanding.

## 3. Key findings, page by page

Scripts for every check are in `work/scripts/` (`a1.py`–`a7.py`, `run_verify.py`, `run_tests.py`). All were run with `python3 -I -B`, offline, against `work/artifact/`.

### Page 1 (abstract, introduction)

**P1-a. Abstract: "all 45/45 TypeScript and 114/114 Cargo merge_group runs exhibit discordant ... heads, precluding PR-causal regression attribution". Major.**
This is a tautology, not a finding (details under P2-b). It should not appear as an empirical result in the abstract.

**P1-b. Abstract: "AST ranking saves 8 tests over matched file ranking under FIFO packing (228 vs. 236)". Major.**
The total comes from 3 of 20 paired streams; the other 17 are ties (details under P9-a). No uncertainty is reported.

**P1-c. Title and naming. Minor.**
SSMQ is described as "an unstacked exact-tree policy" whose predictor uses file paths, co-change and directories. It is neither speculative (no stacked candidate states) nor semantic. The title promises something the system is not.

**P1-d. Abstract and whole paper: internal version jargon. Minor (presentation).**
"v7", "v8", "v9", "schema 8.2", "sealed", "frozen", "errata ledger" appear throughout. "Our v7 exact-tree study established..." (p. 6) reads as a reference to an earlier manuscript rather than to an experiment in this one. The abstract packs more than 25 numbers into one paragraph.

### Page 2 (Section II, Tables I–II)

**P2-a. Table I, column "FIFO-8 Overlap" and "Gini". Minor.**
The overlap column is 100.0% for all three repositories, so it carries no information. "Gini" is never defined in the text (the code computes a file-hotspot Gini, `eval/analyze_traces.py:31`).

**P2-b. Section II-B third point and Table II row "Discordant heads (eligible runs)". Major.**
The count compares a PR head SHA with the SHA of the synthetic merge-group commit. These can never be equal, on any repository.
- `eval/queue_events_v8/episode_align.py:214-239`, `align_merge_group_runs`: `head_match_fetch = head_at_fetch == mg_sha` (line 214), then `"attribution_eligible": False` (224) and `"attribution_eligible_run_count": 0` (235) are literal constants. The function's own note (239) says "Discordant fetch heads are expected for merge_group runs."
- The Cargo figure of 114 counts workflow runs, not merge groups: the raw data hold 57 distinct tested SHAs with exactly two runs each (`a5.py`).
- The stronger claim that public logs "do not support" attribution is not established. The queue branch name already encodes PR number and base SHA (the artifact parses both), and the parents and tree of the tested commit are retrievable from the commits API. As I understand GitHub's behaviour, a merged PR's head cannot change after merge, so for the 83 merged episodes the fetch-time head is the merged head. The authors should test these routes before declaring attribution impossible.

**P2-c. Section II-B: "Every integer PR number in both pre-registered intervals". Major.**
There is no evidence of pre-registration, and the interval design undercounts.
- `eval/queue_events_v8/sample_spec.json` says `"frozen_at_utc": "2026-11-27T22:15:00Z"`, while `data/queue_events_v8/raw_records.json` says `"collected_at_utc": "2026-11-27T14:15:00"` and embeds that spec's hash. The historical-CI spec shows the same pattern (frozen 18:05Z, collected 14:05Z). On either reading the intervals were fixed on collection day, ten days after the window closed.
- Sampling by PR number misses older PRs enqueued inside the window. TypeScript has 53 in-window merge_group runs; 8 (15%) are excluded, on PRs #64085–#65047. One of them is a failure (PR #64396, failure then success), so the window contains 2 failed TypeScript merge-group runs, not 1 (`a6.py`).
- Table II's "83 distinct PRs / 100 admissions / 1 TS eviction" are therefore lower bounds for the eight days, not a census. The text mentions the 8 runs but not their effect on the eviction count.

**P2-d. Section II-B: "unissued NOT_FOUND IDs (164 TS, 71 Cargo)". Minor.**
GitHub issues and PRs share one number sequence, so most of these IDs are almost certainly issues, not unissued numbers. 38% of a contiguous range being "unissued" is not plausible.

**P2-e. Table II and Section II-B: sample size and independence. Minor.**
All descriptive numbers reproduce from raw data: sojourn P50/P95 of 17.1/21.3 and 34.2/39.2 min, 16 Cargo evictions, run durations of 16.0/16.1/18.8 min. But the sample is eight days of two repositories, and TypeScript admissions are bursty (17 on 13 Nov, 14 on 17 Nov, at most 5 on other days). The single failed TypeScript run fails `package-feed-proxy`, which looks like infrastructure rather than integration. The audit informs the simulator only through the 12/16/20 min job-duration sweep.

### Page 3 (Section III-A to III-D, Algorithm 1)

**P3-a. Section III-A: warm-up graph from "earliest 25%" of PRs. Major.**
The co-change predictor is learned from 50 PRs per repository. In the sealed traces that prefix spans 2.8 days (Kubernetes), 6.5 days (TypeScript) and 1.8 days (Next.js). Co-change mining normally uses thousands of commits. Conclusions about "historical co-change cone exclusion" (p. 10) are conclusions about a 50-PR predictor.

**P3-b. Section III-A: SSMQ-FilteredCone threshold. Minor.**
The 20-file cut-off and `min_support = 1` (`eval/baselines_v8/engine.py:74,93`) were introduced after the unfiltered result was known, and are not swept. The variant also bundles two changes, dropping large warm-up PRs (only 6, 5 and 2 of the 50 exceed 20 files) and dropping directory cliques, without separating them. One post hoc setting cannot support "filtering does not help".

**P3-c. Section III-C, Eq. (3)–(4): the Beta-Binomial gate. Minor.**
With Beta(1,19) and prior 0.10, the gate reduces to "retry a low-risk singleton once". A second failure gives a transient probability of about 0.04, below the 0.25 threshold. Multi-PR batches need batch risk of at most 0.048 to be retried. Re-running the sealed nominal cells, multi-PR batches are granted 1.5 retries per run against 38 singleton retries (`a3.py`). The "two-regime" gate and its posterior updating are nearly inert.

### Page 4 (Figure 1, Algorithms 2–3)

**P4-a. Algorithm 3 and Section III-D: ranker scope. Minor.**
The ranker covers synchronous bare-name Python functions and one-hop bare calls. The traces are Go and TypeScript. The paper says so on p. 10; the consequence is that Algorithm 3 is evaluated only on authored fixtures and enters the simulation as fixed hit probabilities (0.85/0.95).

### Page 5 (Propositions, Section IV-A, IV-B)

**P5-a. Proposition 1: "deterministic evaluation of any tested tree ... zero oracle assumptions". Major.**
The simulator violates the proposition's premise. A test outcome depends on how the tree is split between `job.members` and mainline.
- `src/ssmq/simulator.py:85-93`: `culprits()` flags a conflicting pair only when both PRs are in `members`. Only "persistent" pairs (3%) are checked against mainline.
- `src/ssmq/simulator.py:951`: escapes are counted with the same function, so a pair that fails when co-batched passes when landed in two batches.
- Re-running 60 sealed cells (results match sealed P95 and merged counts exactly), SSMQ-NoCone ends with a mean of 687 conflicting pairs co-existing on mainline. Every merged PR is in at least one such pair, and reported escapes are 0 (`a2.py`). The other three policies I probed give 661–699.
- The paper raises this property on p. 6 and p. 9 only as a cross-family confound. It also undermines the within-family contrast: separating two "conflicting" PRs makes the conflict vanish for free. That bias favours cones, so the negative result survives it, but the safety claims do not.

**P5-b. Section IV-A: fault model, "pairwise conflicts (sampling rate 0.18 ...)". Major.**
The rate applies to every cone-overlapping pair, which produces an implausible conflict density.
- From sealed metrics: 1,474 conflict pairs per 150-PR stream on average, which is 13.2% of all 11,175 pairs, or 16–25 conflict partners per PR. The uniform-null regime has 18.0%; the directory proxy 2.5% (`a1.py`).
- Consequence: under SSMQ-NoCone at nominal load, 44 of 150 PRs are rejected (12.1 defective, 26.5 persistent-conflict, 5.5 false). At 25% persistence only 53 of 150 are accepted (Table VI).
- All 150 PRs in each window were in fact merged upstream, so the model rejects about 30% of a stream that is known to be mergeable. The paper cites no empirical conflict frequency to justify the rate.
- Batching is nearly useless at this density: Bors-BatchBisect root batches (mean width 7.5) fail 95% of the time. This drives Table IV more than any policy design does.

**P5-c. Section IV-A: "nominal (5x, 30 PRs/hr, below singleton capacity of 40 PRs/hr ...)". Major.**
No policy operates below capacity, and the two loads are not independent evidence.
- Sealed throughput for SSMQ-NoCone is 6.87 merged PRs/hr at nominal and 6.98 at saturated. Simulated duration is 15.5 h and 15.2 h, against arrival spans of 5 h and 1.7 h. Runner utilisation is 0.95 and 63.5% of runs are wasted.
- For all 12 policies, saturated P95 minus nominal P95 lies between 143 and 175 min. That is the shift expected from compressing arrivals by 200 min while the drain schedule stays the same.
- Survivor P95 is therefore a proxy for the makespan of a 150-PR burst. The paper notes "finite 150-PR burst drain phases" among threats, but still presents two "loads".
- The real merge rates of the traces are 0.52, 0.28 and 0.76 PRs/hr (`results/trace_stats.json`: 200 PRs over 387, 710 and 262 h). The simulated loads are 39–106 times (nominal) and 118–320 times (saturated) higher. The rescaling is described but the real rates are not disclosed. The traces contribute file lists and gap shapes; all contention is synthetic.

**P5-d. Section IV-A: "all scheduler priors are decoupled from ground-truth rates". Minor.**
The flake prior Beta(1,19) has mean 0.05, which is exactly the injected flake rate (`flaky_rate = 0.05`). The defect prior is 0.10 against a true 0.08. The priors are not read from the configuration, but they are not independent of it. The persistent prior of 0.02 is used only by the outcome-tree policy (`simulator.py:625`), not by Family A.

**P5-e. Section IV-A: "plausible" regime is circular for the predictor. Minor (partly acknowledged).**
Conflicts are sampled from pairs whose unfiltered cones overlap (`simulator.py:184-187`), then thinned to 80% recall. FilteredCone's recall of 0.11 follows from removing most of the edges on which the truth was placed. The two "non-circular" regimes are the more credible ones, and there filtering is null or significantly slower.

**P5-f. Propositions 2–3. Minor.**
Proposition 2 holds trivially under its assumption that pending work terminates; pending jobs pre-empt fresh ones, so it bounds nothing in wall-clock terms. Proposition 3 compares SSMQ's expected depth with bisection's worst-case depth, which favours SSMQ. None of the three is used in the evaluation.

### Page 6 (Section IV-C, IV-D, V-A)

**P6-a. Section IV-D: "Across 60 paired blocks ... 10,000 paired seed-block bootstrap draws ... exact two-sided sign tests". Major.**
The unit of inference is 20 seed means, not 60 blocks, and the sign test is too coarse to carry the conclusions.
- `eval/baselines_v8/export_v8_baselines.py:104-113` averages the three repositories within each seed, then bootstraps and sign-tests those 20 values. The reported p-values (0.115, 0.824, 0.503, 0.263, 0.0026) are exactly the n = 20 sign-test values for 6, 9, 8, 7 and 3 minority signs.
- At block level (n = 60) the nominal contrast is 23 positive / 37 negative and the saturated contrast is 37 positive / 23 negative: equal strength, opposite sign (both p = 0.09). The per-block standard deviation is 54–72 min against a mean of -15.6 min (`a1.py`).
- The intervals measure Monte Carlo noise for three fixed traces. No correction is applied across several dozen contrasts. This matters little for the null conclusion, but the nominal interval [-30.5, -0.5] should not be read as an effect.

**P6-b. Section V-A: "identical unstacked architecture, risk lanes, retry policy, blame ranker". Minor.**
The two arms differ in more than packing. `_failure_risk` and `_rank_suspects` read `self.cones`, which is the unfiltered graph for SSMQ-NoCone (`simulator.py:573-579, 906`) and the filtered graph for SSMQ-FilteredCone (`engine.py:388-394, 485`). I gave FilteredCone the same inputs as NoCone and re-ran 180 cells (`a3.py`). The trajectory changed in 15 of 60 nominal cells. Nominal delta-P95 moved from -15.6 [-30.8, -1.1] to -13.6 [-28.0, -0.1]; saturated from +4.1 to +7.3; directory proxy stayed at +38.5. FRR differences were unchanged. The effect is small and does not alter the conclusion, but the wording should be corrected.

**P6-c. Section V-A, first paragraph: architecture choice. Major.**
In this family every commit invalidates all other in-flight passes (`simulator.py:866-870`), so throughput is roughly batch width divided by job duration regardless of W. ParallelSingletonRetry reaches 862 min, and under NoCone 366 of 589 CI runs per stream end as stale rechecks. Any mechanism that narrows batches must lose. The central negative result follows from that one-line argument. No deployed queue cited by the paper works this way: Zuul, GitHub MQ and SubmitQueue stack; bors-ng serialises. The paper needs to justify why this family is worth a full study, or evaluate cone-aware ordering inside a stacked train, which it lists as open work (p. 10).

### Page 7 (Tables III–V, Section V-B)

**P7-a. Table IV: survivor P95 with different denominators. Major.**
Accepted counts differ by policy (91.7 for BatchStop4, 99.8 for StaticBatchBisect, 108.9 for Bors at nominal), and Table IV omits them. The paper itself says of Table VI that "reading the percentile alone would reverse the operational interpretation", then ranks policies on survivor P95 here. Report makespan or throughput, and the accepted/rejected breakdown, alongside P95.

**P7-b. Table V, recall sweep. Minor.**
Precision at 100% recall is 0.15, so 85% of predicted edges are not conflicts even with a perfect-recall predictor. Together with P5-b this shows the sweep varies recall inside a regime where separation cannot pay.

**P7-c. Table III, "Width" column. Minor.**
A stale recheck re-dispatches the same job with `is_root` still set and zero failures, so `_start` counts it again as a root batch (`simulator.py:423-425`, `866-870`). SSMQ-NoCone records 151 "root" dispatches for 150 PRs at a mean width of 2.02. The reported width is therefore weighted by how often a batch is re-run, not a mean over distinct batches.

**P7-d. Tables III and VI: duplication. Minor.**
The four default rows of Table VI repeat Table III; Table III's "Unf. delta-P95" column repeats the text of Section V-A.

### Page 8 (Table VI, Section V-C)

**P8-a. Section V-C: "zero escapes across all 2,880 v8 records". Major.**
See P5-a. The count is zero by construction of the oracle.

**P8-b. Section V-C: BatchStop4 "degrades every metric" with "p < 0.001". Minor.**
The comparison is a no-retry policy under 5% job flakiness and stale rechecks, in the overloaded regime of P5-c. The original rule was proposed for a different setting, as the paper notes. The result shows that this adaptation is poor here, not that the rule is.

**P8-c. Table VI Panel A: job-duration sweep. Minor.**
Durations stay Gaussian with a 2-minute standard deviation. The audit gives a P95 of 18.8 min and Cargo sojourns twice as long as TypeScript's. The sweep does not test duration variance, which is what drives stale invalidation.

### Page 9 (Tables VII–VIII, Section V-D)

**P9-a. Table VII: "AST ranking saves 8 tests (228 vs. 236)". Major.**
Per-stream paired differences from `runs/v7_exp10_real_git_replay/metrics.json` under FIFO are -4, -2, -2 and seventeen zeros; they come from 3 of 10 seeds. The sign test gives p = 0.25. Under disjoint packing one stream differs by -2 (`a7.py`). Each stream has 12 authored PRs on a 13-function repository. Both rankers do beat bisection (FIFO p = 0.004 and 0.057; disjoint p = 0.001 for both), which is the supportable claim.

**P9-b. Table VIII: "co-file siblings 95.5% vs 50.0%" and QuixBugs "12/12 vs 6/12". Major.**
The file ranker's 50% is a tie-break artefact. In all 22 sibling batches it picks the lexicographically lowest patch ID, and it is correct in exactly the 11 where counterbalancing put the culprit first (`a7.py`). A file-level ranker cannot separate two PRs that edit the same file; the table restates that. The QuixBugs 6/12 has the same origin, and the distractors there are authored `pass` edits. These are sanity checks of the mechanism, not accuracy measurements.

**P9-c. Section V-D: "accepting a stale pass ... breaks the branch in 6/6 incompatible pairs". Minor.**
The six pairs were authored to be incompatible, so the outcome is guaranteed. It demonstrates the protocol, nothing more.

**P9-d. Related work. Minor.**
The method rests on co-change mining and on the frequency of build and test conflicts between concurrent changes, but cites no foundational work on either. Such work would also give an empirical anchor for the conflict rate in P5-b. I could not verify entries [10], [25], [29], [34], [39] and [51] offline; the authors should re-check them.

### Page 10 (threats, conclusion, data availability)

**P10-a. Conclusion: "historical co-change cone exclusion does not produce a reliable net improvement". Major (scope).**
The statement holds only for a 50-PR warm-up, one filter setting, a synthetic fault model with 13% pair-conflict density, an overloaded unstacked queue, and three traces at 40–320 times their real rate. The conclusion should carry those conditions.

**P10-b. Data availability. Minor (positive, with caveats).**
- The verifier's five stages pass, and all four regenerated displays match byte for byte (`run_verify.py`). Unit tests pass (35 in `tests/`, 16 under `eval/`).
- The README's commands need the working directory on the import path; under isolated mode (`-I`) I had to add it by hand.
- Full re-simulation is opt-in (`--check-repro`). The 225 distinct sealed cells I re-ran matched exactly on P95 (and on merged count where I checked it).
- The paper names the archive `ssmq-review.zip`. The package includes a bilingual erratum (`data/queue_events_v8/author_erratum_v8_1.json`); non-English text in an anonymous artifact may narrow anonymity and should be removed.
- "The artifact links every reported number ... to executable inputs" is accurate for the tables. It does not make the numbers meaningful (P5-a to P5-c).

## 4. Strengths

- **Reproducibility.** Hash-sealed runs, deterministic exporters, an offline verifier, and bit-exact re-simulation. This is well above the norm.
- **Candour about negative results.** The paper reports that its own mechanism loses, keeps non-circular control regimes, and warns against causal reading of cross-family numbers.
- **Careful observational hygiene in places.** It separates distinct PRs from admissions, classifies fetch failures, preserves a superseded summary with errata, and declines to label the one failed TypeScript run an integration regression.
- **Deconfounded ranker comparison.** Role-neutral PR IDs, both ID polarities, and matched direct-callee weights remove obvious biases from the AST-versus-file comparison.
- **A useful warning.** The observation that early-stop bisection and narrow batches interact badly with a moving base is worth making, even if the setting exaggerates it.
- **Explicit list of omitted comparators** and of the inputs they would need (Section IV-B).

## 5. Results that deserve a figure

**F-1. Forest plot of paired FilteredCone-minus-NoCone contrasts (replaces Table III, the default rows of Table VI, and Table V's recall block).**
One row per condition: four regimes, six duration/persistence settings, four recall budgets. Draw the mean and 95% interval for delta-P95, with the 20 per-seed differences as jittered points behind it and three small per-repository markers. A second panel does the same for delta-FRR. This shows what the tables hide: every interval is narrow relative to the seed scatter, the nominal interval barely clears zero, and direction flips between regimes. It removes the duplicated default rows and the "Unf. delta-P95" column.

**F-2. Outcome denominators per policy (complements Table IV).**
A stacked horizontal bar per policy over the 150 PRs: merged, rejected-defective, rejected-persistent, false-rejected, at nominal load, grouped by family. Table IV reports survivor P95 without saying how many PRs survive (92 to 109). A reader sees at once that about 30% of every stream is rejected and that BatchStop4's latency is computed over fewer survivors.

**F-3. Throughput versus offered load (new; needed to interpret Tables III, IV and VI).**
Plot merged PRs/hr against offered load for each policy, with the 30 and 90 PRs/hr points and a y = x line, plus one or two lighter loads. This makes visible that all policies sit at 3–10 PRs/hr regardless of load, and it would replace the paired nominal/saturated column blocks of Table IV with one panel. If per-PR latencies are exported, latency ECDFs per policy would be better still than P50/P95 alone.

**F-4. Latency versus cost trade-off scatter (replaces half of Table IV).**
P95 on x, CI-minutes per merged PR on y, marker shape by family, marker size by FRR, an arrow from nominal to saturated. The table's 12 by 8 grid hides that the arrows are parallel and of equal length (P5-c) and that the families form separate clusters.

**F-5. Persistence sweep as two line panels (replaces Table VI Panel B).**
Accepted PRs and survivor P95 against persistent share (3%, 10%, 25%), one line per policy and load, with interval bands. The paper's own point, that P95 falls because fewer PRs survive, is a trend across a parameter and is invisible in a 6-row table.

**F-6. Audit episodes as a timeline and ECDF (complements Table II).**
A strip plot of the 100 episodes over the eight days, one lane per repository, coloured by removal reason, with re-enqueued PRs linked. Beside it, ECDFs of sojourn (n = 44 and 56) and of TypeScript run duration (n = 45). This exposes the small n, the bursts on two days, and the Cargo eviction clusters, and lets Table II shrink to counts.

**F-7. Per-stream paired differences for the Git factorial (replaces the totals in Table VII).**
A dot plot of the 20 per-stream differences in test count for AST minus file and for each ranker minus bisection, under both packings. It shows that "8 tests" is three streams and that the ranker-versus-bisection gap is broad and consistent.

**F-8. Cone density before and after filtering (replaces Table V's top block).**
A grouped bar per repository, unfiltered versus filtered, with mean cone size annotated. It can share a panel with Table I's packing-feasibility column.

## 6. Requested changes, in order of importance

1. **Fix or justify the fault model.** Make test outcomes a function of the tested tree (a conflicting pair fails whenever both PRs are in the tree), or state plainly what a "transient intra-batch" conflict models and drop the exact-tree safety and zero-escape claims. Calibrate pair-conflict density from published or measured rates, and sweep it down by at least two orders of magnitude.
2. **Evaluate below capacity.** Add loads where each policy is stable, report throughput and makespan, and state the real merge rates of the traces. Either remove the "saturated" regime or show it differs from "nominal" by more than an arrival offset.
3. **Withdraw the discordant-heads claim** from the abstract, Table II and the conclusion, or replace it with a real test: recover enqueue-time heads from merged-PR heads, queue branch names and the parents of the merge-group commit, and report how many runs become attributable.
4. **Correct the audit's scope.** Sample by time, not PR-number interval, or present the counts as lower bounds; include the excluded failed run; drop "pre-registered" unless a dated registration predating collection is supplied; fix the "unissued" label.
5. **Restate the executable results.** Report per-stream paired differences with tests for Table VII; present the 50% and 6/12 file-ranker figures as tie-break outcomes; remove "saves 8 tests" from the abstract. Add at least one benchmark not authored for this paper, in a language the traces use.
6. **State the unit of inference** (20 seed means), report block-level results and per-repository effects, and avoid describing the nominal -15.6 min as a shift.
7. **Justify the unstacked family** against deployed designs, or add the cone-aware stacked variant that the paper names as open work. Give the analytical throughput bound so readers can see which results are structural.
8. **Strengthen the predictor before concluding about co-change.** Use a longer history, sweep the filter threshold and support, and report precision and recall against a ground truth not generated from the predictor's own graph.
9. **Align the primary contrast.** Give both arms the same retry-gate and ranker inputs, or describe the difference.
10. **Rewrite for readers.** Remove version and sealing jargon, define every column (Gini, Stale, CI/m), cut the abstract to the three or four results that survive the points above, and replace Tables III, V, VI and VII with the figures in Section 5.
11. **Scope the conclusion** to the conditions under which it was obtained, and retitle the paper to match what SSMQ is.
12. **Artifact.** Make the README commands work from a clean shell, run full re-simulation by default or document its cost, export per-PR latencies, and remove non-English and other potentially identifying material.

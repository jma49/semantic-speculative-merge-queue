# Pre-registration: empirical calibration of the pairwise interaction rate

Protocol id `conflict_calibration_v1`. Machine-readable copy: `docs/preregistration/conflict_calibration_protocol.json`
(the JSON is authoritative wherever the two differ; code reads regexes, window and thresholds from it).

Registered 2026-11-29 (UTC; drafted 2026-11-28 US Pacific) by the authors, drafted with an AI assistant (anthropic/claude-opus-5-5; see
`AI_USAGE.md`). The registration is the git commit that adds these two files. That commit precedes every fetch
of the data described in Sections 3–4; its hash goes into the manifest of the sealed run `runs/calibration_v1`.

## 0. What was known before registration

- The exploratory study `reports/conflict_calibration_feasibility.md` (TypeScript and Cargo, 2026-10-28 to
  2026-11-26) labelled 31 `failed_checks` removals after seeing outcomes and found 7 of 297 queued PRs (2.4%)
  removed because of an interaction with a PR that landed after their own CI ran. Its 30-day window lies inside
  the window registered here. Annotators have read that report. Section 7 pre-registers a sensitivity analysis that
  drops that sub-window for the two repositories.
- Repository screening (Section 1) ran before this commit and read only activity and access metadata: stars, primary
  language, merge-queue presence, October 2026 `merge_group` run counts, head SHAs and run timestamps, and the HTTP
  status of one job-log probe per repository (skipping jobs whose conclusion is "skipped", which have no log). It read
  no other run or job conclusion, no removal reason and no log text. The
  screening script is `eval/calibration/screen_repos.py` and its ledger is
  `data/calibration/screening/screening.json`, both committed before this file.
- Log-retention probe (rust-lang/cargo, 2026-11-28): `merge_group` job logs from 2026-08-25 and 2026-08-30 return
  HTTP 410; 2026-09-01 returns HTTP 200.

## 1. Repositories

**Frame.** Every public, non-fork, non-archived GitHub repository with at least 10,000 stars, enumerated
exhaustively through repository search partitioned into star ranges of fewer than 1,000 results each.

**Eligibility** (all must hold):
1. the default branch has a GitHub-native merge queue (`Repository.mergeQueue` non-null);
2. it built between 60 and 1,500 distinct merge groups (distinct `merge_group` head SHAs) in October 2026. The lower
   bound is about two per day. The upper bound keeps the 3-month annotation load and API budget within the plan of
   the feasibility study (§9). The upper bound excludes the largest monorepos, and the paper must state this scope
   limit;
3. median elapsed time of October `merge_group` runs is at least 3 minutes, so the queue runs a real test workflow;
4. a job log of a `merge_group` run from 2026-09-01 (or the first later day up to 2026-09-07) is publicly
   downloadable (HTTP 200).

**Selection.** The anchors microsoft/TypeScript and rust-lang/cargo continue the exploratory study and are
included regardless. Eligible non-anchor repositories are taken in descending star count. A repository is accepted
only if neither its GitHub primary language nor its owner is already represented. Selection stops at 6. If fewer
than 6 result, the remainder is filled in descending star count with the owner constraint only.
`eval/calibration/select_repos.py --check` recomputes the outcome from the ledger and fails if it differs from the
frozen list.

**Outcome (frozen list):** frame 5,501 repositories; 168 with a merge queue on the default branch; 130 with October merge_group runs; 38 eligible. The rule selects:

| # | repository | primary language (GitHub) | stars | Oct. 2026 merge groups | median run (min) | basis |
|---|---|---|---|---|---|---|
| 1 | microsoft/TypeScript | Go | 111,942 | 170 | 11.32 | anchor |
| 2 | rust-lang/cargo | Rust | 15,817 | 75 | 3.56 | anchor |
| 3 | huggingface/transformers | Python | 169,334 | 447 | 3.88 | rule |
| 4 | nexu-io/open-design | TypeScript | 110,058 | 141 | 9.05 | rule |
| 5 | Homebrew/brew | Ruby | 50,473 | 223 | 7.95 | rule |
| 6 | duckdb/duckdb | C++ | 43,467 | 721 | 17.32 | rule |

Note: GitHub reports microsoft/TypeScript's primary language as Go (the compiler port), so the language constraint treats Go as represented. Thresholds were fixed while the screen was running, before its results were tabulated.

**No substitution.** If a selected repository becomes inaccessible or yields fewer events than expected, it is
reported as is. No repository is added, dropped or replaced after this commit.

## 2. Observation window

`[2026-09-01T00:00:00Z, 2026-11-28T00:00:00Z)`: all complete UTC days from 2026-09-01 to 2026-11-27.

Public-repository Actions logs are kept for 90 days, and the probe above shows August 2026 logs are gone. So
September and October 2026 are the only complete calendar months with retained logs. "Three months" is therefore
operationalized as September, October and November 1–27 (88 days). The end was fixed while drafting on 2026-11-28 (US Pacific); 2026-11-28 UTC, which completed before the
registration commit, is not added. This is the closest feasible reading of "the most
recent 3 complete months for which Actions logs are retained", and it is a stated deviation from a strict
calendar-month reading. Logs are fetched oldest first, because September logs expire from about 2026-11-30. A log
that has expired by the time of fetch is recorded as unavailable (HTTP status kept). The record stays in the
population, and nodes that need log text evaluate as false.

Landings used for exposure and partners are taken from the default branch back to the earliest `t_ci` of any
admission, capped at 365 days before the window start.

## 3. Population and denominators

Per repository:

| quantity | definition |
|---|---|
| admission | `AddedToMergeQueueEvent` with `createdAt` in the window, on a PR whose base is the default branch |
| admission outcome | the first later `RemovedFromMergeQueueEvent` (reason verbatim) or `MergedEvent` |
| queued PRs (N) | distinct PRs with at least one admission in the window (**denominator of q**) |
| removals | `RemovedFromMergeQueueEvent` in the window, tabulated by reason |
| annotation unit | every removal with reason `failed_checks` in the window (including ones whose admission preceded the window) |
| merge-group runs | every `merge_group` Actions run created in the window, every attempt |
| merge groups | distinct head SHAs of those runs |
| untested pair | for admission *i* of PR *a*, `t_ci(i)` is the latest head update (commit `committedDate` or force-push) at or before admission. If none is visible, PR creation is used and the admission is flagged. Every PR *b* ≠ *a* landing on the default branch in `(t_ci(i), end_i]` forms the pair (*a*, *b*), where `end_i` is the admission outcome time. Union over *a*'s admissions; **U** = number of distinct pairs (denominator of r) |
| in-flight pair | (*a*, *b*) where *b*'s group run was still running when *a*'s was created and *b* is ahead of *a* in the queue chain |

PR enumeration follows `eval/queue30/fetch.py`: all open PRs plus all PRs updated since the window start, kept if
created before the window end and open or closed on or after the start.

Landings are the first-parent history of the default branch. They are attributed to a PR by the commit headline
(`(#N)`, `Merge pull request #N`, `Auto merge of #N`) or, failing that, by `associatedPullRequests`.

## 4. Evidence collected per failure

For every annotation unit (`eval/calibration/fetch_queue.py`, stored under `data/calibration/<owner>_<name>/`):
- the merge-group head SHA (`beforeCommit` of the removal), every run and attempt on it, failing jobs, failed steps,
  annotations, and trimmed log excerpts. An excerpt is the lines matching the error or infra regex ±2 lines, at most
  160 lines; full logs are not stored. The job URL and the SHA-256 of the full log are kept.
- the merge-group commit, its parents, its base SHA, and the chain of entries in flight ahead of it;
- the PR head at the attempt, `t_ci`, and own CI on that head (check runs and workflow runs);
- `compare(head...group base)`: the base files and commits that the head had never been tested with;
- follow-up commits up to the next admission or merge (at most 10), each with parents and files;
- later admissions, removals and their group heads; the final state and head; the merge commit, and the base delta
  between the failing group's base and the merge commit's parent;
- comments and reviews from removal to next admission (or +7 days), and cross-references;
- candidate partners: every PR landed in `(t_ci, group-run creation]` plus in-flight entries ahead, each with its
  complete file list;
- for cross-PR checks: the failing job signatures of all other `merge_group` runs in the window.

Also, for each repository, the latest 1,000 merged PRs with complete file paths (`eval/calibration/fetch_traces.py`,
which reuses `eval/warmup_expansion/fetch.py` including merge-commit path recovery and count checks; cutoff
2026-11-27T23:59:59Z), so the simulator can run on these repositories.

## 5. Decision tree (five classes)

Classes: `infra_flake`, `own_defect`, `interaction_landed`, `base_env`, `unknown`. Nodes are applied in order and the
first that holds decides. Regexes, matching rules and normalizations are frozen in the JSON (`regex`, `matching`).

Definitions used by the nodes:
- **Failing job:** conclusion failure, timed_out or cancelled, in any attempt of any run on the group head.
- **Signature:** (workflow, job, first failed step or conclusion).
- **Error-named artefacts A:** paths in excerpts and annotations, normalized.
- **Fix files:** files of non-merge follow-up commits.

| node | rule | class |
|---|---|---|
| N0 | no run on the group head is visible, or nothing on it failed, timed out or was cancelled | unknown |
| N1 | every non-aggregator failing job is infra: cancelled, first failed step is a setup step, or excerpt/annotations match the infra regex. Also N1: only aggregator jobs failed | infra_flake |
| N2 | the PR's final file list is documentation only and no failing job is a documentation job | base_env |
| N3 | a failing signature also fails within ±24 h in the group of a different PR outside this group chain that shares no file and no parent directory with this PR, and this PR's head was not changed before its next admission or merge | base_env |
| N4 | (a) the same head later passed (merged), no intermediate same-head attempt reproduced a signature, and the base delta touches no artefact in A (if A is non-empty and the delta is unavailable, N4a does not hold); or (b) two or more same-head attempts failed with pairwise disjoint signatures | infra_flake |
| N5 | (i) own CI on the attempted head did not fail a same-named job; (ii) deterministic: same-head reproduction, or head changed before re-entry or merge, or never re-admitted; (iii) a partner exists: a candidate whose files match A or the fix files. Failing that, `unidentified` if base files since the merge base match A, or if a merge/rebase follow-up plus a stale-base comment is present | interaction_landed (partner kind landed / in_flight / unidentified) |
| N6 | own CI failed a same-named job; or the head changed before re-entry, fix files include a non-test file, and there is no partner | own_defect |
| N7 | otherwise | unknown |

The partner is the candidate with the most matched files, with ties broken by earliest landing, then lowest number.

**Human application.** Annotators evaluate each node in order from the packet evidence. They may judge a node's
condition from evidence the mechanical features miss (for example, a log line naming a test, or a maintainer
comment), but must cite it in the notes and name the deciding node. Interactions with in-flight entries are
recorded as `interaction_landed` with partner kind `in_flight` and reported separately.

## 6. Annotation procedure

1. Two annotators (the authors), A and B. **Phase 1:** each labels every record independently, blind to the other
   and to the automated pre-labels. The pre-labels are a separate file that the packet does not show. Neither
   annotator sees any simulator output for the new rates. Recorded per record: class, partner (PR number,
   `unidentified` or `none`), deciding node, notes.
2. **Agreement:** Cohen's κ on the five-class Phase-1 labels, with a 95% percentile bootstrap (2,000 resamples of
   records, seed 20261128). Also κ on interaction vs. other, and raw agreement. κ < 0.6 is flagged in the report;
   the results are reported regardless.
3. **Phase 2 adjudication:** both annotators jointly resolve disagreements. The automated pre-label is visible at
   this stage as an aid. Unresolved records become `unknown`.
4. The automated pre-label never enters a sealed result. `eval/calibration/estimate.py` refuses to seal when any
   human column is empty. Its `--provisional` mode uses pre-labels and writes only outside `runs/`.

## 7. Estimators

For each repository and pooled, with 95% intervals (`eval/calibration/estimate.py`):
- **q** = distinct queued PRs with ≥ 1 `failed_checks` removal adjudicated `interaction_landed`, divided by N, with
  Clopper–Pearson and Wilson intervals.
- **Bounds:** lower counts only interactions with an identified partner. Upper counts interaction + base_env +
  unknown (distinct PRs).
- **Per admission:** interaction removals / admissions.
- **r** = k / U per untested pair, with Clopper–Pearson and exact Poisson (Garwood) intervals.
- **In-flight rate:** interactions with partner kind `in_flight` / distinct in-flight pairs.
- **Pooling and heterogeneity:** the fixed pooled proportion; Pearson χ² on the 2×R table with its p-value and
  I² = max(0, (Q − df)/Q); DerSimonian–Laird random effects on the logit scale, adding 0.5 to every cell when any
  repository has k = 0 or k = N; and τ².
- **Mapping to the simulator** (feasibility study §7, Mapping A): p = 2q / (f_elig (N_s − 1)) for the
  nominal-cone, directory-proxy and uniform placements. f_elig is recomputed from the frozen streams: the 150-PR
  evaluation streams in `data/traces` for kubernetes, typescript and nextjs, and for each selected repository the
  last 250 PRs of its 1,000-PR trace, with the preceding 750 as warm-up. Each stream uses its own repository's q
  when it is a selected repository, and the pooled q otherwise (labelled transported).
- **Sensitivity:**
  - drop 2026-10-28..2026-11-26 for TypeScript and Cargo;
  - drop admissions whose `t_ci` fell back to PR creation;
  - in-flight partners separately;
  - per admission instead of per PR.

## 8. Planned simulator sweep (separate sealed run, after `runs/calibration_v1`)

`semantic_conflict_prob` ∈ {1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3}, plus labelled stress rows 0.005 (previous primary
rate) and 0.18. All three placements, persistent share 1.0, existing seeds and strategies. Each contrast is
reported as a function of p, with the calibrated band from Section 7 marked. The paper's primary rate will be the
grid value nearest the pooled nominal-placement point estimate. The decision is fixed here, before the labels
exist.

## 9. Sealing and reporting

`runs/calibration_v1/` holds `manifest.json` (`run_id`, `timestamp_utc`, `git_commit`, `harness_sha256`,
`dataset_sha256`, `command`, `seeds`, `artifact_sha256`, plus the protocol SHA-256 and this registration's commit),
`summary.json` and the completed label sheet. Every fetched event is reported, including exclusions and their
reasons; events with missing evidence stay in the denominators.

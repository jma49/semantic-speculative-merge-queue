# Feasibility study: calibrating the pair-interaction rate from public data

Status: **exploratory, not a sealed run.** Nothing here may enter `results/results.json` or the paper. Every number below comes from `data/conflict_calibration_explore/analysis.json` (written by `eval/conflict_calibration/analyze.py`) or from the raw files next to it. Case labels were assigned by hand from the per-case dossiers *after* looking at outcomes. The protocol in Section 8 is meant to replace them with rules fixed in advance.

Date: 2026-11-29 (UTC). Author: anthropic/claude-opus-5-5, research sub-agent.

## 1. Recommendation

**Partially feasible.** One signal works and two do not.

- **Use the native merge-queue failure decomposition, together with an exposure denominator built from public timelines.** On GitHub-native merge queues the evidence is unusually clean. The queue tests the exact tree, each `failed_checks` removal points to one merge-group commit, and the job logs, retry history and maintainer comments separate flakes from interactions in most cases. Of 31 `failed_checks` removals (TypeScript and Cargo, 30 days), 30 could be assigned a cause and 1 stayed unknown. Each of the 7 PRs labelled interactions has a named landed partner except one.
- **Do not use reverts or fix-forwards as the primary signal.** They have no usable denominator and few hits, and most reverts are regressions of a single PR. They are useful only as an independent sanity check on repositories without a queue: Next.js shows 3–7 plausible pairwise fix-forwards per 1,189 merged PRs.
- **The literature cannot pin the rate down.** Verified per-merge build/test conflict rates differ by about 100x between the two studies that report them: 7% in Brun et al. and 0.095% in Shen et al.

**Main result.** On the two queue repositories, about 2% of admitted PRs fail in the queue because of an interaction with a PR that landed after the PR's own CI ran. The figures are 4/202 for TypeScript, 3/95 for Cargo, and 7/297 = 2.36% pooled (95% CP 0.95%–4.80%). **No** failure was attributable to another PR queued at the same time: 0 of 138 in-flight pairs for TypeScript and 0 of 17 for Cargo.

**Implication for the simulator.** Match conflict-caused rejections per PR. With the simulator's own eligible-pair fractions, the per-eligible-pair probability for the nominal cone placement comes out at:

| repository | point | 95% band | source of q |
|---|---|---|---|
| TypeScript | 2.9e-4 | 7.9e-5 – 7.3e-4 | TypeScript |
| Kubernetes | 4.6e-4 | 1.9e-4 – 9.4e-4 | pooled q, transported |
| Next.js | 5.4e-4 | 2.2e-4 – 1.1e-3 | pooled q, transported |

The current primary rate of 0.005 is 9–17x too high on this mapping: it implies 33–52 conflicting pairs per 150-PR stream against about 3–3.5 observed. The 0.18 stress setting is about 300–600x too high.

**Proposed sweep (nominal placement):** {1e-5, 3e-5, 1e-4, **3e-4**, 1e-3, 3e-3}, keeping 0.005 and 0.18 as labelled stress rows. The directory-proxy and uniform placements need their own values (Section 6).

**Estimated cost of the full protocol** (Section 9), for 6 queue repositories × 3 months:

| item | estimate |
|---|---|
| REST calls | about 5k |
| GraphQL calls | about 0.4k |
| raw logs | under 50 MB |
| labelling | 2 labellers × about 450 events × 3 min ≈ 45 person-hours (about 15 h with LLM pre-labelling and human audit) |
| simulator sweep | 8 rates × 3 placements × 3 repos × 20 seeds × 17 strategies = 24,480 cells, about 4.8x `runs/v10_tree_controlled` (5,100 cells) |

## 2. Data and definitions

**Inputs:**
- `data/queue30/*.json.gz`: 30-day native-queue events, 2026-10-28 to 2026-11-26 UTC.
- `data/traces`, `data/warmup_expansion`: file lists.

**New exploratory fetches**, all in `data/conflict_calibration_explore/` (see its README):

| file | contents |
|---|---|
| `failures_<repo>.json.gz` | all merge_group runs with head SHAs; for each non-success run, the jobs, failed steps, annotations and the merge-group commit; PR timelines and file lists |
| `logs/` | 99 failed-job logs, gzipped, 1.8 MB |
| `exposure_<repo>.json.gz` | head-update timelines and file lists for all 204 + 97 PRs admitted to the queue |
| `mainline_<repo>.json.gz` | main-branch commits since 2026-08-01 |
| `compare_<pr>.json` | landed commits each interaction-candidate PR had never been tested with |
| `reverts.json.gz` | revert and fix-forward search results, plus push-to-main Actions runs |
| `literature_verification.md`, `lit_api/` | verified references and raw API responses |

**Interaction with a landed PR** (`interaction_with_landed`). PR *a* passed its own CI. PR *b* landed on main after *a*'s last CI trigger and before *a*'s merge-group run. The merge group *a*+*b* fails because of the combination, and the evidence for this is either:
- the failure is deterministic: it reproduces on a retry with the same head and base, or it is fixed only by merging main and updating a test, baseline, snapshot or format; and
- a specific landed commit touched the artefact named in the error.

This is exactly the "each passes alone, fails together" event the simulator models. Here it is observed through stale bases rather than through concurrent queue entries.

**Untested pair.** For admission *i* of PR *a*, let t_ci be the latest head update (commit `committedDate` or force-push) at or before admission. Both repositories' PR CI runs on `pull_request`, so it checks out the merge ref at trigger time. Every PR *b* landing in (t_ci, removal_i] was in *a*'s merge-group tree but not in its own CI tree. This is the union over *a*'s admissions.

Where a force-push erased the head history (4 Cargo admissions), the PR's creation time is used instead. That over-states exposure and so lowers the per-pair rate.

## 3. Signal 1: decomposition of merge-group failures

### 3.1 Removal reasons and classification (denominators)

| | TypeScript | Cargo |
|---|---|---|
| admissions in window / distinct PRs | 216 / 202 | 120 / 95 |
| removals: merged | 203 | 94 |
| removals: failed_checks | **10** | **21** |
| removals: manual / merge_conflict / checks_timed_out | 3 / 1 / 0 | 1 / 2 / 1 |
| merge_group CI runs (non-success) | 225 (18) | 121 (22) |
| failed_checks events → infra/flake | 6 | 11 |
| → interaction_with_landed | 4 | 6 |
| → base or environment breakage | 0 | 3 |
| → unknown | 0 | 1 |
| → own defect, no landed partner | 0 | 0 |
| → interaction with an in-flight queued PR | 0 | 0 |
| distinct PRs with interaction_with_landed | **4 / 202** (1.98%, CP 0.54–4.99%) | **3 / 95** (3.16%, CP 0.66–8.95%) |
| distinct in-flight pairs (entry still running when a later entry started) | 138 | 17 |

**Runs not tied to a removal:**
- TypeScript: 8 of the 18 failed runs were for entries stacked behind a failing entry. They failed with it, and GitHub rebuilt them without a removal event.
- Cargo: run 42870290680 (PR 17705, `check-version-bump`) failed, yet the PR merged. Run 43369863330 timed out, which matches the `checks_timed_out` removal for PR 17722.

**Flake rate, as a by-product.** Infra/flake removals per merge-group CI run are 6/225 = 2.7% for TypeScript and 11/121 = 9.1% for Cargo. The simulator's 0.05 lies inside this range.

**Unary defects.** No queue failure was a PR's own defect: 0/297 admitted PRs, 95% CP upper bound 1.2%. In these repositories PR CI catches unary defects before the queue. The simulator's 0.08 therefore stands for pre-queue CI failures, which this data does not observe.

### 3.2 Case evidence

"Same head on re-entry" compares the PR head at the failed attempt with the head at the next admission. For Cargo, heads come from the merge-group commit's second parent. Every PR below eventually merged.

#### microsoft/TypeScript (10 events)

| # | PR | removed (UTC) | run | same head on re-entry | class | partner | evidence |
|---|---|---|---|---|---|---|---|
| 1 | #64922 | 2026-10-29 19:35 | 40939456738 | no | interaction_with_landed | #64979 | generateTrace baselines added by #64979 lack the emitPrint trace event this PR adds. Author: "this was benign ... synced with main". Fixed by baseline accept |
| 2 | #65050 | 2026-10-30 15:07 | 41073440668 | yes | infra_flake | — | Go module download from proxy storage failed in TestGenerateLocalizations. Same head re-queued 2 min later and merged |
| 3 | #64410 | 2026-10-30 15:30 | 41077847419 | no | interaction_with_landed | not identified | Build error `unknown field InlayHints in struct literal of type lsutil.UserPreferences`. Maintainer: "needs a merge with main". Fixed by merge plus "Adapt tuple hint tests to flattened user preferences". 195 untested landed PRs, so the partner was not pinned down |
| 4 | #64982 | 2026-11-03 20:29 | 41708788955 | yes | infra_flake | — | `npm ci` ECONNRESET. Re-queued 3 min later and merged |
| 5 | #64910 | 2026-11-04 18:44 | 41885767865 | no | interaction_with_landed | #64046 | dprint: the PR's own new `.mjs` "Text differed by line endings". The same head passed `format` on PR CI on 2026-10-21. #64046 "Flip files from CRLF to LF" changed `.dprint.jsonc` 2 h before the attempt. Fixed by merge main + `fmt` |
| 6 | #64988 | 2026-11-06 01:51 | 42143585849 | yes | infra_flake | — | `npm ci` ECONNRESET |
| 7 | #65397 | 2026-11-09 18:31 | 42672622736 | yes | infra_flake | — | Only the `required` aggregator job failed, with no test failure |
| 8 | #64396 | 2026-11-13 19:53 | 43494680011 | yes | infra_flake | — | `npm ci` ECONNRESET. Re-queued 2 min later |
| 9 | #65499 | 2026-11-17 21:17 | 44175056042 | yes | infra_flake | — | `npm ci` ECONNRESET. Re-queued 2 min later |
| 10 | #65562 | 2026-11-19 18:05 | 44582103893 | no | interaction_with_landed | #65567 | `declarationEmitUnserializableTypes.types` baseline mismatch. The only landed commit that touched this baseline since the merge base is #65567, a revert of a declaration-emit change. Maintainer: "needs a merge from main and baseline reaccept" |

#### rust-lang/cargo (21 events, 14 PRs)

| # | PR | removed (UTC) | run | same head on re-entry | class | partner | evidence |
|---|---|---|---|---|---|---|---|
| 1 | #17663 | 2026-10-30 00:28 | 40979375826 | yes | base_or_env_breakage | — | Docs-only PR (1 `.md` file). The testsuite fails to compile ("custom attribute panicked") on macOS |
| 2 | #17663 | 2026-10-30 01:19 | 40984580202 | yes | base_or_env_breakage | — | Same compile failure on a newer base. Same head merged 11 h later |
| 3 | #17665 | 2026-11-02 14:52 | 41464574804 | no | base_or_env_breakage | — | https self-signed tests fail on changed TLS error text (runner git/openssl drift), plus a linkchecker API rate limit. PR rebased |
| 4 | #17689 | 2026-11-10 01:35 | 42732917155 | yes | infra_flake | — | Run cancelled (attempt 2). Re-queued 2 min later and merged |
| 5 | #17708 | 2026-11-11 16:55 | 43060792721 | yes | infra_flake | — | apt DNS failure resolving `ports.ubuntu.com` |
| 6 | #17714 | 2026-11-12 19:06 | 43281061658 | yes (retry 7) | interaction_with_landed | #17713 | `config.schema.json` snapshot mismatch on `StringOrVec` after #17713 ("fix(schema)!: Track the original type for StringOrVec"). Maintainer: "I am not sure why CI passed before." Toolchain drift co-occurred (clippy warnings, semver doc test), fixed on master by #17719 |
| 7 | #17714 | 2026-11-12 19:41 | 43287077098 | no | interaction_with_landed | #17713 | Identical failure on the retry, with the same head (2088785356) and the same base |
| 8 | #17719 | 2026-11-12 23:01 | 43319993989 | yes | infra_flake | — | Run cancelled (attempt 2) |
| 9 | #17724 | 2026-11-13 02:04 | 43345259804 | unknown | infra_flake | — | linkchecker hit the unauthenticated GitHub API rate limit |
| 10 | #17731 | 2026-11-13 13:14 | none visible | yes | unknown | — | No failed CI run exists for the group head; only a 15 s auxiliary run succeeded. Same head merged |
| 11 | #17518 | 2026-11-14 02:44 | 43547305053 | yes | interaction_with_landed | #17691 (or #17689) | Snapshot failure in `profile_settings::strip_debuginfo_for_build_script_and_proc_macro`. That test covers host-dependency strip logic added by #17689/#17691, which broke against this PR's new dev-profile debug default |
| 12 | #17518 | 2026-11-14 02:57 | 43548419509 | no | interaction_with_landed | #17691 | Identical failure on the retry with the same head and base. Maintainer: "snapshot need to be blessed again (and rebase onto master)" |
| 13 | #17736 | 2026-11-14 14:12 | 43602058633 | yes | infra_flake | — | Windows gnu nightly: "failed to run rustc to learn about target-specific information" |
| 14 | #17736 | 2026-11-14 14:42 | 43603878529 | no | infra_flake | — | A different Windows gnu nightly test failed (`fix::non_edition_lint_migration`). Rebased afterwards |
| 15 | #17742 | 2026-11-15 15:56 | 43729861034 | yes | infra_flake | — | linkchecker GitHub API rate limit |
| 16 | #17742 | 2026-11-15 17:25 | 43739203927 | yes | infra_flake | — | Windows gnu nightly "could not compile". Re-queued 2 min later and merged |
| 17 | #17620 | 2026-11-19 13:55 | 44535039178 | yes | infra_flake | — | Windows gnu nightly failure unrelated to the 2-line change. Author: "Maybe spurious, can you retry?" |
| 18 | #17620 | 2026-11-20 14:26 | 44749776224 | yes | infra_flake | — | A different Windows gnu nightly test failed. Same head merged on the third attempt |
| 19 | #17806 | 2026-11-26 15:48 | 45851398336 | yes (retry 20) | interaction_with_landed | #17798 | The new test's expected `Finished` line predates #17798 ("Differentiate levels of debug info"), which changed that message |
| 20 | #17806 | 2026-11-26 16:12 | 45855294910 | no | interaction_with_landed | #17798 | Identical failure on the retry. Maintainer: "rebase onto master to get snapshot up to date" |
| 21 | #17818 | 2026-11-26 23:15 | 45907919664 | yes | infra_flake | — | Maintainer: "windows-gnu stack overflowed again ... requeuing" |

Partners were found with `compare/<pr head>...<queue parent>` (`compare_<pr>.json`) and path-restricted commit listings.

**Character of the interactions.** All 7 are test-expectation or build interactions: snapshots, baselines, a formatter config, a renamed struct field, a schema dump. None is a textual conflict. Two of the seven partners are reverts or breaking-change commits (#65567 and #17713, the latter marked `!`). That fits the intuition that changes to a shared contract cause most pairwise breakage.

## 4. Exposure and per-pair rates

| | TypeScript | Cargo | pooled |
|---|---|---|---|
| untested pairs (distinct) | 4,112 | 266 | 4,378 |
| untested partners per PR: median / mean | 5 / 20.4 | 0 / 2.8 | |
| staleness, admission − last head update: median / P90 (h) | 15.0 / 216.9 | 1.5 / 28.9 | |
| interacting PRs k | 4 | 3 | 7 |
| **per untested pair r** | **9.7e-4** (Poisson 95% 2.7e-4 – 2.5e-3) | **1.13e-2** (2.3e-3 – 3.3e-2) | 1.6e-3 (6.4e-4 – 3.3e-3) |
| pairs sharing a parent directory, among pairs with both file lists | 661 / 2,960 | 81 / 252 | |

- **Heterogeneity.** The per-pair rates differ by 12x between the repositories. Cargo developers usually rebase immediately before queueing (median 0 untested partners). The few pairs left untested are adjacent and topically related, and Cargo's snapshot-heavy suite turns output changes into test failures. TypeScript's denominator is dominated by a few very stale PRs (#64410 alone contributes 195 pairs).
- **What that means for the model.** A single uniform per-pair hazard does not fit. The hazard falls with "distance" between the two changes, which is why Section 6 matches per-PR moments rather than per-pair rates.
- **Directory co-location.** 4 of the 5 partners whose file lists are known share a parent directory with the failing PR. The exception is #17714/#17713, which share a crate but not a directory. That is consistent with a 4–7x enrichment of the hazard on directory-sharing pairs, but with k ≤ 4 per stratum this is only indicative.

## 5. Signal 2: reverts, fix-forwards and push-to-main CI

Windows: each cohort's merged-at span in `data/` (Kubernetes 2026-09-26 to 11-26, Next.js 2026-09-25 to 11-26), and the queue30 window for TypeScript and Cargo. The searches were GitHub issue searches over titles.

| repo | merged PRs | "Revert" PRs | plausibly pairwise reverts | fix-forward-titled PRs | plausibly pairwise fix-forwards | push-to-main Actions |
|---|---|---|---|---|---|---|
| kubernetes/kubernetes | 1,089 | 3 | 0 | 16 | 0–1 (#143211) | none (Prow, not Actions) |
| vercel/next.js | 1,189 | 14 | 0 | 42 | 3 strong (#99371, #99824, #99621) + 4 possible (#100949, #101910, #101888, #100597) | `build-and-test` 67 failures / 500 (REST list capped at 1,000 runs) |
| microsoft/TypeScript | 205 | 2 | 0 | 4 | 0 | CI 40 failures / 188 |
| rust-lang/cargo | 95 | 0 | 0 | 1 (#17719, toolchain) | 0 | no CI on push |

**Findings:**
- **Reverts are almost never pairwise interactions.** All 19 reverts give single-PR reasons: user-facing regressions, "merged before it was ready", performance, or an external dependency. The interaction is visible from the other side: TypeScript's #65567 revert *caused* the #65562 queue failure.
- **Next.js (no merge queue: 0 merge_group runs in the window) does leak pairwise interactions to canary.**
  - #99371: "#99241 added some new snapshots ... the prefix was later dropped in #99171, which did not include the new tests".
  - #99824: a struct field added in one PR broke a test literal from another.
  - #99621: "Fix CI break caused by #98932 ... No idea how that PR had a clean bill of health?".
  - That gives 3/1,189 = 0.25% strong and 7/1,189 = 0.59% plausible per merged PR. These are lower bounds, because title search misses fixes that are not titled "fix build/test/ci" and fixes folded into unrelated PRs.
  - They are consistent in order of magnitude with the queue-based q (≥0.95% at the 95% lower bound), but too sparse to calibrate on.
- **TypeScript push-to-main failures cannot be pairwise interactions of untested PRs.** The queue fast-forwards main to the tree it already tested. Sampled failures (10 of 40) are jobs that the queue skips (`test (macos-latest)` ×7, `windows-latest`, `concurrent test programs`) plus `required` and network failures. They measure platform-only coverage gaps and flakes.
- **Cost at scale.** Search is limited to 30 requests per minute and 1,000 results per query, and each candidate needs its body read by hand (about 2 min). For 10 repositories over 6 months that is about 100 search calls and about 600 candidate reads, roughly 20 h for an output of perhaps 20–60 pairwise cases with no denominator. Kubernetes postsubmit and periodic failures live in Prow/TestGrid, not the GitHub API. Their accessibility and cost were not checked here.

## 6. Literature (verified via Crossref / OpenAlex / Semantic Scholar)

Full metadata, identifiers and raw API responses are in `data/conflict_calibration_explore/literature_verification.md` and `lit_api/`, prepared by a literature sub-agent. I re-checked five of the DOIs against Crossref myself: 10.1109/tse.2013.28, 10.1145/3546944, 10.1145/3302424.3303970, 10.1109/esem.2019.8870173 and 10.1109/icsme.2016.83.

| work | identifier | reported rate (verified from text) | relevance |
|---|---|---|---|
| Brun, Holmes, Ernst, Notkin, "Early Detection of Collaboration Conflicts and Risks", IEEE TSE 2013 | DOI 10.1109/tse.2013.28 | 16% textual, **1% build, 6% test** of 5,355 merges (Git, Perl5, Voldemort); full text, Sec. 4.2 | Upper anchor; branch merges, not PR pairs |
| Brun et al., "Proactive detection of collaboration conflicts", ESEC/FSE 2011 | DOI 10.1145/2025113.2025139 | no figures in the abstract | Use the TSE version for figures |
| Shen, Gulzar, He, Meng, "A Characterization Study of Merge Conflicts in Java Projects", ACM TOSEM 2023 | DOI 10.1145/3546944 | 79 build + 33 test of 117,218 merge scenarios (**about 0.067% / 0.028%**, derived), counted only where both parents built and passed; full text, Sec. 3.1 | Lower anchor; the closest to "each passes alone" |
| Owhadi-Kareshk, Nadi, Rubin, ESEM 2019 | DOI 10.1109/esem.2019.8870173 | 8.12% textual (21,734 / 267,657) | Textual only |
| Shimagaki et al., ICSME 2016 | DOI 10.1109/icsme.2016.83 | 1–5% of commits reverted (abstract) | Revert base rate, not interactions |
| Da Silva et al., JSS 2024 | DOI 10.1016/j.jss.2024.112070 | 28/29 semantic conflicts in 85 curated change pairs | Curated, so not a prevalence figure |
| Kasi & Sarma, ICSE 2013 | DOI 10.1109/icse.2013.6606619 | no rate retrievable | — |
| Ananthanarayanan et al. (Uber SubmitQueue), EuroSys 2019 | DOI 10.1145/3302424.3303970 | no rate retrievable (PDF 403) | Do not cite numbers |
| Memon et al. (Google TAP), ICSE-SEIP 2017 | DOI 10.1109/icse-seip.2017.16 | qualitative only | Do not cite numbers |
| Wuensche et al., ICST 2020 | DOI 10.1109/icst46399.2020.00043 | 0 test-level higher-order conflicts in 2 months at SAP HANA (abstract) | Supports a low per-pair rate |

**Reading.**
- Brun's 7% per merge counts long-lived branch merges with many changes on each side.
- Shen's 0.095% counts merge scenarios whose parents each built and passed. That is the population definition closest to the simulator's.
- Our per-PR queue figure (about 2%) lies between them. It is per PR against about 3–20 untested landed partners, not per merge.
- No verified source reports a per-PR-pair interaction rate or a merge-queue failure decomposition. This study would be the first such measurement we can cite.

## 7. Translating to simulator parameters

The simulator (`src/ssmq/simulator.py:build_ground_truth`, `eval/tree_faults/harness.py`) samples a persistent conflict independently for each *eligible* pair in a 150-PR stream with probability p. The stream has 11,175 pairs and no pre-queue CI, so every pair is effectively untested. Eligibility fractions measured on the actual streams (`eligible_fractions.json`, read-only use of `src/ssmq`):

| stream | nominal (unfiltered cones overlap) | directory proxy (shared parent dir) | uniform |
|---|---|---|---|
| kubernetes | 0.685 | 0.110 | 1 |
| typescript | 0.924 | 0.225 | 1 |
| nextjs | 0.591 | 0.077 | 1 |

**Mapping A (recommended): per-PR moment matching.** Each persistent conflicting pair makes its second-tested member fail. Setting expected conflict pairs per stream equal to the observed rate of interacting PRs gives

p · f_elig · N(N−1)/2 = q · N  ⇒  **p = 2q / (f_elig (N−1))**, with N = 150.

| stream (q source) | placement | p point | p 95% (from CP on q) | conflict pairs per stream at current 0.005 | calibrated |
|---|---|---|---|---|---|
| typescript (own q = 1.98%) | nominal | **2.9e-4** | 7.9e-5 – 7.3e-4 | 51.6 | 3.0 |
| | directory | 1.2e-3 | 3.2e-4 – 3.0e-3 | 12.6 | 3.0 |
| | uniform | 2.7e-4 | 7.3e-5 – 6.7e-4 | 55.9 | 3.0 |
| kubernetes (pooled q = 2.36%, transported) | nominal | 4.6e-4 | 1.9e-4 – 9.4e-4 | 38.3 | 3.5 |
| | directory | 2.9e-3 | 1.2e-3 – 5.9e-3 | 6.1 | 3.5 |
| | uniform | 3.2e-4 | 1.3e-4 – 6.4e-4 | 55.9 | 3.5 |
| nextjs (pooled q, transported) | nominal | 5.4e-4 | 2.2e-4 – 1.1e-3 | 33.0 | 3.5 |
| | directory | 4.1e-3 | 1.7e-3 – 8.3e-3 | 4.3 | 3.5 |
| | uniform | 3.2e-4 | 1.3e-4 – 6.4e-4 | 55.9 | 3.5 |

**Mapping B (upper sensitivity bound): per-untested-pair rate.** Applying r to every simulator pair would assume real PRs are never refreshed against main. For TypeScript, uniform p = r = 9.7e-4, about 11 pairs per stream. For Cargo, r = 1.1e-2 would make about 84% of PRs conflict, which is not credible for a whole stream. Mapping B is the right estimator only if the simulator restricts eligibility to time-local pairs: pairs that land within a PR's sampled staleness window, drawn from the empirical distributions in Section 4. That would be a simulator change, which needs a new version and Gate 3 approval.

**Ranges to report.** For the nominal placement, the point estimate is about 3e-4 to 5e-4 by repository and the plausible band is 1e-4 to 1e-3. Sweep from 1e-5 to 3e-3. Keep 0.005 (the old "sparse" setting, 9–17x the per-repository point estimates) and 0.18 as labelled stress rows. For the directory proxy the band is 3e-4 to 8e-3, so the existing 0.005 sits inside it. For the uniform placement it is 7e-5 to 7e-4.

**Transport caveat.** Kubernetes and Next.js have no GitHub-native queue data. Their q is the TypeScript+Cargo pool. Next.js's fix-forward floor of 0.25–0.59% per merged PR does not contradict it.

## 8. Identification limits

1. **Flakes and interactions are separable here only because of extra evidence:** retries with the same head and base, maintainer comments, and named landed partners. Without that evidence they are not separable from public data.
   - Two Cargo classes stay ambiguous: the 3 base/environment events and the 1 unknown. Counting them all as interactions gives an upper bound of q = 6/95 for Cargo.
   - Counting only interactions with an identified partner gives a lower bound of q = 3/202 for TypeScript (dropping #64410).
2. **Survivorship.** Interactions caught by PR CI never reach the queue, because the author merged main first. Those pairs are tested pairs and do not belong in either denominator. Interactions that also escape the queue are impossible here, since the queue tests the exact tree. For non-queue repositories this is the main loss.
3. **Concurrent-queue interactions.** 0 of 155 in-flight pairs. This bounds the in-flight per-pair rate only weakly (Poisson 95% upper bound 3.7/155 ≈ 2.4e-2). It cannot separate "rare" from "absent".
4. **The exposure timing proxy.** `committedDate` is at or before push time, and PR-CI re-runs reuse the old merge ref, so measured staleness is at least the real staleness. Fallbacks for erased force-push history also over-state exposure. All of these bias r downward. q is unaffected.
5. **Partner attribution is approximate.** One case is unidentified (#64410), and #17518 has two candidate partners (#17689/#17691). Directory sharing was computed on final file lists.
6. **Small samples.** k = 7 over 1 month and 2 repositories, both with active maintainers. q's CP interval spans about 5x.
7. **Population mismatch.** The simulator's streams are historical merged PRs replayed without presubmit. Mapping A preserves the per-PR rejection rate due to interactions, not the joint structure of which pairs interact. Placement (cones, directories, uniform) stays a modelling assumption.
8. **Labels were assigned after seeing outcomes.** The protocol below fixes this.
9. **Log retention.** GitHub Actions keeps logs for 90 days by default; this should be confirmed per repository. Job logs make the classification possible, so retrospective windows are limited to about 90 days unless collected prospectively.

## 9. Pre-registrable calibration protocol (new sealed run, e.g. `v11_conflict_calibration`)

**Freeze before any fetch:** this section, the regex lists, the label decision tree, the estimators, and the sweep grid. Store them in `eval/conflict_calibration/protocol.json` with a SHA in the manifest.

1. **Population.**
   - Candidate repositories: a pre-declared list of public repositories believed to use GitHub's native merge queue, starting with microsoft/TypeScript and rust-lang/cargo.
   - Inclusion rule: at least 100 `merge_group` CI runs in the first month. This is checked with one REST call per repository before any outcome is read.
   - Window: the 90 days ending the day before the fetch, all UTC.
2. **Data**, extending the exploratory fetchers in `eval/conflict_calibration/`:
   - all queue add/remove events (queue30 fetcher);
   - all merge_group runs with head SHAs;
   - jobs, failed steps, annotations and full logs of every non-success run;
   - merge-group commits and parents;
   - timelines of the PRs involved, including comments;
   - head-update timelines and file lists of every admitted PR;
   - main-branch commits covering every admitted PR's staleness window;
   - `compare` ranges for failures in classes R3 and R4.
3. **Label decision tree**, applied in order. Labels are recorded per removal event and aggregated per PR.
   - **R1 infra:** the failing step is setup, dependency fetch, network, runner or cancellation, matching a frozen regex list (ECONNRESET, ETIMEDOUT, "Temporary failure resolving", "rate limit", "Failed to fetch", "shutdown signal", or a cancelled or aggregator-only failure).
   - **R2 flake:** the failure is in a test step, and either:
     - the same PR head later passes a merge group whose base contains no new commit touching the failing test's file; or
     - repeated attempts with the same head fail on different tests; or
     - the failing test also fails on another PR's merge group or on a main push run within ±7 days.
   - **R6 base or environment:** the same failing test or step fails in at least one other PR's merge group within ±24 h; or the PR touches only documentation; or a toolchain or runner-image change is cited in a linked fix.
   - **R3 interaction with a landed PR:** the PR's own CI passed the same job on the same head; the failure reproduces with the same head, or the PR is changed before re-entry; and a commit in compare(head...queue parent) modifies a file, symbol or artefact named in the error or in the fix. The partner is the earliest such PR.
   - **R4 interaction with an in-flight PR:** as R3, but the partner is an in-flight entry ahead in the group.
   - **R5 own defect:** the PR is changed before re-entry, the fix touches non-test sources, and no R3/R4 partner exists.
   - **R7 unknown:** everything else.
   - **Labelling procedure:** two labellers, blind to simulator results. An LLM may pre-fill labels, but humans audit 100% of R3–R5 and a 20% random sample of R1/R2. Report Cohen's κ; unresolved disagreements become R7.
4. **Estimators** (per repository and pooled):
   - q = #PRs with R3 or R4 / #admitted PRs, with an exact Clopper–Pearson 95% interval;
   - r = k / #distinct untested pairs, with an exact Poisson interval;
   - bounds: lower = R3/R4 with an identified partner only; upper = R3 + R4 + R6 + R7;
   - with at least 5 repositories, a beta-binomial random-effects pool on q;
   - mapping to the simulator: p = 2q/(f_elig(N−1)) for each placement, with f_elig recomputed from the frozen streams.
5. **Sensitivity sweep** (new sealed simulator run):
   - p ∈ {1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3}, plus 0.005 and 0.18 as stress rows;
   - all three placements; persistent share 1.0; existing seeds and strategies;
   - report each contrast as a function of p, marking the calibrated band;
   - optional, needs a simulator version bump: a time-local eligibility variant that uses r and the empirical staleness distribution.
6. **Stopping and reporting.** All fetched events are reported, including excluded ones and their reasons. There are no post hoc repository substitutions.

**Cost**, measured on this exploration and scaled.

| item | this study (2 repo-months) | protocol (6 repos × 3 months) |
|---|---|---|
| REST calls | about 450: run lists, jobs, check annotations, 99 logs, commits, compare, 128 PR file lists, mainline pages | about 5k (within 1–2 h of the 5,000/h limit) |
| GraphQL calls | about 45 | about 0.4k |
| raw data | 3.9 MB (logs 1.8 MB) | under 50 MB |
| labelling | 31 events, about 2–3 min each with the generated dossiers | about 450 events: 2 labellers ≈ 45 person-hours, or about 15 h with LLM pre-labelling and audit |
| simulator | — | 24,480 cells (8 rates × 3 placements × 3 repos × 20 seeds × 17 strategies) ≈ 4.8x `runs/v10_tree_controlled` |

The analysis itself takes under 1 CPU-minute.

## 10. Reproduction

From the repository root, with an authenticated `gh`:

```
python3 eval/conflict_calibration/fetch_failures.py
python3 eval/conflict_calibration/fetch_logs.py
python3 eval/conflict_calibration/dump_cases.py
python3 eval/conflict_calibration/fetch_partners.py
python3 eval/conflict_calibration/fetch_exposure.py
python3 eval/conflict_calibration/fetch_mainline.py
python3 eval/conflict_calibration/fetch_reverts.py
python3 eval/conflict_calibration/eligible_fractions.py
python3 eval/conflict_calibration/analyze.py
```

`analyze.py` holds the hand labels (`LABELS`) and recomputes every table in this report from the stored data. Live fetches return slightly different results over time: new commits land, and logs and search indexes change.

# data/calibration: raw data for the pre-registered calibration (`conflict_calibration_v1`)

The data were collected under `docs/preregistration/conflict_calibration.md`. Every `.json.gz` file is deterministic:
sorted keys, compact separators, and a fixed gzip header written by `eval/calibration/gh.py:det_gzip`.

| path | written by | contents |
|---|---|---|
| `screening/screening.json` | `screen_repos.py` (before registration) | frame partition, merge-queue repositories, October activity, log probe status |
| `<owner>_<name>/prs.json.gz` | `fetch_queue.py --stage queue` | enumeration ledger, eligible PRs, queue add/remove/merge events |
| `<owner>_<name>/runs.json.gz` | `--stage runs` | every `merge_group` run (window ±1 day), every attempt; jobs and steps of non-success attempts |
| `<owner>_<name>/logs.json.gz` | `--stage logs` | per failing job tied to a `failed_checks` removal: HTTP status, job URL, full-log SHA-256, trimmed excerpt (error/infra lines ±2, max 160), annotations |
| `<owner>_<name>/admitted.json.gz` | `--stage admitted` | head-update timelines of admitted and failing PRs, comments/reviews/cross-references of failing PRs, complete file lists |
| `<owner>_<name>/landings.json.gz` | `--stage landings` | first-parent default-branch history over the exposure lookback, attributed to PRs |
| `<owner>_<name>/evidence.json.gz` | `--stage evidence` | one record per `failed_checks` removal (Section 4 of the pre-registration) plus partner file lists |
| `traces/<owner>_<name>.json` | `fetch_traces.py` | latest 1,000 merged PRs with complete paths (format of `data/warmup_expansion`) |

Full job logs are not stored, only excerpts, URLs and hashes. Logs are untrusted text: they are only grepped, never
executed.

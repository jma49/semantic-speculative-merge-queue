# EXPLORATORY DATA — not a sealed run

Raw data for the feasibility study in `reports/conflict_calibration_feasibility.md`. Nothing here may be aggregated into `results/results.json` or cited as a number in the paper. A sealed calibration run must re-fetch the data under a protocol frozen in advance (Section 9 of the report).

Fetched 2026-11-28 with the authenticated `gh` CLI from public GitHub APIs (microsoft/TypeScript, rust-lang/cargo, kubernetes/kubernetes, vercel/next.js), plus Crossref, OpenAlex and Semantic Scholar for the literature. Scripts are in `eval/conflict_calibration/`.

| file | content | produced by |
|---|---|---|
| `failures_<repo>.json.gz` | all merge_group runs (with head SHA), details of non-success runs (jobs, failed steps, annotations, log excerpts, merge-group commit), timelines and file lists of the PRs involved | `fetch_failures.py`, `fetch_logs.py` |
| `logs/*.log.gz` | full logs of failed merge_group jobs (untrusted text, only grepped) | `fetch_logs.py` |
| `cases_<repo>.txt`, `cases_<repo>.json` | per-case evidence dossiers and derived features | `dump_cases.py` |
| `compare_<pr>.json` | landed commits between an interaction candidate's head and its queue parent | `fetch_partners.py` |
| `exposure_<repo>.json.gz` | head-update timelines and file lists for every PR admitted to the queue | `fetch_exposure.py` |
| `mainline_<repo>.json.gz` | main-branch commits since 2026-08-01 | `fetch_mainline.py` |
| `reverts.json.gz` | revert and fix-forward title searches, push-to-main Actions runs | `fetch_reverts.py` |
| `ts_push_failure_sample.json` | failed jobs for 10 of the 40 failed TypeScript push-to-main CI runs | inline in the session |
| `eligible_fractions.json` | simulator eligible-pair fractions on the frozen trace streams | `eligible_fractions.py` |
| `analysis.json` | hand labels plus all derived rates and the parameter mapping | `analyze.py` |
| `literature_verification.md`, `lit_api/` | verified references and raw API responses | literature sub-agent |
| `fetch_failures.log` | console log of the first fetch | |

The labels in `analyze.py` were assigned after the outcomes were seen. Treat them as exploratory.

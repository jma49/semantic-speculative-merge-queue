# Pre-registered interaction-rate calibration (`conflict_calibration_v1`)

Protocol: `docs/preregistration/conflict_calibration.md` (human-readable) and
`docs/preregistration/conflict_calibration_protocol.json` (authoritative; code reads window, regexes and thresholds
from it). The exploratory predecessor is `eval/conflict_calibration/` with `reports/conflict_calibration_feasibility.md`.

| step | command | output |
|---|---|---|
| screen (before registration) | `python3 eval/calibration/screen_repos.py` | `data/calibration/screening/screening.json` |
| select (check) | `python3 eval/calibration/select_repos.py --check` | stdout |
| fetch queue evidence | `python3 eval/calibration/fetch_queue.py [--stage S] [repo ...]` | `data/calibration/<owner>_<name>/*.json.gz` |
| fetch 1000-PR traces | `python3 eval/calibration/fetch_traces.py --cache <dir>` | `data/calibration/traces/*.json` |
| packet, label sheet, pre-labels | `python3 eval/calibration/build_packet.py` | `annotation/calibration/` |
| preview (provisional) | `python3 eval/calibration/estimate.py --provisional [--out DIR]` | DIR (outside `runs/`) |
| seal (after human labels) | `python3 eval/calibration/estimate.py` | `runs/calibration_v1/` |

Fetches are resumable: `gh.py` caches every response under `~/.cache/ssmq_calibration` (override with
`SSMQ_CAL_CACHE`). Re-running a stage replays the cache and rewrites the outputs byte-identically. The `logs` stage
runs oldest-first because GitHub keeps Actions logs for 90 days.

`prelabels_auto.json` is an automated application of the decision tree. It is an aid for Phase-2 adjudication only.
`estimate.py` reads it only with `--provisional`, and refuses to seal while any human label column is empty.

Tests: `python3 -m pytest tests/test_calibration.py`.

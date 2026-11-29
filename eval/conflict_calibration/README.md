# EXPLORATORY scripts — conflict-rate calibration feasibility

These scripts support `reports/conflict_calibration_feasibility.md`. They are **not** part of the frozen harness, they produce no sealed run, and nothing they output may enter `results/results.json`. Raw outputs go to `data/conflict_calibration_explore/` (see the README there).

Run order and API cost per script are given in each docstring and in Section 10 of the report. `analyze.py` contains the hand-assigned labels, which were assigned after the outcomes were seen. A sealed calibration run must use the frozen decision tree in Section 9 of the report instead.

`eligible_fractions.py` imports `src/ssmq` and `eval/baselines_v8` read-only and modifies neither.

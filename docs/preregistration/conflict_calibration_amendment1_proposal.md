# Amendment 1 to `conflict_calibration_v1`: PROPOSAL, NOT ADOPTED

Status: **proposed, not adopted.** Drafted 2026-11-29 (UTC) by the implementation agent
(anthropic/claude-opus-5-5). The frozen protocol (`docs/preregistration/conflict_calibration_protocol.json`,
registration commit `53dc1bdcc0b8dbd960ae92a1d0d0c31a580aba96`) is unchanged and stays authoritative unless the
authors adopt this amendment.

**When this was written, relative to the data.** This was drafted after the evidence for rust-lang/cargo had been
fetched (33 `failed_checks` records) and after the mechanical pre-labels for those records had been viewed. No human
label exists yet. If the authors adopt any item, the paper must say it was adopted after the outcome data had been
seen, and it must report results under both the original and the amended rules.

## Problems found in the frozen definitions

All four make the mechanical application of the tree, and a literal human application, disagree with the tree's
evident intent.

| id | frozen text | problem observed (Cargo) | proposed change |
|---|---|---|---|
| A1 | "Failing job: conclusion failure, timed_out or cancelled" | Matrix workflows cancel their sibling jobs when one job fails (fail-fast). The cancelled siblings then count as failing jobs: they add signatures that match other groups' cancelled siblings (N3), and they enter the "every failing job is infra" test (N1). | Within one run attempt, a cancelled job next to a failed or timed-out job is not a failing job. A run whose only bad jobs are cancelled stays as now. |
| A2 | infra regex alternatives `\b429\b` and `\b50[234]\b (Bad Gateway…)` | `\b429\b` matches numbers such as test counts in a test-summary line, so a real test failure can be classed infra at N1. | Count bare status numbers only with an HTTP context: `(HTTP\|status( code)?\|error\|code)\W{0,3}429\b` and `(HTTP\|status( code)?\|error)\W{0,3}50[234]\b`. The named phrases (`Too Many Requests`, `Service Unavailable`, …) stay. |
| A3 | artefacts and infra matching use the whole trimmed excerpt (matching lines ±2 context lines) | Context lines (compiler progress, file lists) add paths and infra words unrelated to the error. This inflates partner matches (N5 iii) and infra matches (N1). | Use only the excerpt lines that themselves match the error or infra regex; keep the context lines for human reading. |
| A4 | N3 / N4 use every failing job's signature | Aggregator jobs (`conclusion`, `required`, …) fail whenever anything fails. Their signature therefore "recurs" in every failing group, and N3 fires on unrelated failures. | Exclude aggregator jobs (regex `aggregator_job`) from the signatures used by N3 and N4. N1's aggregator-only rule is unchanged. |

## What the code does now

- `annotation/calibration/prelabels_auto.json` holds the frozen tree applied **literally** (`class`, `node`, …). For
  each record it also holds an `amendment1_variant` computed with A1–A4. Both are provisional aids, never sealed.
- The annotation packet shows evidence only, with no pre-label. Excerpts keep their context lines, so annotators can
  judge A1–A4 cases themselves.
- `eval/calibration/estimate.py` reads only human labels when sealing. Whether the human annotators apply the
  frozen definitions or this amendment is the authors' decision, to be made and recorded (adopt or reject, with date)
  **before Phase 1 starts**.

## Decision record (to be filled in by the authors)

| item | decision (adopt / reject) | date | by |
|---|---|---|---|
| A1 | | | |
| A2 | | | |
| A3 | | | |
| A4 | | | |

## Implementation corrections made after registration (no protocol change)

These bring the code in line with the frozen text. They do not change it.
- **PR head at an attempt.** Taken from the merge-group commit's second parent wherever the queue builds merge
  commits, for the attempt itself and for every later attempt. Rebases rewrite the PR's commit timeline, so
  `committedDate` alone gave wrong heads (found on rust-lang/cargo #17714 and #17818). The timeline is used only
  when the group commit has a single parent (squash queues), and the packet marks this as a proxy.
- **Artefact normalization.** `posixpath.normpath` now resolves `..` and `.` segments (`src/../config.schema.json` →
  `config.schema.json`). URLs are dropped before path extraction.
- **Network robustness.** Truncated HTTP responses are retried. A log whose storage URL answers 404 after a valid
  redirect is recorded as status 1404 and is not retried.

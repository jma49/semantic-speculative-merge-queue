"""EXPLORATORY analysis (not a sealed run). Combines hand labels (LABELS below, assigned from the per-case
dossiers in data/conflict_calibration_explore/cases_*.txt) with the derived exposure denominator.

Exposure: for each in-window queue admission i of PR a, the PR's own CI last ran no earlier than t_ci = the latest
head update (commit committedDate or force-push) at or before admission. Every PR b that landed on main in
(t_ci, removal_i] was in the merge-group tree but never in a's own CI tree: (a, b) is an "untested pair".
Union over a's admissions. Interactions are failures labelled interaction_with_landed (deterministic on retry, or
fixed by merge/rebase plus a test/baseline/format update, with an identified landed partner).

Outputs data/conflict_calibration_explore/analysis.json and prints the tables used in the report.
"""
from __future__ import annotations

import gzip
import json
import math
import re
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
EX = ROOT / "data/conflict_calibration_explore"
START, END = "2026-10-28T00:00:00Z", "2026-11-27T00:00:00Z"
PRNUM = re.compile(r"\(#(\d+)\)\s*$")

# Labels per failed_checks removal event: (pr, removed_at) -> (class, partner or None, evidence)
LABELS = {
    "TypeScript": {
        (64396, "2026-11-13T19:53:43Z"): ("infra_flake", None, "npm ci ECONNRESET on package-feed-proxy; same head re-queued 2 min later and merged"),
        (64410, "2026-10-30T15:30:45Z"): ("interaction_with_landed", None, "build error: unknown field InlayHints in lsutil.UserPreferences; maintainer: 'needs a merge with main'; fixed by merge + 'Adapt tuple hint tests to flattened user preferences'. Partner not uniquely identified (201 landed commits since merge base)"),
        (64910, "2026-11-04T18:44:52Z"): ("interaction_with_landed", 64046, "dprint check: own new file 'Text differed by line endings'; same head passed format on PR CI (2026-10-21); #64046 'Flip files from CRLF to LF' changed .dprint.jsonc 2 h before the attempt; fixed by merge main + fmt"),
        (64922, "2026-10-29T19:35:58Z"): ("interaction_with_landed", 64979, "generateTrace baselines added by #64979 lack the emitPrint trace event this PR adds; author: 'benign... synced with main'; fixed by baseline accept"),
        (64982, "2026-11-03T20:29:22Z"): ("infra_flake", None, "npm ci ECONNRESET; same head re-queued 3 min later and merged"),
        (64988, "2026-11-06T01:51:06Z"): ("infra_flake", None, "npm ci ECONNRESET; same head later merged"),
        (65050, "2026-10-30T15:07:51Z"): ("infra_flake", None, "Go module download from proxy storage failed in TestGenerateLocalizations; same head re-queued 2 min later and merged"),
        (65397, "2026-11-09T18:31:50Z"): ("infra_flake", None, "only the 'required' aggregator job failed, no test failure; same head merged on re-queue"),
        (65499, "2026-11-17T21:17:27Z"): ("infra_flake", None, "npm ci ECONNRESET; same head re-queued 2 min later and merged"),
        (65562, "2026-11-19T18:05:55Z"): ("interaction_with_landed", 65567, "declarationEmitUnserializableTypes.types baseline mismatch; the only landed commit touching that baseline since the merge base is #65567 (a revert of a declaration-emit change); maintainer: 'needs a merge from main and baseline reaccept'"),
    },
    "cargo": {
        (17518, "2026-11-14T02:44:31Z"): ("interaction_with_landed", 17691, "snapshot failure in profile_settings::strip_debuginfo_for_build_script_and_proc_macro (test added by #17689/#17691, host-dep strip logic) vs this PR's new dev-profile debug default; reproduced on retry"),
        (17518, "2026-11-14T02:57:45Z"): ("interaction_with_landed", 17691, "identical failure on retry with the same head and base; maintainer: 'snapshot need to be blessed again (and rebase onto master)'"),
        (17620, "2026-11-19T13:55:24Z"): ("infra_flake", None, "Windows gnu nightly test failure unrelated to the 2-line target change; author: 'Maybe spurious'"),
        (17620, "2026-11-20T14:26:53Z"): ("infra_flake", None, "different Windows gnu nightly test failure ('failed to run rustc'); same head merged on third attempt"),
        (17663, "2026-10-30T00:28:39Z"): ("base_or_env_breakage", None, "docs-only PR; testsuite fails to compile ('custom attribute panicked') on macOS"),
        (17663, "2026-10-30T01:19:09Z"): ("base_or_env_breakage", None, "same compile failure on a newer base; same head merged 11 h later"),
        (17665, "2026-11-02T14:52:48Z"): ("base_or_env_breakage", None, "https self-signed tests fail on changed TLS error text (runner git/openssl drift) + linkchecker API rate limit; PR rebased"),
        (17689, "2026-11-10T01:35:14Z"): ("infra_flake", None, "run cancelled (attempt 2); same head re-queued 2 min later and merged"),
        (17708, "2026-11-11T16:55:08Z"): ("infra_flake", None, "apt DNS failure resolving ports.ubuntu.com; same head merged"),
        (17714, "2026-11-12T19:06:33Z"): ("interaction_with_landed", 17713, "config.schema.json snapshot mismatch on StringOrVec after #17713 ('fix(schema)!: Track the original type for StringOrVec'); maintainer: 'not sure why CI passed before'. Co-occurring toolchain drift (clippy warnings, semver doc test; fixed on master by #17719)"),
        (17714, "2026-11-12T19:41:49Z"): ("interaction_with_landed", 17713, "identical failure on retry with the same head and base"),
        (17719, "2026-11-12T23:01:11Z"): ("infra_flake", None, "run cancelled (attempt 2); same head re-queued and merged"),
        (17724, "2026-11-13T02:04:47Z"): ("infra_flake", None, "linkchecker hit unauthenticated GitHub API rate limit"),
        (17731, "2026-11-13T13:14:02Z"): ("unknown", None, "no failed CI run for the group head is visible (only a 15 s successful auxiliary run); same head merged"),
        (17736, "2026-11-14T14:12:48Z"): ("infra_flake", None, "Windows gnu nightly 'failed to run rustc to learn about target-specific information'"),
        (17736, "2026-11-14T14:42:14Z"): ("infra_flake", None, "different Windows gnu nightly failure (fix::non_edition_lint_migration); PR then rebased without content change visible in data"),
        (17742, "2026-11-15T15:56:48Z"): ("infra_flake", None, "linkchecker GitHub API rate limit"),
        (17742, "2026-11-15T17:25:16Z"): ("infra_flake", None, "Windows gnu nightly 'could not compile'; same head merged 2 min later"),
        (17806, "2026-11-26T15:48:44Z"): ("interaction_with_landed", 17798, "new test's expected 'Finished' line predates #17798 ('Differentiate levels of debug info', changes that message)"),
        (17806, "2026-11-26T16:12:19Z"): ("interaction_with_landed", 17798, "identical failure on retry; maintainer: 'rebase onto master to get snapshot up to date'"),
        (17818, "2026-11-26T23:15:35Z"): ("infra_flake", None, "Windows gnu stack overflow; maintainer: 'windows-gnu stack overflowed again ... requeuing'"),
    },
}


def load(name):
    return json.loads(gzip.decompress((EX / name).read_bytes()))


def cp_interval(k, n, a=0.05):
    """Exact Clopper-Pearson interval via bisection on the binomial CDF (no SciPy)."""
    def cdf(x, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(x + 1))
    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else solve(lambda p: 1 - cdf(k - 1, p) < a / 2)
    hi = 1.0 if k == n else solve(lambda p: cdf(k, p) > a / 2)
    return lo, hi


def poisson_interval(k, a=0.05):
    """Exact Garwood interval for a Poisson count via bisection."""
    def cdf(x, mu):
        return sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(x + 1))
    def solve(f, hi=200.0):
        lo = 0.0
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else solve(lambda m: 1 - cdf(k - 1, m) < a / 2)
    hi = solve(lambda m: cdf(k, m) > a / 2)
    return lo, hi


def dirs(files):
    return {f.rpartition("/")[0] for f in files}


def repo_analysis(stem):
    q = json.loads(gzip.decompress((ROOT / f"data/queue30/{stem}.json.gz").read_bytes()))
    ex = load(f"exposure_{stem}.json.gz")
    main = load(f"mainline_{stem}.json.gz")
    files = {int(k): v for k, v in ex["files"].items()}
    heads = {int(k): v for k, v in ex["heads"].items()}
    landings = []
    for c in main:
        m = PRNUM.search(c["msg"])
        if m and (stem == "TypeScript" or c["parents"] == 2):
            landings.append((c["date"], int(m.group(1))))
    landings.sort()
    times = [t for t, _ in landings]
    labels = LABELS[stem]

    # removal reason table
    reasons = Counter()
    admissions = []
    for pr in q["prs"]:
        ev = pr["events"]
        for i, e in enumerate(ev):
            if e["__typename"] == "RemovedFromMergeQueueEvent" and START <= e["createdAt"] < END:
                reasons[e["reason"]] += 1
            if e["__typename"] == "AddedToMergeQueueEvent" and START <= e["createdAt"] < END:
                rem = next((x for x in ev[i + 1:] if x["__typename"] == "RemovedFromMergeQueueEvent"), None)
                admissions.append((pr["number"], e["createdAt"], rem and rem["createdAt"], rem and rem["reason"], pr["createdAt"]))
    cls = Counter(v[0] for v in labels.values())
    assert sum(cls.values()) == reasons["failed_checks"], (stem, cls, reasons)

    # exposure
    pairs = defaultdict(set)
    stale_h, stale_n, unknown_ci = [], [], 0
    for n, added, removed, reason, opened in admissions:
        tl = heads[n]["timelineItems"]["nodes"]
        ups = [x["commit"]["committedDate"] for x in tl if x["__typename"] == "PullRequestCommit"] + \
              [x["createdAt"] for x in tl if x["__typename"] == "HeadRefForcePushedEvent"]
        ups = [u for u in ups if u <= added]
        if not ups:
            # head commits replaced by a later force-push leave no timeline record: fall back to PR creation
            # (over-states staleness, so it inflates the denominator and is conservative for the rate)
            unknown_ci += 1
            ups = [opened]
        ci = max(ups)
        hi = removed or END
        lo_i, hi_i = bisect_right(times, ci), bisect_right(times, hi)
        partners = {b for _, b in landings[lo_i:hi_i] if b != n}
        pairs[n] |= partners
        stale_h.append((datetime_h(added) - datetime_h(ci)))
        stale_n.append(len(partners))
    distinct_prs = len({a[0] for a in admissions})
    n_pairs = sum(len(v) for v in pairs.values())
    # sharing a parent directory (simulator's directory-proxy eligibility), on pairs with both file lists known
    known = [(a, b) for a, s in pairs.items() for b in s if a in files and b in files]
    share_dir = sum(1 for a, b in known if dirs(files[a]) & dirs(files[b]))
    share_file = sum(1 for a, b in known if set(files[a]) & set(files[b]))

    inter_prs = sorted({k[0] for k, v in labels.items() if v[0] == "interaction_with_landed"})
    partner_known = {k[0]: v[1] for k, v in labels.items() if v[0] == "interaction_with_landed"}
    inter_detail = []
    for a in inter_prs:
        b = partner_known[a]
        in_set = b in pairs.get(a, set()) if b else None
        inter_detail.append({"pr": a, "partner": b, "partner_in_untested_set": in_set,
                             "untested_partners": len(pairs.get(a, ())),
                             "share_dir": (bool(dirs(files[a]) & dirs(files[b])) if b in files and a in files else None),
                             "share_file": (bool(set(files[a]) & set(files[b])) if b in files and a in files else None)})
    k = len(inter_prs)
    r = k / n_pairs
    lo, hi = poisson_interval(k)
    events = Counter(v[0] for v in labels.values())
    prs_by_class = {c: sorted({key[0] for key, v in labels.items() if v[0] == c}) for c in events}
    return {
        "repo": q["repo"], "removal_reasons": dict(reasons), "failed_checks_events_by_class": dict(events),
        "failed_checks_prs_by_class": {c: len(v) for c, v in prs_by_class.items()},
        "admissions": len(admissions), "distinct_admitted_prs": distinct_prs, "admissions_head_time_fallback_to_pr_creation": unknown_ci,
        "interacting_prs": inter_prs, "interaction_detail": inter_detail,
        "per_admitted_pr": {"k": k, "n": distinct_prs, "rate": k / distinct_prs, "cp95": cp_interval(k, distinct_prs)},
        "per_admission_event_rate": {"k": events["interaction_with_landed"], "n": len(admissions)},
        "untested_pairs": n_pairs, "untested_pairs_per_pr": {"median": median(len(v) for v in pairs.values()),
                                                             "mean": n_pairs / len(pairs)},
        "staleness_hours": {"median": median(stale_h), "p90": sorted(stale_h)[int(.9 * len(stale_h))]},
        "per_untested_pair": {"k": k, "n": n_pairs, "rate": r, "poisson95": (lo / n_pairs, hi / n_pairs)},
        "pairs_with_files": len(known), "share_parent_dir": share_dir, "share_file": share_file,
        "landings_indexed": len(landings),
    }


def datetime_h(s):
    from datetime import datetime
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() / 3600


def main():
    out = {"exploratory": True, "labels": {s: {f"{k[0]}@{k[1]}": v for k, v in d.items()} for s, d in LABELS.items()}}
    for stem in ("TypeScript", "cargo"):
        res = repo_analysis(stem)
        out[stem] = res
        print(json.dumps(res, indent=1, default=str))
    # pooled
    k = sum(out[s]["per_untested_pair"]["k"] for s in ("TypeScript", "cargo"))
    n = sum(out[s]["per_untested_pair"]["n"] for s in ("TypeScript", "cargo"))
    lo, hi = poisson_interval(k)
    out["pooled_per_untested_pair"] = {"k": k, "n": n, "rate": k / n, "poisson95": (lo / n, hi / n)}
    print("pooled", out["pooled_per_untested_pair"])
    kq = sum(out[s]["per_admitted_pr"]["k"] for s in ("TypeScript", "cargo"))
    nq = sum(out[s]["per_admitted_pr"]["n"] for s in ("TypeScript", "cargo"))
    out["pooled_per_admitted_pr"] = {"k": kq, "n": nq, "rate": kq / nq, "cp95": cp_interval(kq, nq)}

    # in-flight (concurrently queued) pairs: entries ahead of a run that were still running when it started
    inflight = {}
    for stem in ("TypeScript", "cargo"):
        runs = [r for r in load(f"failures_{stem}.json.gz")["runs"] if START <= r["created_at"] < END and r["name"] == "CI"]
        by_head = {r["head_sha"]: r for r in runs}
        br = re.compile(r".*/pr-(\d+)-([0-9a-f]{40})")
        pairs = set()
        for r in runs:
            a, base = br.match(r["head_branch"]).groups()
            while base in by_head and by_head[base]["updated_at"] > r["created_at"]:
                b, base2 = br.match(by_head[base]["head_branch"]).groups()
                pairs.add(tuple(sorted((int(a), int(b)))))
                base = base2
        inflight[stem] = {"distinct_inflight_pairs": len(pairs), "interactions_attributed": 0}
    out["inflight_pairs"] = inflight

    # Mapping to the simulator's per-eligible-pair probability p (persistent pair conflicts, N-PR stream).
    # Moment condition: expected conflict pairs per stream = observed interacting PRs per stream,
    #   p * f_elig * N(N-1)/2 = q * N  =>  p = 2 q / (f_elig (N - 1)).
    elig = json.loads((EX / "eligible_fractions.json").read_text())
    qsrc = {"typescript": out["TypeScript"]["per_admitted_pr"], "kubernetes": out["pooled_per_admitted_pr"],
            "nextjs": out["pooled_per_admitted_pr"]}
    mapping = {}
    for repo, f in elig.items():
        n = f["stream_prs"]
        q = qsrc[repo]
        row = {"q_source": "TypeScript queue30" if repo == "typescript" else "pooled TypeScript+Cargo (transported)",
               "q": q["rate"], "q_cp95": q["cp95"]}
        for mode in ("nominal_cone_overlap", "directory_proxy", "uniform"):
            fe = f[mode]
            row[mode] = {"f_elig": fe, "p_point": 2 * q["rate"] / (fe * (n - 1)),
                         "p_cp95": [2 * x / (fe * (n - 1)) for x in q["cp95"]],
                         "expected_pairs_at_0.005": 0.005 * fe * f["pairs"],
                         "expected_pairs_calibrated": q["rate"] * n}
        mapping[repo] = row
    out["mapping_per_pr_moment"] = mapping
    print(json.dumps({"inflight": inflight, "pooled_q": out["pooled_per_admitted_pr"], "mapping": mapping}, indent=1))
    (EX / "analysis.json").write_text(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()

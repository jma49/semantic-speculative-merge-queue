"""Apply the pre-registered repository selection rule to the screening ledger (no API calls).

Reads data/calibration/screening/screening.json and the thresholds in the protocol's "screening" block, prints the
eligibility table and the selected list. With --check, fails unless the protocol's frozen "repositories" list equals
the rule's outcome.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.calibration.common import PROTOCOL  # noqa: E402

LEDGER = ROOT / PROTOCOL["screening"]["ledger"]


def eligible(row, s):
    reasons = []
    g = row.get("oct_merge_groups")
    if not g or g < s["min_october_merge_groups"]:
        reasons.append(f"merge groups {g} < {s['min_october_merge_groups']}")
    elif g > s["max_october_merge_groups"]:
        reasons.append(f"merge groups {g} > {s['max_october_merge_groups']}")
    if row.get("day_cap_hit"):
        reasons.append("a day exceeded the 1000-run list cap")
    m = row.get("oct_median_run_minutes")
    if g and (m is None or m < s["min_median_run_minutes"]):
        reasons.append(f"median run {m} min < {s['min_median_run_minutes']}")
    if g and row.get("log_probe_status") != 200:
        reasons.append(f"log probe {row.get('log_probe_status')}")
    return reasons


def select(rows, s):
    by = {r["repo"]: r for r in rows}
    chosen = [by[a] for a in s["anchors"]]
    pool = sorted((r for r in rows if r["repo"] not in s["anchors"] and not eligible(r, s)),
                  key=lambda r: (-r["stars"], r["repo"]))
    langs = {r["language"] for r in chosen}
    owners = {r["repo"].split("/")[0].lower() for r in chosen}
    for r in pool:
        if len(chosen) == 6:
            break
        if r["language"] not in langs and r["repo"].split("/")[0].lower() not in owners:
            chosen.append(r)
            langs.add(r["language"])
            owners.add(r["repo"].split("/")[0].lower())
    for r in pool:
        if len(chosen) == 6:
            break
        if r not in chosen and r["repo"].split("/")[0].lower() not in owners:
            chosen.append(r)
            owners.add(r["repo"].split("/")[0].lower())
    return chosen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    led = json.loads(LEDGER.read_text())
    s = PROTOCOL["screening"]
    rows = led["merge_queue_repositories"]
    for a in s["anchors"]:
        r = next(x for x in rows if x["repo"] == a)
        if eligible(r, s):
            print(f"note: anchor {a} would fail the rule: {eligible(r, s)}")
    print(f"frame {led['frame_size']} repositories; {len(rows)} with a merge queue on the default branch; "
          f"{sum(1 for r in rows if (r.get('oct_merge_groups') or 0) > 0)} with October merge_group runs; "
          f"{sum(1 for r in rows if not eligible(r, s))} eligible")
    for r in sorted(rows, key=lambda r: -r["stars"]):
        if (r.get("oct_merge_groups") or 0) > 0:
            why = eligible(r, s)
            print(f"  {r['repo']:45s} {r['stars']:7d} {str(r['language']):12s} groups={r.get('oct_merge_groups')}"
                  f" median_min={r.get('oct_median_run_minutes')} log={r.get('log_probe_status')}"
                  f" {'ELIGIBLE' if not why else '; '.join(why)}")
    chosen = select(rows, s)
    print("selected:")
    for r in chosen:
        print(f"  {r['repo']} ({r['language']}, {r['stars']} stars, {r.get('oct_merge_groups')} October merge groups)")
    if args.check:
        frozen = [x["repo"] for x in PROTOCOL["repositories"]]
        if frozen != [r["repo"] for r in chosen]:
            raise SystemExit(f"protocol list {frozen} differs from the rule outcome")
        print("check: protocol list equals the rule outcome")
    return chosen


if __name__ == "__main__":
    main()

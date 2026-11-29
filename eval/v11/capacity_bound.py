"""Analytical capacity of each simulated queue family (review change 7).

Notation: d mean CI job duration (min), sigma its standard deviation, K the
batch-size cap, W workers, D the speculation depth (stages in flight).

Unstacked exact-tree queues (SSMQ variants, FIFOBatchRetry, StaticBatchBisect,
BatchStop4, the no-promotion ablation). A pass commits only if the mainline has
not moved since the run started, and a commit makes every other in-flight pass
stale (it is re-dispatched, not committed). Between two commits there must
therefore be a run that started after the earlier commit and finished, so the
cycle is at least the shortest duration among the runs started in it. At most
2W - 1 runs start in one cycle (the W slots, plus one replacement for each run
that was already in flight when the cycle began), hence
E[cycle] >= d - sigma * e_(2W-1), where e_n is the expected maximum of n
standard normals (e_1 = 0). Each commit carries at most K PRs:

    mu_unstacked <= 60 K / (d - sigma e_(2W-1))   (strict, renewal argument)
    mu_unstacked ~  60 w / d                      (nominal; w = mean committed width)

W enters only through the order-statistic term: adding workers does not add
capacity in this family.

Serial queue (Bors-BatchBisect: one staging run at a time): mu <= 60 K / d.

Stacked queues (StackedBatch-*, PRediBatch-RiskGroup, FIFOOutcomeTree with
batches; StackedSingle-*, GitHubMQ-StagedGroup, SpeculativeLinear,
Aviator-DirAffected with single-PR stages). Stage i is tested on top of stages
1..i-1, so a head commit does not invalidate the stages behind it. Each
committed stage consumed one run of mean duration d on one of at most
min(W, D) concurrent stage slots (work conservation):

    mu_stacked <= 60 min(W, D) k / d,     k = K (batch stages) or 1 (single-PR stages)

Aviator lanes share one mainline: a commit in one lane makes the in-flight heads
of the other lanes stale, so the lanes do not add capacity beyond one train of
depth D; its entry is an approximation, not a proof.

All bounds ignore failures. With faults, failed runs consume slots without
committing and (in stacked queues) cancel every stage behind the failing one,
so simulated service rates fall below the bounds; the harness reports both.
"""
from math import erf, exp, pi, sqrt, fsum

UNSTACKED = ("SSMQ", "SSMQ-NoCone", "FIFOBatchRetry", "StaticBatchBisect", "Beheshtian-BatchStop4",
             "SSMQ-FilteredCone", "FilteredCone-NoOverlapPromotion")
SERIAL = ("Bors-BatchBisect",)
STACKED_BATCH = ("StackedBatch-FIFO", "StackedBatch-FilteredCone", "PRediBatch-RiskGroup", "FIFOOutcomeTree")
STACKED_SINGLE = ("StackedSingle-FIFO", "StackedSingle-FilteredCone", "GitHubMQ-StagedGroup",
                  "SpeculativeLinear", "Aviator-DirAffected")
FAMILY = {**{s: "unstacked" for s in UNSTACKED}, **{s: "serial" for s in SERIAL},
          **{s: "stacked_batch" for s in STACKED_BATCH}, **{s: "stacked_single" for s in STACKED_SINGLE}}


def expected_max_normal(n, steps=4000, lo=-8.0, hi=8.0):
    """E[max of n iid N(0,1)] by composite Simpson integration (deterministic)."""
    if n <= 1:
        return 0.0
    h = (hi - lo) / steps
    terms = []
    for i in range(steps + 1):
        x = lo + i * h
        density = n * exp(-0.5 * x * x) / sqrt(2 * pi) * (0.5 * (1 + erf(x / sqrt(2)))) ** (n - 1)
        weight = 1 if i in (0, steps) else (4 if i % 2 else 2)
        terms.append(weight * x * density)
    return fsum(terms) * h / 3


def bound(strategy, d, sigma, K, W, D, width=None):
    """Capacity in merged PRs per hour.

    Returns {'family', 'nominal', 'strict', 'width_adjusted'}: nominal uses
    full width (K or 1) and mean duration; strict adds the order-statistic
    correction for unstacked queues (equal to nominal otherwise);
    width_adjusted replaces K by a measured mean committed width when given."""
    family = FAMILY[strategy]
    if family == "unstacked":
        k, slots, cycle = K, 1, d - sigma * expected_max_normal(2 * W - 1)
    elif family == "serial":
        k, slots, cycle = K, 1, d
    elif family == "stacked_batch":
        k, slots, cycle = K, min(W, D), d
    else:
        k, slots, cycle = 1, min(W, D), d
    out = {"family": family, "nominal": 60.0 * slots * k / d, "strict": 60.0 * slots * k / cycle}
    out["width_adjusted"] = 60.0 * slots * width / d if width is not None else None
    return out

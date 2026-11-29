"""Exact and closed-form interval estimators, heterogeneity statistics and Cohen's kappa (stdlib only).

Written for byte-identical results on Python 3.9 and 3.11: only math.fsum/lgamma/log/exp/sqrt, fixed iteration
counts, no statistics module, no dict-order dependence.
"""
from __future__ import annotations

import math
import random
from typing import Dict, List, Optional, Sequence, Tuple

Z95 = 1.959963984540054


def _logpmf_binom(i: int, n: int, p: float) -> float:
    if p <= 0.0:
        return 0.0 if i == 0 else -math.inf
    if p >= 1.0:
        return 0.0 if i == n else -math.inf
    return (math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
            + i * math.log(p) + (n - i) * math.log1p(-p))


def binom_cdf(k: int, n: int, p: float) -> float:
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    return min(1.0, math.fsum(math.exp(_logpmf_binom(i, n, p)) for i in range(k + 1)))


def _bisect(f, lo: float, hi: float, iters: int = 200) -> float:
    """Root of a monotone predicate boundary: f(lo) True, f(hi) False."""
    for _ in range(iters):
        mid = (lo + hi) / 2.0
        if f(mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def clopper_pearson(k: int, n: int, conf: float = 0.95) -> Tuple[float, float]:
    if n <= 0:
        return (0.0, 1.0)
    a = 1.0 - conf
    lo = 0.0 if k == 0 else _bisect(lambda p: 1.0 - binom_cdf(k - 1, n, p) < a / 2, 0.0, 1.0)
    hi = 1.0 if k == n else _bisect(lambda p: binom_cdf(k, n, p) > a / 2, 0.0, 1.0)
    return (lo, hi)


def wilson(k: int, n: int, z: float = Z95) -> Tuple[float, float]:
    if n <= 0:
        return (0.0, 1.0)
    p = k / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def poisson_cdf(k: int, mu: float) -> float:
    if k < 0:
        return 0.0
    if mu <= 0:
        return 1.0
    return min(1.0, math.fsum(math.exp(-mu + i * math.log(mu) - math.lgamma(i + 1)) for i in range(k + 1)))


def garwood(k: int, conf: float = 0.95) -> Tuple[float, float]:
    """Exact Poisson interval for a count k (on the count scale)."""
    a = 1.0 - conf
    hi_bound = max(10.0, 10.0 * (k + 10))
    lo = 0.0 if k == 0 else _bisect(lambda m: 1.0 - poisson_cdf(k - 1, m) < a / 2, 0.0, hi_bound)
    hi = _bisect(lambda m: poisson_cdf(k, m) > a / 2, 0.0, hi_bound)
    return (lo, hi)


def proportion(k: int, n: int) -> Dict:
    return {"k": k, "n": n, "rate": (k / n) if n else None, "cp95": list(clopper_pearson(k, n)),
            "wilson95": list(wilson(k, n))}


def pair_rate(k: int, u: int) -> Dict:
    lo, hi = garwood(k)
    return {"k": k, "n": u, "rate": (k / u) if u else None, "cp95": list(clopper_pearson(k, u)),
            "garwood95": [lo / u, hi / u] if u else None}


def gammaincc(a: float, x: float) -> float:
    """Regularized upper incomplete gamma Q(a, x) (series / Lentz continued fraction, fixed iterations)."""
    if x <= 0:
        return 1.0
    if x < a + 1.0:
        term = total = 1.0 / a
        ap = a
        for _ in range(500):
            ap += 1.0
            term *= x / ap
            total += term
        return max(0.0, 1.0 - total * math.exp(-x + a * math.log(x) - math.lgamma(a)))
    tiny = 1e-300
    b = x + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b
    h = d
    for i in range(1, 500):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        d = tiny if abs(d) < tiny else d
        c = b + an / c
        c = tiny if abs(c) < tiny else c
        d = 1.0 / d
        h *= d * c
    return min(1.0, math.exp(-x + a * math.log(x) - math.lgamma(a)) * h)


def heterogeneity(ks: Sequence[int], ns: Sequence[int]) -> Dict:
    """Pearson chi-square on the 2 x R table, its p-value, I^2, and DerSimonian-Laird on the logit scale."""
    R = len(ks)
    K, N = sum(ks), sum(ns)
    out: Dict = {"repositories": R}
    if R < 2 or N == 0 or K in (0, N):
        out.update({"chi2": None, "df": R - 1, "p_value": None, "I2": None})
    else:
        p = K / N
        chi = math.fsum(((k - n * p) ** 2) / (n * p) + (((n - k) - n * (1 - p)) ** 2) / (n * (1 - p))
                        for k, n in zip(ks, ns) if n > 0)
        df = sum(1 for n in ns if n > 0) - 1
        out.update({"chi2": chi, "df": df, "p_value": gammaincc(df / 2.0, chi / 2.0) if df > 0 else None,
                    "I2": max(0.0, (chi - df) / chi) if chi > 0 else 0.0})
    cc = 0.5 if any(k == 0 or k == n for k, n in zip(ks, ns)) else 0.0
    ys, vs = [], []
    for k, n in zip(ks, ns):
        if n <= 0:
            continue
        a, b = k + cc, n - k + cc
        if a <= 0 or b <= 0:
            continue
        ys.append(math.log(a / b))
        vs.append(1.0 / a + 1.0 / b)
    if len(ys) >= 2:
        w = [1.0 / v for v in vs]
        sw = math.fsum(w)
        ybar = math.fsum(wi * yi for wi, yi in zip(w, ys)) / sw
        q = math.fsum(wi * (yi - ybar) ** 2 for wi, yi in zip(w, ys))
        denom = sw - math.fsum(wi * wi for wi in w) / sw
        tau2 = max(0.0, (q - (len(ys) - 1)) / denom) if denom > 0 else 0.0
        ws = [1.0 / (v + tau2) for v in vs]
        mu = math.fsum(wi * yi for wi, yi in zip(ws, ys)) / math.fsum(ws)
        se = math.sqrt(1.0 / math.fsum(ws))
        expit = lambda t: 1.0 / (1.0 + math.exp(-t))  # noqa: E731
        out["random_effects"] = {"method": "DerSimonian-Laird, logit scale", "continuity_correction": cc,
                                 "Q_logit": q, "tau2": tau2, "rate": expit(mu),
                                 "ci95": [expit(mu - Z95 * se), expit(mu + Z95 * se)]}
    else:
        out["random_effects"] = None
    return out


def cohen_kappa(a: Sequence[str], b: Sequence[str], categories: Sequence[str]) -> Optional[float]:
    n = len(a)
    if n == 0:
        return None
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    pe = math.fsum((sum(1 for x in a if x == c) / n) * (sum(1 for y in b if y == c) / n) for c in categories)
    if pe >= 1.0:
        return None
    return (po - pe) / (1.0 - pe)


def kappa_bootstrap(a: List[str], b: List[str], categories: Sequence[str], draws: int, seed: int) -> Dict:
    rng = random.Random(seed)
    n = len(a)
    vals = []
    for _ in range(draws):
        idx = [rng.randrange(n) for _ in range(n)]
        k = cohen_kappa([a[i] for i in idx], [b[i] for i in idx], categories)
        if k is not None:
            vals.append(k)
    vals.sort()
    if not vals:
        return {"ci95": None, "valid_draws": 0}
    lo = vals[int(math.floor(0.025 * (len(vals) - 1)))]
    hi = vals[int(math.ceil(0.975 * (len(vals) - 1)))]
    return {"ci95": [lo, hi], "valid_draws": len(vals)}

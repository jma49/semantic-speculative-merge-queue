"""Shared simulation, loading and sealing helpers for the generalization experiments.

Nothing here changes a sealed engine. `simulate` mirrors
eval/tree_faults/engine.py:run_tree but builds each policy from a thin
subclass that (a) records every commit and resolution, and (b) can feed the
retry gate and suspect ranker a cone map different from the packing cones.
With the default arguments its metrics equal run_tree's exactly
(tests/test_v11_common.py).

Loaders are generic: any data/traces-format file (150-PR evaluation streams)
or data/warmup_expansion-format file (chronological cohorts) can be named by
its file stem, so new repositories are added by dropping a file and passing
its stem on the command line.
"""
from dataclasses import replace
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
import json
from math import fsum
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
for _path in (ROOT, ROOT / "src"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from eval.baselines_v8.engine import (  # noqa: E402
    ALL_V8_STRATEGIES, V7_CONTROL_STRATEGIES, FilteredConeGraph, _PR_FIELDS, _V8Simulation,
    load_trace_with_warmup,
)
from eval.tree_faults.engine import (  # noqa: E402
    NO_PROMOTION, STACKED, STRATEGIES, StackedExperiment, WithoutOverlapPromotion, tree_truth,
)
from eval.tree_faults.harness import CONDITIONS as TREE_CONDITIONS  # noqa: E402
from eval.warmup_expansion.fast_graph import FastDependencyGraph  # noqa: E402
from ssmq.models import PRRecord  # noqa: E402
from ssmq.simulator import _Simulation, _validate  # noqa: E402

SEEDS = list(range(1001, 1021))
NOMINAL = TREE_CONDITIONS["nominal"]          # candidate-tree faults, pair rate 0.005
DEFAULT_RATES = (0.005, 0.001, 0.0003)        # existing setting + exploratory calibration band
PLACEMENTS = {
    # parametric: pairs sampled among unfiltered-cone overlaps (uses the predictor graph)
    "parametric": {},
    # predictor-independent placements
    "directory_proxy": {"ground_truth_mode": "independent_eval_coupling", "risk_correlation": 0.0},
    "uniform": {"ground_truth_mode": "uniform_pairs", "risk_correlation": 0.0},
}
TRACE_ALIASES = {"kubernetes": "kubernetes_kubernetes", "typescript": "microsoft_TypeScript",
                 "nextjs": "vercel_next_js"}
COHORT_ALIASES = {"kubernetes": "kubernetes_kubernetes", "typescript": "microsoft_TypeScript",
                  "nextjs": "vercel_next.js"}
DEFAULT_REPOS = ("kubernetes", "typescript", "nextjs")
BASELINE_ARRIVALS_PER_HR = 6.0


def config(placement="parametric", rate=0.005, velocity=5.0, base=NOMINAL, **extra):
    return replace(base, semantic_conflict_prob=rate, velocity_multiplier=velocity,
                   **PLACEMENTS[placement], **extra)


# ---------------------------------------------------------------- loaders
def trace_path(name):
    return ROOT / "data/traces" / f"{TRACE_ALIASES.get(name, name)}.json"


def cohort_path(name):
    return ROOT / "data/warmup_expansion" / f"{COHORT_ALIASES.get(name, name)}.json"


_TRACE_CACHE = {}


def load_trace_repo(name):
    """150-PR evaluation stream with a 50-PR warm-up, identical to the sealed v10 runs."""
    if name not in _TRACE_CACHE:
        _TRACE_CACHE[name] = load_trace_with_warmup(trace_path(name))
    return _TRACE_CACHE[name]


def trace_rate(name, warmup_fraction=NOMINAL.warmup_fraction):
    """Observed merge rate (PRs/h) of the evaluation suffix; same formula as eval/load_sweep."""
    rows = json.loads(trace_path(name).read_text())
    times = sorted(datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")) for r in rows)
    suffix = times[int(len(times) * warmup_fraction):]
    return (len(suffix) - 1) / ((suffix[-1] - suffix[0]).total_seconds() / 3600)


def load_multiplier(load, name):
    """'trace' restores the repository's observed rate; 'xK' multiplies the 6 PRs/h baseline."""
    if load == "trace":
        return trace_rate(name) / BASELINE_ARRIVALS_PER_HR
    return float(load[1:])


def _dated(path):
    rows = json.loads(path.read_text())
    if len({r["number"] for r in rows}) != len(rows):
        raise ValueError(f"{path.name}: duplicate PR numbers")
    return sorted(((datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")),
                    PRRecord(**{**{k: v for k, v in r.items() if k in _PR_FIELDS},
                                "files": tuple(r["files"])})) for r in rows),
                  key=lambda item: (item[0], item[1].number))


_COHORT_CACHE = {}


def load_cohort(name, horizon, suffix=250, per_hour=BASELINE_ARRIVALS_PER_HR):
    """Fixed last-`suffix` evaluation PRs; warm-up = the `horizon` PRs immediately before.

    Identical to eval/warmup_expansion/harness.py:load for its three cohorts, but
    accepts any cohort file with at least suffix + horizon PRs. Returns
    (graph, warm-up PRs, evaluation records)."""
    key = (name, horizon, suffix, per_hour)
    if key not in _COHORT_CACHE:
        dated = _dated(cohort_path(name))
        if len(dated) < suffix + horizon:
            raise ValueError(f"{name}: {len(dated)} PRs < suffix {suffix} + warm-up {horizon}")
        warm, evaluation = dated[-(suffix + horizon):-suffix], dated[-suffix:]
        warm_prs = tuple(pr for _, pr in warm)
        graph = FastDependencyGraph(warm_prs)
        start = evaluation[0][0]
        span = (evaluation[-1][0] - start).total_seconds()
        target = (len(evaluation) - 1) * 60.0 / per_hour
        records = [replace(pr, arrival_min=((t - start).total_seconds() / span if span else 0.) * target,
                           impact_cone=frozenset(graph.impact_cone(pr.files)),
                           risk_score=graph.risk_score(pr)) for t, pr in evaluation]
        _COHORT_CACHE[key] = (graph, warm_prs, records)
    return _COHORT_CACHE[key]


# ---------------------------------------------------------------- instrumented simulation
class _Instrumented:
    """Mixin: commit/resolution log and optional retry-gate/ranker cone inputs.

    _failure_risk and _rank_suspects are verbatim copies of the sealed engine
    methods (identical in ssmq.simulator._Simulation and _V8Simulation) with
    `self.cones` replaced by `self.gate_cones`; gate_cones defaults to the
    packing cones, which reproduces the sealed behaviour exactly."""

    gate_cones = None

    def _setup_log(self):
        self.commit_log = []
        self.reject_log = []
        self.retries = {"single": 0, "multi": 0}

    def _should_rerun(self, job):
        granted = super()._should_rerun(job)
        if granted:
            self.retries["single" if len(job.members) == 1 else "multi"] += 1
        return granted

    def _merge(self, run, members):
        super()._merge(run, members)
        self.commit_log.append((self.now, tuple(members)))

    def _reject(self, number):
        before = (self.rejected_defective, self.rejected_persistent_conflict, self.false_rejections)
        super()._reject(number)
        after = (self.rejected_defective, self.rejected_persistent_conflict, self.false_rejections)
        cause = ("defective", "persistent_conflict", "false")[[a != b for a, b in zip(before, after)].index(True)]
        self.reject_log.append((self.now, number, cause))

    def _failure_risk(self, members):
        from math import prod
        cones = self.gate_cones if self.gate_cones is not None else self.cones
        clean = prod(1 - self.defect_risk[number] for number in members)
        overlap_count = sum(not cones[first].isdisjoint(cones[second])
                            for first, second in combinations(members, 2))
        return 1 - clean * (1 - self.config.scheduler_conflict_prior) ** overlap_count

    def _rank_suspects(self, members, culprits):
        from random import Random
        from ssmq.simulator import _key
        cones = self.gate_cones if self.gate_cones is not None else self.cones
        rng = Random(_key(self.seed, "blame", *sorted(members)))
        ranking = sorted(members, key=lambda number: (self.records[number].risk_score,
                                                      len(cones[number]), rng.random()),
                         reverse=True)
        if culprits:
            culprit = rng.choice(culprits)
            ranking.remove(culprit)
            draw = rng.random()
            if draw < self.config.blame_top1_acc:
                rank = 0
            elif draw < self.config.blame_top2_acc or len(members) == 2:
                rank = 1
            else:
                rank = rng.randrange(2, len(members))
            ranking.insert(rank, culprit)
        return tuple(ranking)


def _mix(cls, cache={}):
    if cls not in cache:
        cache[cls] = type("Instrumented" + cls.__name__, (_Instrumented, cls), {})
    return cache[cls]


def build(graph, cone_graph, records, strategy, cfg, seed, truth=None, gate_cones=None):
    """Construct (not run) a policy exactly as run_tree does.

    cone_graph: any object with impact_cone(files) (the filtered-cone predictor
    of the sealed runs, or a swept predictor). gate_cones: optional
    {pr: cone} map for the retry gate and ranker; 'packing' keeps the policy's
    own packing cones (the sealed behaviour)."""
    records = list(records)
    _validate(cfg, records)
    if strategy in STACKED:
        sim = _mix(StackedExperiment)(graph, records, "PRediBatch-RiskGroup", cfg, seed)
        sim.single = strategy.startswith("StackedSingle-")
        sim.filtering = strategy.endswith("-FilteredCone")
        sim.cones = {pr.number: cone_graph.impact_cone(pr.files) for pr in records}
    elif strategy == NO_PROMOTION:
        sim = _mix(WithoutOverlapPromotion)(graph, records, "SSMQ-FilteredCone", cfg, seed, cone_graph)
    elif strategy in V7_CONTROL_STRATEGIES:
        sim = _mix(_Simulation)(graph, records, strategy, cfg, seed)
    elif strategy in ALL_V8_STRATEGIES:
        sim = _mix(_V8Simulation)(graph, records, strategy, cfg, seed, cone_graph)
    else:
        raise ValueError(f"Unknown strategy {strategy}")
    sim.truth = tree_truth(sim.truth if truth is None else truth)
    sim.gate_cones = gate_cones
    sim._setup_log()
    return sim


def finish(sim, strategy):
    """Run with the same safety and accounting checks as run_tree."""
    metrics = sim.run()
    if sim.truth.offenders(frozenset(sim.merged_mainline)) or metrics.escaped_defects:
        raise RuntimeError(f"Unsafe merge under {strategy}")
    if metrics.merged_prs + metrics.rejected_prs != len(sim.records):
        raise RuntimeError(f"Incomplete accounting under {strategy}")
    if not metrics.merged_prs:
        raise ValueError("P95 and compute/merge undefined in an empty survivor set")
    return replace(metrics, strategy=strategy)


def simulate(graph, cone_graph, records, strategy, cfg, seed, truth=None, gate_cones=None):
    sim = build(graph, cone_graph, records, strategy, cfg, seed, truth, gate_cones)
    return finish(sim, strategy), sim


def commit_stats(sim):
    """Distinct commits, their mean width, and the backlogged service rate.

    service_rate_prs_per_hr = PRs merged after the first commit divided by the
    time from the first to the last commit (requires >= 2 commits)."""
    log = sim.commit_log
    widths = [len(m) for _, m in log]
    out = {"commits": len(log), "mean_commit_width": fsum(widths) / len(widths) if widths else 0.0}
    if len(log) >= 2 and log[-1][0] > log[0][0]:
        out["service_rate_prs_per_hr"] = 60.0 * fsum(widths[1:]) / (log[-1][0] - log[0][0])
    else:
        out["service_rate_prs_per_hr"] = None
    return out


def mean(values):
    values = list(values)
    return fsum(values) / len(values)


# ---------------------------------------------------------------- sealing
REQUIRED = ("run_id", "timestamp_utc", "git_commit", "harness_sha256", "dataset_sha256",
            "command", "seeds", "artifact_sha256")


def encoded(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def compact(rows):
    """One JSON object per line; used for large row sets stored gzip-compressed."""
    return "".join(json.dumps(r, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"
                   for r in rows).encode()


def gz(blob):
    import gzip
    return gzip.compress(blob, compresslevel=9, mtime=0)


def gunzip(path):
    import gzip
    return gzip.decompress(Path(path).read_bytes())


def read_rows(run_dir):
    run_dir = Path(run_dir)
    if (run_dir / "metrics.json").exists():
        return json.loads((run_dir / "metrics.json").read_text())
    return [json.loads(line) for line in gunzip(run_dir / "metrics.jsonl.gz").decode().splitlines()]


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def rel(path):
    return Path(path).resolve().relative_to(ROOT).as_posix()


def common_inputs():
    """Engine code every simulation run here depends on."""
    return [*sorted((ROOT / "src/ssmq").glob("*.py")), *sorted((ROOT / "eval/tree_faults").glob("*.py")),
            *(ROOT / "eval/baselines_v8" / n for n in ("__init__.py", "engine.py", "export_v8_baselines.py",
                                                     "harness_v8_baselines.py", "specs.py")),
            ROOT / "eval/warmup_expansion/fast_graph.py", ROOT / "eval/warmup_expansion/__init__.py",
            ROOT / "eval/v11/__init__.py", ROOT / "eval/v11/common.py"]


def _git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None


def require_committed(paths):
    """Sealed runs must be produced by committed code: refuse if any input is modified or untracked."""
    names = [rel(p) for p in paths]
    status = _git("status", "--porcelain", "--", *names)
    if status is None:
        return "anonymous-reproduction"
    if status.strip():
        raise RuntimeError("Commit the experiment code and inputs before sealing:\n" + status)
    return _git("rev-parse", "HEAD").strip()


def seal(run_dir, outputs, inputs, *, command, seeds, meta, data_prefixes=("data/", "runs/"),
         artifact="metrics.json", artifact_bytes=None, allow_dirty=False):
    """Write outputs and a manifest atomically into a new runs/<run_id> directory.

    outputs: {file name: bytes}. Compressed outputs may carry an
    'uncompressed_sha256' entry in meta['uncompressed_sha256'] so their content
    can be checked independently of the compressor build."""
    run_dir = Path(run_dir)
    if run_dir.exists():
        raise FileExistsError(run_dir)
    inputs = sorted({Path(p).resolve() for p in inputs})
    commit = _git("rev-parse", "HEAD")
    commit = commit.strip() if commit else "anonymous-reproduction"
    if not allow_dirty:
        commit = require_committed(inputs)
    hashes = {rel(p): digest(p) for p in inputs}
    data_keys = sorted(k for k in hashes if k.startswith(tuple(data_prefixes)))
    run_dir.parent.mkdir(parents=True, exist_ok=True)
    import tempfile
    with tempfile.TemporaryDirectory(dir=run_dir.parent) as tmp:
        stage = Path(tmp) / run_dir.name
        stage.mkdir()
        for name, blob in outputs.items():
            (stage / name).write_bytes(blob)
        manifest = {
            "schema_version": "11.0", "run_id": run_dir.name, "experiment": run_dir.name,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(), "git_commit": commit,
            "python_version": platform.python_version(), "platform": platform.platform(),
            "command": command,
            "harness_sha256": sha256("".join(k + hashes[k] for k in sorted(hashes)
                                             if k not in data_keys).encode()).hexdigest(),
            "dataset_sha256": sha256("".join(k + hashes[k] for k in data_keys).encode()).hexdigest(),
            "artifact_file": artifact,
            "artifact_sha256": sha256(outputs[artifact] if artifact_bytes is None else artifact_bytes).hexdigest(),
            "seeds": seeds,
            "inputs": hashes, "outputs": {n: sha256(b).hexdigest() for n, b in outputs.items()},
            **meta}
        (stage / "manifest.json").write_bytes(encoded(manifest))
        stage.rename(run_dir)
    return manifest


def check_manifest(run_dir):
    """Verify required fields, input hashes, output hashes and the artifact hash.

    A gzip artifact is checked on its decompressed bytes, so the check does
    not depend on the zlib build that wrote it."""
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text())
    artifact = manifest.get("artifact_file", "metrics.json")
    missing = [k for k in REQUIRED if manifest.get(k) in (None, "")]
    if missing:
        raise ValueError(f"{run_dir.name}: manifest lacks {missing}")
    for name, hashed in manifest["inputs"].items():
        if digest(ROOT / name) != hashed:
            raise ValueError(f"{run_dir.name}: input changed since sealing: {name}")
    for name, hashed in manifest["outputs"].items():
        if digest(run_dir / name) != hashed:
            raise ValueError(f"{run_dir.name}: output hash mismatch: {name}")
    blob = gunzip(run_dir / artifact) if artifact.endswith(".gz") else (run_dir / artifact).read_bytes()
    if sha256(blob).hexdigest() != manifest["artifact_sha256"]:
        raise ValueError(f"{run_dir.name}: artifact_sha256 mismatch")
    return manifest


# ---------------------------------------------------------------- experiment driver
class Experiment:
    """Declarative harness: grid -> cells -> rows -> summary, sealed or verified.

    Subclasses set: default_run, command, description and implement
    grid(params), cell(spec) -> {"rows": [...], "extra": [...]},
    key(row), summarize(rows, params) and inputs(params). Optional hooks:
    consistency(rows, params) -> int (cells checked against sealed runs),
    extra_outputs(extra, params) -> ({name: bytes}, meta) and
    verify_extra(run_dir, rows, manifest)."""

    default_run = None
    compress_rows = False      # store rows as metrics.jsonl.gz (large grids)
    command = None
    description = None
    parameter_defaults = {}

    def grid(self, params):
        raise NotImplementedError

    def cell(self, spec):
        raise NotImplementedError

    def key(self, row):
        raise NotImplementedError

    def expected_keys(self, params):
        raise NotImplementedError

    def summarize(self, rows, params):
        raise NotImplementedError

    def inputs(self, params):
        raise NotImplementedError

    def consistency(self, rows, params):
        return 0

    def extra_outputs(self, extra, params):
        return {}, {}

    def verify_extra(self, run_dir, rows, manifest, resimulated_extra=None):
        return ""

    def row_bytes(self, rows):
        return compact(rows) if self.compress_rows else encoded(rows)

    def compute(self, params, jobs):
        from concurrent.futures import ProcessPoolExecutor
        specs = self.grid(params)
        rows, extra = [], []
        with ProcessPoolExecutor(jobs) as pool:
            for out in pool.map(self.cell, specs, chunksize=max(1, len(specs) // (jobs * 16) or 1)):
                rows.extend(out["rows"])
                extra.extend(out.get("extra", ()))
        return rows, extra

    def verify(self, run_dir, resimulate=False, jobs=8):
        manifest = check_manifest(run_dir)
        params = manifest["parameters"]
        rows = read_rows(run_dir)
        keys = sorted(self.key(r) for r in rows)
        if keys != sorted(self.expected_keys(params)):
            raise ValueError(f"{Path(run_dir).name}: missing or duplicated cells")
        if manifest["record_count"] != len(rows):
            raise ValueError("record_count mismatch")
        if (Path(run_dir) / "summary.json").read_bytes() != encoded(self.summarize(rows, params)):
            raise ValueError(f"{Path(run_dir).name}: summary regeneration mismatch")
        checked = self.consistency(rows, params)
        note = self.verify_extra(run_dir, rows, manifest)
        message = f"Verified {Path(run_dir).name}: {len(rows)} cells, summary regenerated"
        if checked:
            message += f", {checked} cells equal to earlier sealed runs"
        if note:
            message += f", {note}"
        if resimulate:
            fresh, extra = self.compute(params, jobs)
            fresh.sort(key=self.key)
            if self.row_bytes(fresh) != self.row_bytes(rows):
                raise ValueError(f"{Path(run_dir).name}: re-simulation differs from sealed metrics")
            self.verify_extra(run_dir, rows, manifest, resimulated_extra=extra)
            message += "; full re-simulation identical"
        print(message + ".")

    def parse(self, argv=None):
        import argparse
        parser = argparse.ArgumentParser(description=self.description)
        parser.add_argument("--run-id", default=self.default_run,
                            help="new run directory name under runs/ (use a new id for a rerun with other parameters)")
        parser.add_argument("--verify-only", action="store_true",
                            help="check hashes, cell grid, regenerated summary and cross-run consistency")
        parser.add_argument("--resimulate", action="store_true",
                            help="with --verify-only: also re-run every cell and compare byte for byte")
        parser.add_argument("--jobs", type=int, default=8)
        parser.add_argument("--allow-dirty", action="store_true",
                            help="seal even if inputs are uncommitted (development only)")
        for name, value in self.parameter_defaults.items():
            kind = type(value[0]) if isinstance(value, (list, tuple)) and value else type(value)
            if isinstance(value, (list, tuple)):
                parser.add_argument("--" + name.replace("_", "-"), nargs="+", type=kind, default=list(value))
            else:
                parser.add_argument("--" + name.replace("_", "-"), type=kind, default=value)
        return parser.parse_args(argv)

    def main(self, argv=None):
        args = self.parse(argv)
        run_dir = ROOT / "runs" / args.run_id
        if args.verify_only:
            self.verify(run_dir, args.resimulate, args.jobs)
            return
        params = {name: getattr(args, name) for name in self.parameter_defaults}
        if run_dir.exists():
            raise FileExistsError(run_dir)
        rows, extra = self.compute(params, args.jobs)
        rows.sort(key=self.key)
        checked = self.consistency(rows, params)
        artifact = "metrics.jsonl.gz" if self.compress_rows else "metrics.json"
        raw = self.row_bytes(rows)
        outputs = {artifact: gz(raw) if self.compress_rows else raw,
                   "summary.json": encoded(self.summarize(rows, params))}
        more, meta = self.extra_outputs(extra, params)
        outputs.update(more)
        manifest = seal(run_dir, outputs, self.inputs(params), command=self.command, seeds=SEEDS,
                        meta={"parameters": params, "record_count": len(rows),
                              "consistency_cells_checked": checked, **meta},
                        artifact=artifact, artifact_bytes=raw, allow_dirty=args.allow_dirty)
        print(f"Sealed {manifest['run_id']}: {len(rows)} cells; {checked} consistency cells checked.")

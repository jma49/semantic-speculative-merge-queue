"""Resumable, rate-limit-aware GitHub client for the pre-registered interaction-rate calibration (stdlib only).

Every successful response is written to an on-disk cache keyed by the SHA-256 of the request, so an interrupted
fetch resumes without repeating calls. The cache lives outside the repository (default ~/.cache/ssmq_calibration,
override with SSMQ_CAL_CACHE). The token comes from GITHUB_TOKEN/GH_TOKEN or `gh auth token`; it is sent only to
api.github.com. Job-log downloads follow GitHub's redirect manually and fetch the signed storage URL without the
Authorization header.

Rate limits: before each call the client checks the last seen X-RateLimit-Remaining for that resource and sleeps
until X-RateLimit-Reset when fewer than RESERVE calls remain. Secondary limits (403/429 with Retry-After) back off.
"""
from __future__ import annotations

import gzip
import http.client
import hashlib
import json
import os
import subprocess
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

API = "https://api.github.com"
RESERVE = 150
UA = "ssmq-calibration/1.0"
CACHE = Path(os.environ.get("SSMQ_CAL_CACHE", str(Path.home() / ".cache/ssmq_calibration")))
_TOKEN: Optional[str] = None
_LIMITS: Dict[str, Tuple[int, int]] = {}
STATS = {"rest": 0, "graphql": 0, "log": 0, "cache_hits": 0}


def token() -> str:
    global _TOKEN
    if _TOKEN is None:
        _TOKEN = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or
                  subprocess.check_output(["gh", "auth", "token"], text=True)).strip()
    return _TOKEN


def _key(*parts: str) -> Path:
    h = hashlib.sha256("\x00".join(parts).encode()).hexdigest()
    return CACHE / h[:2] / (h + ".json.gz")


def _cache_get(path: Path):
    if path.exists():
        STATS["cache_hits"] += 1
        return json.loads(gzip.decompress(path.read_bytes()))
    return None


def _cache_put(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp%d" % threading.get_ident())
    tmp.write_bytes(gzip.compress(json.dumps(obj, sort_keys=True).encode(), mtime=0))
    tmp.replace(path)


def _throttle(resource: str) -> None:
    remaining, reset = _LIMITS.get(resource, (RESERVE + 1, 0))
    if remaining <= RESERVE:
        wait = max(0, reset - int(time.time())) + 5
        print(f"[gh] {resource} remaining={remaining}; sleeping {wait}s until reset", flush=True)
        time.sleep(wait)
        _LIMITS[resource] = (RESERVE + 1, 0)


def _note(headers, default: str) -> None:
    res = headers.get("x-ratelimit-resource", default)
    if headers.get("x-ratelimit-remaining") is not None:
        _LIMITS[res] = (int(headers["x-ratelimit-remaining"]), int(headers.get("x-ratelimit-reset", "0")))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        return None


def _open(req, opener=None, timeout=120):
    return (opener.open(req, timeout=timeout) if opener else urllib.request.urlopen(req, timeout=timeout))


def rest(path: str, query: Optional[Dict[str, Any]] = None, *, cache: bool = True, resource: str = "core",
         allow_status=(), retries: int = 8) -> Any:
    """GET a REST path; returns parsed JSON (or {"_status": code} for an allowed error status)."""
    url = path if path.startswith("http") else f"{API}/{path.lstrip('/')}"
    if query:
        url += "?" + urllib.parse.urlencode(sorted((k, str(v)) for k, v in query.items()))
    ck = _key("rest", url)
    if cache:
        hit = _cache_get(ck)
        if hit is not None:
            return hit
    delay = 2
    for attempt in range(retries):
        _throttle(resource)
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": UA,
                                                   "X-GitHub-Api-Version": "2022-11-28",
                                                   "Authorization": f"Bearer {token()}"})
        try:
            with _open(req) as resp:
                STATS["rest"] += 1
                _note({k.lower(): v for k, v in resp.headers.items()}, resource)
                body = json.loads(resp.read().decode())
                if cache:
                    _cache_put(ck, body)
                return body
        except urllib.error.HTTPError as exc:
            h = {k.lower(): v for k, v in exc.headers.items()}
            _note(h, resource)
            if exc.code in allow_status:
                body = {"_status": exc.code}
                if cache:
                    _cache_put(ck, body)
                return body
            if exc.code in (403, 429) and ("retry-after" in h or h.get("x-ratelimit-remaining") == "0"):
                wait = int(h.get("retry-after") or max(1, int(h.get("x-ratelimit-reset", "0")) - int(time.time())))
                time.sleep(min(wait + 2, 3700))
                continue
            if exc.code >= 500:
                time.sleep(delay)
                delay = min(delay * 2, 120)
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException):
            time.sleep(delay)
            delay = min(delay * 2, 120)
    raise RuntimeError(f"REST failed after retries: {url}")


def rest_pages(path: str, query: Dict[str, Any], item_key: Optional[str] = None, max_pages: int = 400,
               per_page: int = 100, retries: int = 8):
    """Page through a REST list with page/per_page; returns (items, total_count or None, pages)."""
    items, total, page = [], None, 1
    while page <= max_pages:
        body = rest(path, {**query, "per_page": per_page, "page": page}, retries=retries)
        chunk = body.get(item_key, []) if item_key else body
        if item_key:
            total = body.get("total_count", total)
        items.extend(chunk)
        if len(chunk) < per_page or (total is not None and len(items) >= total):
            return items, total, page
        page += 1
    raise RuntimeError(f"pagination cap reached: {path}")


def graphql(query: str, variables: Optional[Dict[str, Any]] = None, *, cache: bool = True) -> Dict[str, Any]:
    variables = variables or {}
    ck = _key("graphql", query, json.dumps(variables, sort_keys=True))
    if cache:
        hit = _cache_get(ck)
        if hit is not None:
            return hit
    payload = json.dumps({"query": query, "variables": variables}).encode()
    delay = 2
    for attempt in range(8):
        _throttle("graphql")
        req = urllib.request.Request(f"{API}/graphql", data=payload, method="POST",
                                     headers={"Content-Type": "application/json", "User-Agent": UA,
                                              "Authorization": f"Bearer {token()}"})
        try:
            with _open(req) as resp:
                STATS["graphql"] += 1
                _note({k.lower(): v for k, v in resp.headers.items()}, "graphql")
                body = json.loads(resp.read().decode())
        except urllib.error.HTTPError as exc:
            h = {k.lower(): v for k, v in exc.headers.items()}
            _note(h, "graphql")
            if exc.code in (403, 429) or exc.code >= 500:
                wait = int(h.get("retry-after") or delay)
                time.sleep(min(wait + 1, 3700))
                delay = min(delay * 2, 120)
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException):
            time.sleep(delay)
            delay = min(delay * 2, 120)
            continue
        if body.get("errors"):
            kinds = {e.get("type") for e in body["errors"]}
            if kinds & {"RATE_LIMITED", "SERVICE_UNAVAILABLE"} or any("timeout" in str(e).lower() for e in body["errors"]):
                time.sleep(delay)
                delay = min(delay * 2, 120)
                continue
            if body.get("data") is None:
                raise RuntimeError(json.dumps(body["errors"])[:800])
        data = body.get("data") or {}
        if cache:
            _cache_put(ck, data)
        return data
    raise RuntimeError("GraphQL failed after retries")


def job_log(repo: str, job_id: int) -> Tuple[Optional[bytes], int, str]:
    """Download a job log. Returns (bytes or None, http status, public log URL). Raw bytes are cached gzipped."""
    url = f"{API}/repos/{repo}/actions/jobs/{job_id}/logs"
    public = f"https://github.com/{repo}/actions/runs/job/{job_id}"
    ck = _key("log", url)
    if ck.exists():
        STATS["cache_hits"] += 1
        meta = json.loads(gzip.decompress(ck.read_bytes()))
        raw = ck.with_suffix(".bin")
        return (gzip.decompress(raw.read_bytes()) if raw.exists() else None), meta["status"], public
    opener = urllib.request.build_opener(NoRedirect)
    status, data, delay = 0, None, 2
    for attempt in range(6):
        _throttle("core")
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": UA,
                                                   "Authorization": f"Bearer {token()}"})
        try:
            with _open(req, opener) as resp:
                status, data = resp.status, resp.read()
                break
        except urllib.error.HTTPError as exc:
            h = {k.lower(): v for k, v in exc.headers.items()}
            _note(h, "core")
            STATS["log"] += 1
            if exc.code in (301, 302, 303, 307, 308) and h.get("location"):
                try:
                    with urllib.request.urlopen(urllib.request.Request(h["location"], headers={"User-Agent": UA}),
                                                timeout=300) as resp:
                        status, data = resp.status, resp.read()
                    break
                except urllib.error.HTTPError as blob_exc:  # storage answered: record its status
                    if blob_exc.code >= 500:
                        time.sleep(delay)
                        delay *= 2
                        continue
                    status = 1000 + blob_exc.code  # 1xxx = storage status after a valid redirect
                    break
                except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException):
                    time.sleep(delay)
                    delay *= 2
                    continue
            if exc.code in (403, 429) and ("retry-after" in h or h.get("x-ratelimit-remaining") == "0"):
                time.sleep(min(int(h.get("retry-after") or 60) + 2, 3700))
                continue
            if exc.code >= 500:
                time.sleep(delay)
                delay *= 2
                continue
            status = exc.code
            break
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException):
            time.sleep(delay)
            delay *= 2
    ck.parent.mkdir(parents=True, exist_ok=True)
    if data is not None:
        ck.with_suffix(".bin").write_bytes(gzip.compress(data, mtime=0))
    _cache_put(ck, {"status": status})
    return data, status, public


def det_gzip(data: bytes) -> bytes:
    """Gzip with a fixed header (mtime 0, XFL 2, OS 255) so the bytes do not depend on the Python version.

    Python 3.11 routes gzip.compress(mtime=0) through zlib's own header writer, which sets a different OS byte than
    3.9; writing the header by hand keeps the archive byte-identical across versions (same zlib build)."""
    comp = zlib.compressobj(9, zlib.DEFLATED, -zlib.MAX_WBITS)
    body = comp.compress(data) + comp.flush()
    return (b"\x1f\x8b\x08\x00\x00\x00\x00\x00\x02\xff" + body +
            (zlib.crc32(data) & 0xFFFFFFFF).to_bytes(4, "little") + (len(data) & 0xFFFFFFFF).to_bytes(4, "little"))


def write_json_gz(path: Path, obj) -> str:
    """Deterministic gzip JSON (sorted keys, compact, mtime 0). Returns the SHA-256 of the file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    blob = det_gzip(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode())
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(blob)
    tmp.replace(path)
    return hashlib.sha256(blob).hexdigest()


def read_json_gz(path: Path):
    return json.loads(gzip.decompress(Path(path).read_bytes()))

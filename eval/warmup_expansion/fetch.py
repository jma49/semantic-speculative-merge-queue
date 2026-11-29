"""Enumerate the preregistered GitHub search cohort and validate its complete paths."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "protocol.json").read_text())
OUT = HERE.parents[1] / "data/warmup_expansion"
SEARCH = """
query($q:String!, $after:String) {
  search(query:$q, type:ISSUE, first:100, after:$after) {
    issueCount pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest { id number mergedAt } }
  }
}"""
DETAIL = """
query($ids:[ID!]!) {
  nodes(ids:$ids) { ... on PullRequest {
    id number createdAt mergedAt baseRefName changedFiles additions deletions
    files(first:100) { nodes { path } pageInfo { hasNextPage endCursor } }
  }}
}"""
MORE = """
query($id:ID!, $after:String!) {
  node(id:$id) { ... on PullRequest {
    files(first:100, after:$after) { nodes { path } pageInfo { hasNextPage endCursor } }
  }}
}"""


def graphql(query, **variables):
    payload = json.dumps({"query":query, "variables":variables})
    for attempt in range(5):
        proc = subprocess.run(["gh","api","graphql","--input","-"], input=payload,
                              capture_output=True, text=True, timeout=100)
        if proc.returncode == 0:
            obj = json.loads(proc.stdout)
            if "errors" not in obj:
                return obj["data"]
        if attempt < 4:
            time.sleep(2 ** attempt)
    raise RuntimeError(proc.stderr[-500:] or proc.stdout[:500])


MERGE = """
query($id:ID!) { node(id:$id) { ... on PullRequest { mergeCommit { oid parents(first:2) { nodes { oid } } } } } }"""


def recover_paths(repo, pr_id, cache):
    """GitHub APIs list at most 3000 files; diff the merge commit against its first parent."""
    commit = graphql(MERGE, id=pr_id)["node"]["mergeCommit"]
    oid, parent = commit["oid"], commit["parents"]["nodes"][0]["oid"]
    git = cache / "git" / repo.replace("/", "_")
    if not git.exists():
        subprocess.run(["git", "init", "-q", "--bare", str(git)], check=True)
    for key, value in (("remote.origin.url", f"https://github.com/{repo}.git"),
                       ("remote.origin.promisor", "true"),
                       ("remote.origin.partialclonefilter", "blob:none"),
                       ("core.repositoryformatversion", "1"), ("extensions.partialclone", "origin")):
        subprocess.run(["git", "-C", str(git), "config", key, value], check=True)
    subprocess.run(["git", "-C", str(git), "fetch", "-q", "--filter=blob:none", "--depth=2",
                    "origin", oid], check=True, timeout=1800)
    # GitHub lists a renamed file once under its new path. Git's default
    # similarity rename detection (limit 1000; exact renames beyond it)
    # reproduced GitHub's changedFiles on every recovered PR; the count check
    # below still fails closed on any disagreement.
    out = subprocess.run(["git", "-C", str(git), "-c", "diff.renameLimit=1000", "diff", "--name-only",
                          "-M", parent, oid], check=True, capture_output=True, text=True).stdout
    return [line for line in out.splitlines() if line], oid


def enumerate_range(repo, start, end, ledger):
    query = f"repo:{repo} is:pr is:merged merged:{start}..{end} sort:created-asc"
    after = None
    rows = []
    pages = 0
    while True:
        page = graphql(SEARCH, q=query, after=after)["search"]
        pages += 1
        if page["issueCount"] > 900:
            middle = start + (end - start) // 2
            if start == end:
                raise RuntimeError(f"Unsplittable day: {query}")
            return (enumerate_range(repo,start,middle,ledger)
                    + enumerate_range(repo,middle+timedelta(days=1),end,ledger))
        rows.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    if len(rows) != page["issueCount"] or len({r["id"] for r in rows}) != len(rows):
        raise ValueError(f"Incomplete search pagination: {repo}, {start}, {end}")
    if any(not start <= date.fromisoformat(r["mergedAt"][:10]) <= end for r in rows):
        raise ValueError("Date selection error")
    ledger.append({"from":str(start),"through":str(end),"count":len(rows),"pages":pages,
                   "matches":[[r["number"],r["mergedAt"]] for r in rows]})
    return rows


def save(path,obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,separators=(",",":"))+"\n")
    tmp.replace(path)


def fetch_repo(repo, cache):
    stem = repo.replace("/","_")
    directory = cache / stem
    directory.mkdir(parents=True,exist_ok=True)
    cohort_path = directory / "cohort.json"
    if cohort_path.exists():
        cohort,ledger=json.loads(cohort_path.read_text())
    else:
        all_rows = []
        end = date.fromisoformat(SPEC["cutoff_utc_inclusive"][:10])
        ledger = []
        while len(all_rows) < 1000:
            start=end-timedelta(days=13)
            all_rows.extend(enumerate_range(repo,start,end,ledger))
            end=start-timedelta(days=1)
        cohort=sorted(all_rows,key=lambda r:(r["mergedAt"],r["number"]))[-1000:]
        save(cohort_path,[cohort,ledger])
    rows=[]
    for offset in range(0,len(cohort),20):
        batch=cohort[offset:offset+20]
        path=directory / f"batch-{offset}.json"
        if path.exists():
            rows.extend(json.loads(path.read_text()))
            continue
        group=[]
        nodes=graphql(DETAIL,ids=[r["id"] for r in batch])["nodes"]
        if len(nodes)!=len(batch):
            raise ValueError("Node lookup length mismatch")
        for ref,node in zip(batch,nodes):
            if (ref["id"],ref["mergedAt"])!=(node["id"],node["mergedAt"]):
                raise ValueError("PR identity mismatch")
            page=node["files"]
            files=[]
            while True:
                files.extend(f["path"] for f in page["nodes"])
                if not page["pageInfo"]["hasNextPage"]:
                    break
                page=graphql(MORE,id=ref["id"],after=page["pageInfo"]["endCursor"])["node"]["files"]
            recovered=None
            if len(files)==3000 and node["changedFiles"]>3000:
                files,recovered=recover_paths(repo,ref["id"],cache)
            if len(set(files))!=node["changedFiles"] or len(files)!=node["changedFiles"]:
                raise ValueError(f'{repo} #{node["number"]}: {len(files)} of {node["changedFiles"]} paths')
            group.append(dict(repo=repo,number=node["number"],merged_at=node["mergedAt"],
                              created_at=node["createdAt"],base=node["baseRefName"],additions=node["additions"],
                              deletions=node["deletions"],changed_files_count=node["changedFiles"],files=sorted(files),
                              **({"paths_recovered_from_merge_commit":recovered} if recovered else {})))
        save(path,group)
        rows.extend(group)
    save(OUT / f"{stem}.json",rows)
    save(OUT / f"{stem}.selection.json",ledger)
    print(repo,len(rows),rows[0]["merged_at"],rows[-1]["merged_at"],flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True,help="Resumable cache outside sealed input directory")
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True)
    fingerprint=sha256((HERE/"protocol.json").read_bytes()).hexdigest()[:16]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda repo:fetch_repo(repo,args.cache / fingerprint),SPEC["repositories"]))

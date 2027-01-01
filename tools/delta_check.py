#!/usr/bin/env python3
"""Delta check: learn what changed in a lane since the last look,
without re-reading the lane's history.

Usage:
    python3 tools/delta_check.py --source <git-url-or-path> \
        --repo <local clone> --lane <subdir> --checkpoint <file>

The fast path is one `git ls-remote` against the source: if HEAD has
not moved since the checkpoint, the check ends there — no fetch, no
file reads, near-zero tokens. If HEAD moved, the local clone fetches
and `git log OLD..NEW` names exactly the commits and files in the
delta; MSG-*.md files in the lane are reported as new filings. The
checkpoint (last-seen SHA + head entry id from the lane digest, when
present) is then advanced.

This is a change signal, not a verification. Whatever the delta names
still gets the lane's full seal/hash recomputation before it counts
as received, exactly as OCLP requires.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True,
                          text=True, check=True).stdout.strip()


def ls_remote_head(source):
    out = run(["git", "ls-remote", source, "HEAD"])
    return out.split()[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True,
                    help="git URL or path the lane is published at")
    ap.add_argument("--repo", required=True,
                    help="local clone used to fetch and read the delta")
    ap.add_argument("--lane", required=True,
                    help="lane subdirectory inside the repo")
    ap.add_argument("--checkpoint", required=True,
                    help="checkpoint JSON file (created if missing)")
    args = ap.parse_args()

    cp_path = Path(args.checkpoint)
    checkpoint = {}
    if cp_path.is_file():
        checkpoint = json.loads(cp_path.read_text(encoding="utf-8"))
    last_seen = checkpoint.get("last_seen_sha")

    head = ls_remote_head(args.source)
    if last_seen == head:
        print(f"STATUS: NO_CHANGE head={head[:12]}")
        return 0

    repo = args.repo
    run(["git", "fetch", "--quiet", args.source, "main"], cwd=repo)
    new_head = run(["git", "rev-parse", "FETCH_HEAD"], cwd=repo)

    if last_seen:
        log = run(["git", "log", "--format=%H %s",
                   f"{last_seen}..{new_head}"], cwd=repo)
        commits = [l for l in log.splitlines() if l.strip()]
        names = run(["git", "diff", "--name-only",
                     f"{last_seen}..{new_head}", "--", args.lane],
                    cwd=repo)
    else:
        commits = [f"{new_head} (first look — checkpoint seeded)"]
        names = run(["git", "ls-tree", "-r", "--name-only",
                     new_head, "--", args.lane], cwd=repo)
    files = [l for l in names.splitlines() if l.strip()]
    filings = [f for f in files
               if Path(f).name.startswith("MSG-") and f.endswith(".md")]

    head_id = None
    digest_file = Path(repo) / args.lane / "digest.json"
    if digest_file.is_file():
        try:
            d = json.loads(digest_file.read_text(encoding="utf-8"))
            if d.get("head"):
                head_id = d["head"]["id"]
        except Exception:
            head_id = None

    checkpoint = {"last_seen_sha": new_head, "head_entry": head_id,
                  "lane": args.lane}
    cp_path.write_text(json.dumps(checkpoint, indent=2) + "\n",
                       encoding="utf-8")

    print(f"STATUS: CHANGED {str(last_seen)[:12]} -> {new_head[:12]}")
    print(f"NEW_COMMITS: {len(commits)}")
    for c in commits:
        print(f"  {c}")
    print(f"FILES_IN_LANE: {len(files)}")
    for f in files:
        print(f"  {f}")
    print(f"FILINGS: {filings if filings else '[]'}")
    print(f"CHECKPOINT: {new_head[:12]} head_entry={head_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

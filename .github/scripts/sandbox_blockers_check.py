#!/usr/bin/env python3
"""Require `blockers` in an evidence manifest of every new sandbox/ folder.

Only folders that do not exist on the base commit are checked, so older entries are not affected.
The manifest format and the reason codes live in sdrf-skills (`sdrf-tools blockers`), which this
script calls. Run it from the root of the checkout that holds the change.
"""

from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys

HOW_TO = "see sandbox/README.md, 'Why a dataset is here'"


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True, errors="replace").stdout


def folders(ref: str) -> set[str]:
    """The sandbox/<name> folders of a commit."""
    return set(filter(None, git("ls-tree", "-z", "-d", "--name-only", ref, "sandbox/").split("\0")))


def report(command: list[str], paths: list[str]) -> dict:
    """The JSON of `sdrf-tools blockers`. Exit codes 1 and 2 mean that some manifests are missing or
    bad, which the JSON says too; anything that is not JSON is a failure of the tool."""
    proc = subprocess.run([*command, "blockers", "--json", *paths], capture_output=True, text=True)
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise SystemExit(f"error: {shlex.join(command)} blockers failed ({proc.returncode}): "
                         f"{proc.stderr.strip()[-500:]}") from None


def problems(folder: str, result: dict) -> list[str]:
    def inside(paths) -> list[str]:
        return sorted(p for p in paths if p.startswith(folder + "/"))

    found = [f"{p}: {result['invalid'][p][0]}" for p in inside(result["invalid"])]
    found += [f"{p}: cannot read: {result['unreadable'][p]}" for p in inside(result["unreadable"])]
    if not found and not inside(item["path"] for item in result["files"]):
        found.append("no evidence manifest (*.evidence.json) with a `blockers` list")
    return found


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", required=True, help="Commit the change is compared with")
    ap.add_argument("--command", default=f"{shlex.quote(sys.executable)} -m tools",
                    help="How to run sdrf-tools (default: python -m tools)")
    ap.add_argument("--count", action="store_true", help="Only print how many new folders there are")
    args = ap.parse_args(argv)

    new = sorted(folders("HEAD") - folders(git("merge-base", args.base, "HEAD").strip()))
    if args.count:
        print(len(new))
        return 0
    if not new:
        print("No new sandbox folder.")
        return 0
    result = report(shlex.split(args.command), new)
    failed = 0
    for folder in new:
        found = problems(folder, result)
        failed += bool(found)
        print(f"[{'FAIL' if found else 'OK'}] {folder}" + (": " + "; ".join(found) if found else ""))
    print(f"{len(new) - failed} of {len(new)} new sandbox folder(s) say why they are blocked.")
    if failed:
        print(f"::error title=Sandbox blockers::{failed} new sandbox folder(s) without valid blockers; {HOW_TO}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

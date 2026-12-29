#!/usr/bin/env python3
"""Add the dataset folders a change touches to a sparse checkout.

The workflows check out only `.github`: the whole corpus is several GB and took most of every
job's time. This adds the folders of the datasets/ and sandbox/ paths that differ between a base
commit and HEAD, then makes sure every one of those paths that exists in HEAD is really on disk.
A file left out must fail the job: the gates would otherwise take it for absent and pass it.

Usage (from the repository root): sparse_add_changed.py <base commit>
"""

from __future__ import annotations

import os
import subprocess
import sys

ROOTS = ("datasets", "sandbox")


def changed(base: str) -> list[tuple[str, str]]:
    out = subprocess.run(["git", "diff", "-z", "--name-status", "--no-renames", base, "HEAD", "--", *ROOTS],
                         check=True, capture_output=True).stdout
    tokens = [os.fsdecode(t) for t in out.split(b"\0")[:-1]]
    return list(zip(tokens[::2], tokens[1::2]))


def folder(path: str) -> str:
    """datasets/<name> for anything inside it. For a file directly in datasets/, a folder that does
    not exist: cone mode then checks out the files beside it, not the whole of datasets/."""
    parts = path.split("/")
    return "/".join(parts[:2]) if len(parts) > 2 else f"{parts[0]}/.top-level-files"


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        raise SystemExit(__doc__)
    entries = changed(argv[0])
    folders = sorted({folder(path) for _, path in entries})
    if folders:
        subprocess.run(["git", "sparse-checkout", "add", "--stdin"], check=True,
                       input=b"".join(os.fsencode(f) + b"\n" for f in folders))
    missing = [path for status, path in entries if status != "D" and not os.path.lexists(path)]
    for path in missing:
        print(f"::error::not checked out: {path!r}")
    print(f"Checked out {len(folders)} dataset folder(s).")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

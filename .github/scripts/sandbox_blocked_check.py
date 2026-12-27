#!/usr/bin/env python3
"""Require a BLOCKED.md with a reason code in every new sandbox/ folder.

Only folders that do not exist on the base commit are checked, so entries that
predate the rule are not affected. See CONTRIBUTING.md, "Sandbox entries".
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys

REASONS = {
    "no-sample-map": "runs cannot be assigned to samples",
    "no-channel-map": "label channels (TMT, iTRAQ, SILAC) cannot be assigned to samples",
    "replicates-unknown": "biological or technical replicates cannot be established",
    "metadata-missing": "a required value has no source (enzyme, organism part, ...)",
    "files-missing": "the deposit lacks the data files the SDRF would list",
    "not-ms-proteomics": "not a mass spectrometry proteomics study",
    "duplicate": "the same runs or study are already annotated",
    "failed-review": "the independent review did not pass",
    "validation-error": "parse_sdrf or a corpus rule rejects the file",
    "other": "none of the above; explain in the text",
}

# The two header lines have to be near the top, where a reader looks first.
HEADER_LINES = 10


def check_text(text: str) -> list[str]:
    """Return the problems with the header of one BLOCKED.md."""
    head = text.lstrip("\ufeff").splitlines()[:HEADER_LINES]
    values: dict[str, str] = {}
    for line in head:
        m = re.match(r"(Reason|Unblock):(.*)$", line.rstrip())
        if m:
            values.setdefault(m.group(1), m.group(2).strip())
    problems = []
    codes = [c.strip() for c in values.get("Reason", "").split(",") if c.strip()]
    if not codes:
        problems.append(f"no 'Reason: <code>' line in the first {HEADER_LINES} lines")
    for code in codes:
        if code not in REASONS:
            problems.append(f"unknown reason code '{code}'")
    if not values.get("Unblock"):
        problems.append(f"no 'Unblock: <what is needed>' line in the first {HEADER_LINES} lines")
    return problems


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True,
                          text=True, errors="replace").stdout


def exists(ref: str, path: str) -> bool:
    return subprocess.run(["git", "cat-file", "-e", f"{ref}:{path}"],
                          capture_output=True).returncode == 0


def new_folders(base: str, head: str) -> list[str]:
    """sandbox/<name> folders that this change creates."""
    changed = git("diff", "--name-only", "--no-renames", "-z", f"{base}...{head}", "--", "sandbox")
    folders = set()
    for path in changed.split("\0"):
        parts = path.split("/")
        if len(parts) > 2 and parts[0] == "sandbox":
            folders.add(f"sandbox/{parts[1]}")
    return sorted(f for f in folders if exists(head, f) and not exists(base, f))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", required=True)
    ap.add_argument("--head", default="HEAD")
    args = ap.parse_args(argv)

    folders = new_folders(args.base, args.head)
    failed = 0
    for folder in folders:
        path = f"{folder}/BLOCKED.md"
        problems = check_text(git("show", f"{args.head}:{path}")) if exists(args.head, path) \
            else ["BLOCKED.md is missing"]
        failed += bool(problems)
        print(f"[{'FAIL' if problems else 'OK'}] {folder}" +
              (": " + "; ".join(problems) if problems else ""))
    print(f"{len(folders) - failed}/{len(folders)} new sandbox folders have a valid BLOCKED.md")
    if failed:
        print("Allowed reason codes: " + ", ".join(REASONS))
        print('See CONTRIBUTING.md, "Sandbox entries".')
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

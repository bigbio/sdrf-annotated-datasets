"""Emit validator arguments from declared templates without losing duplicate columns.

A declaration is read the way sdrf-pipelines reads it (SDRFMetadata._parse_name_version_format):
key/value pairs in any order and case, separated by ';' or ',' ('NT=human;VV=v1.1.0',
'nt=human,version=1.1.0'), the older 'name vX.Y.Z' form ('human v1.1.0', still in about a hundred
files of this repository), or a bare name. An empty cell, 'not available' or 'not applicable' declares
no template. Any other value is an error, so a typo is reported instead of passed on as a template.
"""
import csv
import re
import sys
from pathlib import Path

_NAME = re.compile(r"[a-z][a-z0-9-]*")
_VERSION = re.compile(r"v?[0-9]+(?:\.[0-9]+)*(?:[-+][0-9A-Za-z.-]+)?")
_NO_TEMPLATE = {"", "not available", "not applicable"}


def declared_name(value):
    """The template name a comment[sdrf template] cell declares, or None if it declares none."""
    v = value.strip()
    if v.lower() in _NO_TEMPLATE:
        return None
    pairs = {}
    for part in re.split(r"[;,]", v):
        if "=" in part:
            key, _, val = part.partition("=")
            pairs[key.strip().lower()] = val.strip()
    version = None
    if pairs:
        name = pairs.get("nt", "")
        version = pairs.get("vv", pairs.get("version"))
    elif " v" in v:
        name, _, version = v.rpartition(" v")
        version = "v" + version
    else:
        name = v
    name = name.strip().lower()
    if not _NAME.fullmatch(name) or (version is not None and not _VERSION.fullmatch(version.strip())):
        raise ValueError(f"Invalid template declaration: {value!r}")
    return name


def template_args(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        header = next(rows)
        indices = [i for i, name in enumerate(header) if name.strip().lower() == "comment[sdrf template]"]
        declared = set()
        for row in rows:
            if not row:
                continue
            for i in indices:
                name = declared_name(row[i] if i < len(row) else "")
                if name:
                    declared.add(name)
    if not declared:
        declared.add("affinity-proteomics" if Path(path).name.startswith("PAD") else "ms-proteomics")
    return [arg for name in sorted(declared) for arg in ("-t", name)]


if __name__ == "__main__":
    print("\n".join(template_args(sys.argv[1])))

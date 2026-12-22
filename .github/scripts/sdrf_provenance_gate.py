#!/usr/bin/env python3
"""Require an evidence manifest and a provenance record with every SDRF a pull request changes.

From now on, a PR that adds or modifies ``datasets/**/<stem>.sdrf.tsv`` ships two files next to
it: ``<stem>.evidence.json`` (the sources and claims behind the annotation) and
``<stem>.provenance.json`` (the append-only history of the file: who produced it, who reviewed
it, which findings were fixed). Without them a curated SDRF says nothing about how it came
about, and the history is lost once the producing checkout is gone. SDRFs already on main are
not affected until a PR changes them.

The checks themselves live in sdrf-skills (`sdrf-tools provenance check`), which this
repository does not vendor; this script decides which files to check and collects the results.
A stem is checked when the PR adds, modifies or changes the type of its SDRF, or adds, modifies,
changes the type of or deletes one of its sidecars while the SDRF stays. An SDRF or sidecar must
be a regular file at head: a symbolic link or anything else fails, whatever git status it has.
For each such stem it runs::

    python -m tools provenance check <sdrf> --record <stem>.provenance.json
        --evidence <stem>.evidence.json --require-review [--base-sdrf B] [--base-record R] --json

The base copies come from --base-dir, which holds base-branch versions at their repository
paths (see `paths`): with them the check requires an update to append to the published record
instead of rewriting it. The published SDRF is looked up under both lowercase suffixes and under
every SDRF path of the stem the PR touches (suffixes match in any letter case), independently of
the head path, so a rename between .sdrf.tsv and .sdrf keeps its published record; a stem with
two SDRFs on the base is ambiguous and fails, and so does a stem whose base has a provenance
record but no SDRF found (the record would otherwise be checked as new, and could be rewritten).
A deleted SDRF must take its sidecars with it.
sandbox/ is ignored.
A passing SDRF whose PR adds a person's manual-edit that no review entry covers is noted (and
gets a ::notice with --annotations): the PR's review is that edit's review.

Usage:
  sdrf_provenance_gate.py count --name-status FILE
      Print how many dataset SDRFs and sidecars the PR adds, modifies, deletes or changes the
      type of (or otherwise reports).
  sdrf_provenance_gate.py paths --name-status FILE [--null]
      Print the SDRF and sidecar paths whose base versions the check needs, one per line
      (NUL-terminated with --null).
  sdrf_provenance_gate.py check --name-status FILE --base-dir DIR [--command CMD]
                                [--summary FILE] [--annotations] [--json FILE]
      Run the checks; exit 1 when any stem fails.

--name-status is `git diff --name-status --no-renames --diff-filter=AMDT` output of the PR's
three-dot diff. A dataset path with any other status fails the gate instead of being dropped.
The workflow passes `-z` output, so that no path is lost to git's quoting; the line format is
read too, with C-quoted paths unquoted. --command replaces the `python -m tools` prefix (tests).
--summary defaults to $GITHUB_STEP_SUMMARY. Standard library only, like the other gate scripts.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import stat
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SDRF_SUFFIXES = (".sdrf.tsv", ".sdrf")
EVIDENCE_SUFFIX = ".evidence.json"
RECORD_SUFFIX = ".provenance.json"
SIDECAR_SUFFIXES = (EVIDENCE_SUFFIX, RECORD_SUFFIX)
#: Statuses the gate handles. T (type change, e.g. a regular file replaced by a symbolic link) is
#: checked like M. --no-renames keeps R and C out; `_records` still splits them into A and D.
STATUS = {"A", "M", "D", "T"}
HOW_TO = ("produce the sidecars with sdrf-skills (`sdrf-tools provenance append`; "
          "see CONTRIBUTING.md, 'Evidence and provenance files')")
CORRECTING = "CONTRIBUTING.md, 'Correcting a dataset'"
PARALLEL = "CONTRIBUTING.md, 'Another PR changed the same dataset'"
#: Part of the check's problem when a PR's record does not continue main's current record.
STALE_RECORD = "the published record changed since this PR branched"


# --- stem selection -------------------------------------------------------------------------------

def _split(path: str) -> tuple[str, str] | None:
    """``datasets/PXD1/PXD1-tmt.sdrf.tsv`` -> (``datasets/PXD1/PXD1-tmt``, ``.sdrf.tsv``)."""
    for suffix in SDRF_SUFFIXES + SIDECAR_SUFFIXES:
        if path.lower().endswith(suffix) and len(path) > len(suffix):
            return path[: -len(suffix)], suffix
    return None


_ESCAPES = {"a": 7, "b": 8, "t": 9, "n": 10, "v": 11, "f": 12, "r": 13, '"': 34, "\\": 92}


def _unquote(path: str) -> str:
    """Undo git's C-style quoting (``"a\\"b.sdrf.tsv"``), which git applies to a path with a
    double quote, a backslash or a control character even with core.quotepath=off. Octal
    escapes are UTF-8 bytes."""
    if len(path) < 2 or not (path.startswith('"') and path.endswith('"')):
        return path
    body, out, i = path[1:-1], bytearray(), 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body):
            nxt = body[i + 1]
            octal = body[i + 1:i + 4]
            if len(octal) == 3 and all(c in "01234567" for c in octal):
                out.append(int(octal, 8) & 0xFF)
                i += 4
                continue
            if nxt in _ESCAPES:
                out.append(_ESCAPES[nxt])
                i += 2
                continue
        out += ch.encode("utf-8")
        i += 1
    return out.decode("utf-8", errors="surrogateescape")


def _records(text: str) -> list[tuple[str, str]]:
    """(status, path) pairs from `git diff --name-status`, NUL-separated (-z) or one per line."""
    if "\0" in text:
        tokens = text.split("\0")
        records, i = [], 0
        while i + 1 < len(tokens):
            status = tokens[i]
            if status[:1] in ("R", "C"):  # only without --no-renames: old path, then new path
                if i + 2 < len(tokens):
                    records.append(("A", tokens[i + 2]))
                    if status[0] == "R":
                        records.append(("D", tokens[i + 1]))
                i += 3
                continue
            records.append((status, tokens[i + 1]))
            i += 2
        return records
    records = []
    # LF only: str.splitlines() also splits at U+2028, U+0085 and others, which git leaves in a path.
    for line in text.split("\n"):
        # A hand-written CRLF file: git's line format quotes a CR inside a path, so a bare one ends the line.
        parts = line.removesuffix("\r").split("\t")
        if len(parts) == 3 and parts[0][:1] in ("R", "C"):
            records.append(("A", _unquote(parts[2])))
            if parts[0][0] == "R":
                records.append(("D", _unquote(parts[1])))
        elif len(parts) == 2:
            records.append((parts[0], _unquote(parts[1])))
    return records


def read_name_status(text: str) -> list[tuple[str, str]]:
    """(status, path) for dataset SDRFs and sidecars; sandbox/ and other paths are dropped. A status
    outside STATUS is kept, so that `run_gate` fails it instead of letting the path through."""
    return [(status, path) for status, path in _records(text)
            if path.startswith("datasets/") and _split(path)]


def _lexists(path: Path) -> bool:
    """Whether anything is at `path`, a dangling symbolic link included (Path.exists follows links)."""
    try:
        os.lstat(path)
    except OSError:
        return False
    return True


def _not_regular(path: Path) -> str | None:
    """What `path` is when it exists but is not a regular file (without following a symbolic link)."""
    try:
        mode = os.lstat(path).st_mode
    except OSError:
        return None
    if stat.S_ISREG(mode):
        return None
    if stat.S_ISLNK(mode):
        return "a symbolic link"
    return "a directory" if stat.S_ISDIR(mode) else "not a regular file"


@dataclass
class Stem:
    """One SDRF and its sidecars, by repository path without suffix."""
    base: str
    sdrf: str | None = None          # the SDRF path at head, or the deleted path
    sdrf_status: str | None = None   # A, M, D or T when the PR changed the SDRF itself
    #: Every SDRF path of the stem the PR touches (deleted ones included), as spelled.
    sdrf_paths: list[str] = field(default_factory=list)
    sidecars: dict[str, str] = field(default_factory=dict)  # path -> status

    @property
    def evidence(self) -> str:
        return self.base + EVIDENCE_SUFFIX

    @property
    def record(self) -> str:
        return self.base + RECORD_SUFFIX


def collect_stems(entries: list[tuple[str, str]], root: Path) -> list[Stem]:
    """Group changed paths by stem; find the SDRF at head for stems where only a sidecar changed."""
    stems: dict[str, Stem] = {}
    for status, path in entries:
        if status not in STATUS:
            continue  # run_gate fails it
        split = _split(path)
        assert split is not None  # read_name_status keeps only paths that split
        base, suffix = split
        stem = stems.setdefault(base, Stem(base))
        if suffix in SDRF_SUFFIXES:
            if path not in stem.sdrf_paths:
                stem.sdrf_paths.append(path)
            # A .sdrf.tsv deleted and a .sdrf added (or the reverse) is a rename: keep the head one.
            if stem.sdrf is None or stem.sdrf_status == "D":
                stem.sdrf, stem.sdrf_status = path, status
        else:
            stem.sidecars[path] = status
    for stem in stems.values():
        # Also when the PR deleted the SDRF: one under another suffix may stay (and is checked).
        if stem.sdrf is None or (stem.sdrf_status == "D" and not _lexists(root / stem.sdrf)):
            found = head_sdrfs(stem.base, root)
            if found:
                stem.sdrf, stem.sdrf_status = found[0], None  # with more than one, check_stem fails the stem
                if found[0] not in stem.sdrf_paths:
                    stem.sdrf_paths.append(found[0])
    return sorted(stems.values(), key=lambda s: s.base)


def head_sdrfs(base: str, root: Path) -> list[str]:
    """Repository paths of the SDRFs with the stem `base` at head, suffix in any letter case (git
    and the runner's file system tell X.SDRF.TSV and X.sdrf.tsv apart)."""
    folder, _, name = base.rpartition("/")
    try:
        names = os.listdir(root / folder) if folder else os.listdir(root)
    except OSError:
        return []
    found = []
    for entry in names:
        split = _split(entry)
        if split and split[0] == name and split[1] in SDRF_SUFFIXES:
            found.append(f"{folder}/{entry}" if folder else entry)
    return sorted(found)


def _sdrf_candidates(stem: Stem) -> list[str]:
    """Where the stem's published SDRF can be: both lowercase suffixes and every SDRF path the PR
    touches, as spelled (X.SDRF.TSV is not X.sdrf.tsv to git)."""
    return list(dict.fromkeys([stem.base + s for s in SDRF_SUFFIXES] + stem.sdrf_paths))


def base_paths(stems: list[Stem]) -> list[str]:
    """Paths whose base-branch copies `check` reads: the SDRF candidates of each stem (a PR may
    rename one suffix to the other, and the published one is found by what the base holds), and
    both sidecars."""
    paths = []
    for stem in stems:
        paths += _sdrf_candidates(stem) + [stem.record, stem.evidence]
    return paths


def published_sdrfs(stem: Stem, base_dir: Path) -> list[str]:
    """Repository paths of the stem's SDRFs in the base snapshot, among its candidates."""
    return [p for p in _sdrf_candidates(stem) if (base_dir / p).is_file()]


# --- check ----------------------------------------------------------------------------------------

@dataclass
class StemResult:
    sdrf: str
    record: str
    evidence: str
    action: str                      # check | deleted | orphan | unsupported
    base_sdrf: str | None = None
    #: Repository path of the published SDRF (it differs from `sdrf` after a rename).
    published_sdrf: str | None = None
    base_record: str | None = None
    entries: int = 0
    reviewed_entry: int | None = None
    #: A person's manual-edit entries this PR adds that no review entry covers, as "N by name".
    human_edits: list[str] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems

    def to_dict(self) -> dict[str, Any]:
        return {
            "sdrf": self.sdrf,
            "record": self.record,
            "evidence": self.evidence,
            "action": self.action,
            "base_sdrf": self.base_sdrf,
            "base_record": self.base_record,
            "published_sdrf": self.published_sdrf,
            "entries": self.entries,
            "reviewed_entry": self.reviewed_entry,
            "human_edits": self.human_edits,
            "ok": self.ok,
            "problems": self.problems,
        }


@dataclass
class GateReport:
    results: list[StemResult] = field(default_factory=list)

    @property
    def failed(self) -> list[StemResult]:
        return [r for r in self.results if not r.ok]

    @property
    def exit_code(self) -> int:
        return 1 if self.failed else 0

    def to_dict(self) -> dict[str, Any]:
        return {"checked": len(self.results), "failed": len(self.failed),
                "ok": not self.failed, "results": [r.to_dict() for r in self.results]}

    def render(self) -> str:
        if not self.results:
            return "Provenance gate: no dataset SDRF or sidecar changed."
        lines = []
        for r in self.results:
            if r.ok:
                lines.append(f"OK    {r.sdrf}: {_ok_detail(r)}")
            else:
                lines.append(f"FAIL  {r.sdrf}: {len(r.problems)} problem(s)")
                lines += [f"        - {p}" + (f" ({PARALLEL})" if STALE_RECORD in p else "") for p in r.problems]
        lines.append(f"Provenance gate: {len(self.results) - len(self.failed)} of {len(self.results)} "
                     f"SDRF(s) passed.")
        return "\n".join(lines)

    def markdown(self) -> str:
        if not self.results:
            return "### Provenance gate\n\nNo dataset SDRF or sidecar changed.\n"
        out = ["### Provenance gate", "",
               f"{len(self.results) - len(self.failed)} of {len(self.results)} SDRF(s) passed.", "",
               "| SDRF | Result | Details |", "| --- | --- | --- |"]
        for r in self.results:
            if r.ok:
                out.append(f"| `{r.sdrf}` | pass | {_cell(_ok_detail(r))} |")
            else:
                out.append(f"| `{r.sdrf}` | **fail** | {'<br>'.join(_cell(p) for p in r.problems)} |")
        if self.failed:
            out += ["", (f"To fix: for a new SDRF, {HOW_TO}; for a correction of a published SDRF, see "
                         f"{CORRECTING}. A maintainer can label the PR `provenance-exempt` "
                         "for bulk updates such as spec remaps.")]
            if any(STALE_RECORD in p for r in self.failed for p in r.problems):
                out += ["", f"A record that no longer continues main's: see {PARALLEL}."]
            for r in self.failed:
                if r.base_sdrf:
                    out += ["", f"Check `{r.sdrf}` locally as CI does:", "", "```bash", _local_check(r), "```"]
        return "\n".join(out) + "\n"

    def annotations(self) -> str:
        """GitHub workflow commands, so each problem shows on the file in the PR, and a notice for a
        person's correction that only this PR's review covers."""
        lines = [f"::error file={r.sdrf}::{_escape(p)}" for r in self.failed for p in r.problems]
        lines += [f"::notice file={r.sdrf}::{_escape(_human_note(r))}" for r in self.results if r.ok and r.human_edits]
        return "\n".join(lines)


def _human_note(r: StemResult) -> str:
    return (f"includes a person's correction (entries {', '.join(r.human_edits)}): "
            "this PR's review is its review")


def _local_check(r: StemResult) -> str:
    """The commands that reproduce CI's check of `r` in a checkout with an `upstream` remote."""
    lines = [f"git show upstream/main:{shlex.quote(r.published_sdrf or r.sdrf)} > /tmp/published.sdrf.tsv"]
    flags = "--base-sdrf /tmp/published.sdrf.tsv"
    if r.base_record:
        lines.append(f"git show upstream/main:{shlex.quote(r.record)} > /tmp/published.provenance.json")
        flags += " --base-record /tmp/published.provenance.json"
    lines.append(f"sdrf-tools provenance check {shlex.quote(r.sdrf)} --evidence {shlex.quote(r.evidence)} "
                 f"--require-review {flags}")
    return "\n".join(lines)


def _ok_detail(r: StemResult) -> str:
    if r.action == "deleted":
        return "deleted with its sidecars"
    detail = f"{r.entries} entr{'y' if r.entries == 1 else 'ies'}"
    if r.reviewed_entry is not None:
        detail += f", final content reviewed in entries[{r.reviewed_entry}]"
    if r.base_record:
        detail += ", appends to the published record"
    elif r.base_sdrf:
        detail += ", first record of a published SDRF"
    if r.human_edits:
        detail += "; " + _human_note(r)
    return detail


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def _escape(text: str) -> str:
    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def _run_check(sdrf: str, published: str | None, stem: Stem, root: Path, base_dir: Path,
               command: list[str], result: StemResult) -> None:
    """Run the check of `sdrf`; `published` is the base SDRF's repository path, which after a
    rename between .sdrf.tsv and .sdrf is not `sdrf`."""
    base_record = base_dir / stem.record
    args = [*command, "provenance", "check", sdrf, "--record", stem.record,
            "--evidence", stem.evidence, "--require-review"]
    if published is not None:
        base_sdrf = base_dir / published
        result.base_sdrf, result.published_sdrf = str(base_sdrf), published
        args += ["--base-sdrf", str(base_sdrf)]
        # The checker accepts a base record only with its base SDRF.
        if base_record.is_file():
            result.base_record = str(base_record)
            args += ["--base-record", str(base_record)]
    args.append("--json")
    # PYTHONSAFEPATH (Python 3.11+) keeps `python -m tools` from accidentally importing a tools/
    # directory in the checkout instead of the installed sdrf-skills package. It is no defence
    # against a PR that edits this script or the workflow: that is for CODEOWNERS and branch
    # protection on .github/.
    env = {**os.environ, "PYTHONSAFEPATH": "1"}
    try:
        proc = subprocess.run(args, cwd=root, env=env, capture_output=True, text=True, check=False)
    except OSError as exc:
        result.problems.append(f"cannot run the provenance check ({shlex.join(command)}): {exc}")
        return
    try:
        report = json.loads(proc.stdout) if proc.returncode in (0, 1) else None
    except json.JSONDecodeError:
        report = None
    if not isinstance(report, dict):
        message = (proc.stderr or proc.stdout).strip() or "no output"
        result.problems.append(f"provenance check failed with exit code {proc.returncode}: {message}")
        return
    result.entries = report.get("entries") or 0
    result.reviewed_entry = report.get("reviewed_entry")
    result.problems.extend(report.get("problems") or [])
    edits = report.get("human_edits_after_review") or []
    if edits:
        result.human_edits = _human_edits(root / stem.record, base_record if result.base_record else None, edits)
    if proc.returncode != 0 and not result.problems:
        result.problems.append(f"provenance check exited with code {proc.returncode}")


def _entries(path: Path) -> list[Any]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return []
    entries = doc.get("entries") if isinstance(doc, dict) else None
    return entries if isinstance(entries, list) else []


def _human_edits(record: Path, base_record: Path | None, edits: list[Any]) -> list[str]:
    """"N by name" for the person's edits the check reported that the published record does not
    already hold (just "N" when the name cannot be read)."""
    entries = _entries(record)
    published = len(_entries(base_record)) if base_record else 0
    found = []
    for index in edits:
        if not isinstance(index, int) or index < published:
            continue
        item = entries[index] if 0 <= index < len(entries) else None
        actor = item.get("actor") if isinstance(item, dict) else None
        name = actor.get("name") if isinstance(actor, dict) else None
        found.append(f"{index} by {name}" if isinstance(name, str) else str(index))
    return found


def _missing_problems(missing: list[str], stem: Stem, sdrf: str, published: str | None,
                      base_dir: Path) -> list[str]:
    """Why sidecars are missing and what to do, from what the base branch holds."""
    if published is not None and not any((base_dir / p).is_file() for p in (stem.record, stem.evidence)):
        listed = " ".join(shlex.quote(p) for p in missing)
        return [(f"missing {' and '.join(missing)}: if you already ran `sdrf-tools provenance append`, it wrote "
                 f"them: commit them with the SDRF (`git add {listed}`) and push. Otherwise, this corrects a "
                 f"published SDRF that has no sidecars yet; see {CORRECTING}: `sdrf-tools provenance append "
                 f"{shlex.quote(sdrf)} --step manual-edit --actor-kind human --actor-name <your-github-handle> "
                 "--role maintainer --diff-from /tmp/published.sdrf.tsv --note \"<what changed and why>; see the PR "
                 "description\"` writes both "
                 f"(/tmp/published.sdrf.tsv: `git show upstream/main:{shlex.quote(published)}` before your edit)")]
    return [(f"missing {p}: main has it; restore it with `git checkout upstream/main -- {shlex.quote(p)}` "
             "(a sidecar keeps its name)") if (base_dir / p).is_file() else f"missing {p}: {HOW_TO}"
            for p in missing]


def _not_regular_problems(paths: list[str], root: Path) -> list[str]:
    """A problem for each path that exists at head but is not a regular file."""
    problems = []
    for path in dict.fromkeys(paths):
        kind = _not_regular(root / path)
        if kind:
            problems.append(f"{path} is {kind}: a dataset SDRF and its sidecars must be regular files "
                            "committed in place; replace it with the file's content")
    return problems


def _orphan_problem(path: str, stem: Stem, root: Path) -> str:
    """A sidecar with no SDRF of its stem; when its name holds an SDRF's full name, the right name."""
    suffix = path[len(stem.base):]
    for sdrf_suffix in SDRF_SUFFIXES:
        if stem.base.lower().endswith(sdrf_suffix):
            real = stem.base[: -len(sdrf_suffix)]
            if any((root / (real + s)).is_file() for s in SDRF_SUFFIXES):
                return (f"{path} has no SDRF next to it: name it {Path(real).name}{suffix}, after the stem of "
                        "its SDRF (without .sdrf or .sdrf.tsv)")
    return (f"{path} has no SDRF next to it: a sidecar shares its SDRF's stem (<stem>.sdrf.tsv: "
            f"<stem>{RECORD_SUFFIX} and <stem>{EVIDENCE_SUFFIX})")


def check_stem(stem: Stem, root: Path, base_dir: Path, command: list[str]) -> StemResult:
    sdrf = stem.sdrf or stem.base + SDRF_SUFFIXES[0]
    if stem.sdrf_status == "D" and not _lexists(root / sdrf):
        result = StemResult(sdrf, stem.record, stem.evidence, "deleted")
        changed = [p for p, s in sorted(stem.sidecars.items()) if s != "D"]
        for leftover in dict.fromkeys([stem.record, stem.evidence, *changed]):
            if _lexists(root / leftover):
                result.problems.append(f"the SDRF is deleted but {leftover} is not: delete or move it with the SDRF")
        return result
    if stem.sdrf is None or not _lexists(root / stem.sdrf):
        changed = sorted(p for p, s in stem.sidecars.items() if s != "D")
        # Name the row after the sidecar: an SDRF path built from its stem may never have existed.
        result = StemResult(changed[0] if changed else sdrf, stem.record, stem.evidence, "orphan")
        result.problems += [_orphan_problem(path, stem, root) for path in changed]
        return result
    result = StemResult(stem.sdrf, stem.record, stem.evidence, "check")
    # X.sdrf and X.sdrf.tsv would share one record, which can describe only one of them; checking
    # just one would let the other through unchecked.
    at_head = sorted({stem.sdrf, *head_sdrfs(stem.base, root)})
    if len(at_head) > 1:
        result.problems.append(f"{' and '.join(at_head)} share the stem {stem.base}: one evidence manifest "
                               "and provenance record cannot describe both; rename or remove one")
        return result
    # Path.is_file() follows a symbolic link, which could point anywhere in the checkout (or
    # outside it); the check must see the committed content, so only regular files pass.
    changed = [p for p, s in sorted(stem.sidecars.items()) if s != "D"]
    result.problems += _not_regular_problems([stem.sdrf, stem.evidence, stem.record, *changed], root)
    if result.problems:
        return result
    # The published SDRF, under either suffix, whatever the head path is: a rename between
    # .sdrf.tsv and .sdrf still continues the published record.
    published = published_sdrfs(stem, base_dir)
    if len(published) > 1:
        result.problems.append(f"ambiguous base: main has both {' and '.join(published)} with the stem "
                               f"{stem.base}, so the published SDRF that {stem.record} continues cannot be "
                               "told; a maintainer has to remove one of them on main first")
        return result
    published_sdrf = published[0] if published else None
    if published_sdrf is None and (base_dir / stem.record).is_file():
        # Checked as new, the record could be replaced by any history; fail instead.
        result.problems.append(f"main has {stem.record} but no SDRF under the names this PR uses "
                               f"({', '.join(_sdrf_candidates(stem))}), so the published record it continues "
                               "cannot be checked; keep the published SDRF's name (or rename it in this PR), "
                               "or ask a maintainer")
        return result
    missing = [p for p in (stem.evidence, stem.record) if not _lexists(root / p)]
    if missing:
        result.problems += _missing_problems(missing, stem, stem.sdrf, published_sdrf, base_dir)
        return result
    _run_check(stem.sdrf, published_sdrf, stem, root, base_dir, command, result)
    return result


def run_gate(entries: list[tuple[str, str]], root: Path, base_dir: Path, command: list[str]) -> GateReport:
    report = GateReport()
    for status, path in entries:
        if status not in STATUS:
            split = _split(path)
            assert split is not None  # read_name_status keeps only paths that split
            stem = Stem(split[0])
            problem = (f"git reports status {status!r} for {path}, which the provenance gate does not handle "
                       f"(it takes {', '.join(sorted(STATUS))} from `git diff --no-renames`); ask a maintainer")
            report.results.append(StemResult(path, stem.record, stem.evidence, "unsupported", problems=[problem]))
    for stem in collect_stems(entries, root):
        result = check_stem(stem, root, base_dir, command)
        if result.action == "orphan" and result.ok:
            continue  # only deleted sidecars of a stem with no SDRF: nothing left to check
        report.results.append(result)
    return report


# --- command line ---------------------------------------------------------------------------------

def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command_name", required=True)
    n = sub.add_parser("count", help="Print how many dataset SDRFs and sidecars the PR changes")
    n.add_argument("--name-status", required=True)
    p = sub.add_parser("paths", help="Print the paths whose base-branch copies the check needs")
    p.add_argument("--name-status", required=True)
    p.add_argument("--root", default=".", help="Repository checkout at the PR head (default: .)")
    p.add_argument("--null", action="store_true", help="End each path with NUL instead of a newline")
    c = sub.add_parser("check", help="Check the evidence manifest and provenance record of each changed SDRF")
    c.add_argument("--name-status", required=True)
    c.add_argument("--base-dir", required=True, help="Base-branch copies at their repository paths")
    c.add_argument("--root", default=".", help="Repository checkout at the PR head (default: .)")
    c.add_argument("--command", default=None,
                   help="Command prefix for the sdrf-skills CLI (default: this Python's `-m tools`)")
    c.add_argument("--summary", default=os.environ.get("GITHUB_STEP_SUMMARY"),
                   help="Append a Markdown summary here (default: $GITHUB_STEP_SUMMARY)")
    c.add_argument("--annotations", action="store_true", help="Print ::error annotations for each problem")
    c.add_argument("--json", default=None, help="Write the results as JSON to this file")
    args = ap.parse_args(argv)

    # Bytes, not text mode, which would turn a CR in a -z path into LF.
    entries = read_name_status(Path(args.name_status).read_bytes().decode("utf-8", errors="surrogateescape"))
    if args.command_name == "count":
        print(len(entries))
        return 0
    root = Path(args.root)
    if args.command_name == "paths":
        out = sys.stdout.buffer
        for path in base_paths(collect_stems(entries, root)):
            out.write(os.fsencode(path) + (b"\0" if args.null else b"\n"))
        out.flush()
        return 0

    command = shlex.split(args.command) if args.command else [sys.executable, "-m", "tools"]
    report = run_gate(entries, root, Path(args.base_dir).resolve(), command)
    print(report.render())
    annotations = report.annotations() if args.annotations else ""
    if annotations:
        print(annotations)
    if args.summary:
        with open(args.summary, "a", encoding="utf-8") as handle:
            handle.write(report.markdown())
    if args.json:
        Path(args.json).write_text(json.dumps(report.to_dict(), indent=2) + "\n", encoding="utf-8")
    return report.exit_code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

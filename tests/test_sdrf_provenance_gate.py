"""Tests for the provenance gate: which SDRFs it checks, and how it reports the check's results.

The check itself lives in sdrf-skills and is not installed here; a fake command stands in for
`python -m tools`. It records its arguments and answers with the JSON report the real
`provenance check --json` prints.
"""

from __future__ import annotations

import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import textwrap

import pytest
from conftest import load_script


@pytest.fixture(scope="module")
def pg():
    return load_script("sdrf_provenance_gate")


FAKE = '''
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps({"args": args, "cwd": os.getcwd(),
                          "safepath": os.environ.get("PYTHONSAFEPATH")}) + "\\n")
sdrf = args[2]
mode = os.environ.get("FAKE_MODE", "ok")
if mode == "crash":
    print("error: cannot read provenance record: bad JSON", file=sys.stderr)
    sys.exit(2)
problems = [] if mode in ("ok", "human") else ["the last entry's sha256_after is not the SDRF's current digest"]
if mode == "stale":
    problems = ["the record does not start with the 5 entries of the base record (first difference at entries[4]); "
                "a record is only appended to. If the published record changed since this PR branched: keep "
                "main's sidecars and append again"]
human = mode == "human"
print(json.dumps({"sdrf": sdrf, "record": args[4], "sha256": "0" * 64, "entries": 3,
                  "reviewed_entry": None if human else 1, "human_edits_after_review": [1, 2] if human else [],
                  "published_content_only_human_edits": human, "ok": not problems, "problems": problems}))
sys.exit(1 if problems else 0)
'''


@pytest.fixture
def repo(tmp_path, monkeypatch, pg):
    """A checkout root, a base dir, a fake checker and its log."""
    root = tmp_path / "repo"
    root.mkdir()
    base = tmp_path / "base"
    base.mkdir()
    fake = tmp_path / "fake_tools.py"
    fake.write_text(FAKE, encoding="utf-8")
    log = tmp_path / "calls.jsonl"
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.delenv("FAKE_MODE", raising=False)

    class Repo:
        def __init__(self):
            self.root, self.base, self.log = root, base, log
            self.command = [sys.executable, str(fake)]

        def write(self, rel, text="x\n", where=None):
            path = (where or root) / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path

        def dataset(self, stem, sidecars=True, where=None, folder=None):
            folder = folder or stem.split("-")[0]
            self.write(f"datasets/{folder}/{stem}.sdrf.tsv", "source name\tassay name\n", where)
            if sidecars:
                self.write(f"datasets/{folder}/{stem}.evidence.json", "{}\n", where)
                self.write(f"datasets/{folder}/{stem}.provenance.json", "{}\n", where)

        def calls(self):
            if not log.exists():
                return []
            return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]

        def gate(self, name_status):
            return pg.run_gate(pg.read_name_status(name_status), root, base, self.command)

    return Repo()


def ns(*rows):
    return "\n".join(f"{status}\t{path}" for status, path in rows) + "\n"


# --- stem selection -------------------------------------------------------------------------------

def test_read_name_status_keeps_dataset_sdrfs_and_sidecars_only(pg):
    text = ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("M", "datasets/PXD1/PXD1.provenance.json"),
              ("A", "sandbox/PXD2/PXD2.sdrf.tsv"), ("A", "sandbox/PXD2/PXD2.evidence.json"),
              ("M", "README.md"), ("A", "datasets/PXD3/notes.json"), ("T", "datasets/PXD5/PXD5.sdrf.tsv"),
              ("R100", "datasets/PXD4/PXD4.sdrf.tsv\tdatasets/PXD4/PXD4.sdrf"))
    assert pg.read_name_status(text) == [("A", "datasets/PXD1/PXD1.sdrf.tsv"),
                                         ("M", "datasets/PXD1/PXD1.provenance.json"),
                                         ("T", "datasets/PXD5/PXD5.sdrf.tsv"),
                                         # without --no-renames: the new path added, the old one deleted
                                         ("A", "datasets/PXD4/PXD4.sdrf"), ("D", "datasets/PXD4/PXD4.sdrf.tsv")]


def test_a_status_the_gate_does_not_handle_fails(repo):
    repo.dataset("PXD1")
    report = repo.gate(ns(("U", "datasets/PXD1/PXD1.sdrf.tsv"), ("X", "sandbox/X/X.sdrf.tsv")))
    assert report.exit_code == 1
    (result,) = report.results
    assert result.action == "unsupported"
    assert result.problems == [("git reports status 'U' for datasets/PXD1/PXD1.sdrf.tsv, which the provenance "
                                "gate does not handle (it takes A, D, M, T from `git diff --no-renames`); "
                                "ask a maintainer")]
    assert repo.calls() == []


def test_stems_group_sdrf_and_sidecars(pg, repo):
    repo.dataset("PXD1")
    repo.dataset("PXD1-tmt", folder="PXD1")
    entries = pg.read_name_status(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"),
                                     ("A", "datasets/PXD1/PXD1.evidence.json"),
                                     ("M", "datasets/PXD1/PXD1-tmt.provenance.json")))
    stems = pg.collect_stems(entries, repo.root)
    assert [(s.base, s.sdrf, s.sdrf_status) for s in stems] == [
        ("datasets/PXD1/PXD1", "datasets/PXD1/PXD1.sdrf.tsv", "A"),
        # only the sidecar changed: the SDRF is found in the checkout
        ("datasets/PXD1/PXD1-tmt", "datasets/PXD1/PXD1-tmt.sdrf.tsv", None),
    ]


def test_sidecar_change_of_existing_sdrf_is_checked(repo):
    repo.dataset("PXD1")
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.provenance.json")))
    assert [r.sdrf for r in report.results] == ["datasets/PXD1/PXD1.sdrf.tsv"]
    assert report.exit_code == 0
    assert len(repo.calls()) == 1


def test_sandbox_is_ignored(repo):
    repo.write("sandbox/PXD2/PXD2.sdrf.tsv")
    report = repo.gate(ns(("A", "sandbox/PXD2/PXD2.sdrf.tsv")))
    assert report.results == [] and report.exit_code == 0
    assert repo.calls() == []
    assert "no dataset SDRF or sidecar changed" in report.render()


def test_deleting_sidecars_of_a_kept_sdrf_fails(repo):
    repo.dataset("PXD1", sidecars=False)
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.provenance.json"), ("D", "datasets/PXD1/PXD1.evidence.json")))
    assert report.exit_code == 1
    assert [p.split(":")[0] for p in report.results[0].problems] == [
        "missing datasets/PXD1/PXD1.evidence.json", "missing datasets/PXD1/PXD1.provenance.json"]


def test_sidecar_without_sdrf_fails(repo):
    repo.write("datasets/PXD1/PXD1-typo.evidence.json")
    report = repo.gate(ns(("A", "datasets/PXD1/PXD1-typo.evidence.json")))
    assert report.exit_code == 1
    assert "has no SDRF next to it" in report.results[0].problems[0]
    assert repo.calls() == []


# --- missing and deleted files --------------------------------------------------------------------

def test_new_sdrf_without_sidecars_fails_without_running_the_check(repo):
    repo.dataset("PXD1", sidecars=False)
    repo.write("datasets/PXD1/PXD1.evidence.json", "{}\n")
    report = repo.gate(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "datasets/PXD1/PXD1.evidence.json")))
    assert report.exit_code == 1
    (result,) = report.results
    assert len(result.problems) == 1
    assert result.problems[0].startswith("missing datasets/PXD1/PXD1.provenance.json")
    assert "sdrf-tools provenance append" in result.problems[0]
    assert repo.calls() == []


def test_deleted_sdrf_with_its_sidecars_passes(repo):
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.sdrf.tsv"), ("D", "datasets/PXD1/PXD1.evidence.json"),
                          ("D", "datasets/PXD1/PXD1.provenance.json")))
    assert report.exit_code == 0
    assert report.results[0].action == "deleted"
    assert "deleted with its sidecars" in report.render()
    assert repo.calls() == []


def test_deleted_sdrf_without_sidecars_on_main_passes(repo):
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert report.exit_code == 0


def test_deleted_sdrf_with_leftover_sidecars_fails(repo):
    repo.write("datasets/PXD1/PXD1.provenance.json")
    repo.write("datasets/PXD1/PXD1.evidence.json")
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert report.exit_code == 1
    problems = report.results[0].problems
    assert len(problems) == 2
    assert all("the SDRF is deleted but" in p for p in problems)


def test_only_sidecars_deleted_with_no_sdrf_is_ignored(repo):
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.provenance.json")))
    assert report.results == [] and report.exit_code == 0


def test_moving_to_sandbox_takes_the_sidecars(repo):
    repo.write("sandbox/PXD1/PXD1.sdrf.tsv")
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "sandbox/PXD1/PXD1.sdrf.tsv")))
    assert report.exit_code == 0


# --- the check command ----------------------------------------------------------------------------

def test_new_sdrf_runs_the_check_without_base(repo):
    repo.dataset("PXD1")
    report = repo.gate(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "datasets/PXD1/PXD1.evidence.json"),
                          ("A", "datasets/PXD1/PXD1.provenance.json")))
    assert report.exit_code == 0
    (call,) = repo.calls()
    assert call["args"] == ["provenance", "check", "datasets/PXD1/PXD1.sdrf.tsv",
                            "--record", "datasets/PXD1/PXD1.provenance.json",
                            "--evidence", "datasets/PXD1/PXD1.evidence.json", "--require-review", "--json"]
    assert call["cwd"] == str(repo.root)
    assert call["safepath"] == "1"
    result = report.results[0]
    assert (result.entries, result.reviewed_entry) == (3, 1)


def test_modified_sdrf_passes_base_sdrf_and_record(repo):
    repo.dataset("PXD1")
    repo.dataset("PXD1", where=repo.base)
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv"), ("M", "datasets/PXD1/PXD1.provenance.json")))
    assert report.exit_code == 0
    args = repo.calls()[0]["args"]
    base_sdrf = str(repo.base / "datasets/PXD1/PXD1.sdrf.tsv")
    base_record = str(repo.base / "datasets/PXD1/PXD1.provenance.json")
    assert args[args.index("--base-sdrf") + 1] == base_sdrf
    assert args[args.index("--base-record") + 1] == base_record
    assert args[-1] == "--json"
    assert "appends to the published record" in report.render()


def test_first_record_of_a_published_sdrf_passes_only_base_sdrf(repo):
    repo.dataset("PXD1")
    repo.dataset("PXD1", sidecars=False, where=repo.base)
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "datasets/PXD1/PXD1.evidence.json"),
                          ("A", "datasets/PXD1/PXD1.provenance.json")))
    args = repo.calls()[0]["args"]
    assert "--base-sdrf" in args and "--base-record" not in args
    assert "first record of a published SDRF" in report.render()


def test_check_problems_fail_the_gate(repo, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "fail")
    repo.dataset("PXD1")
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert report.exit_code == 1
    assert report.results[0].problems == ["the last entry's sha256_after is not the SDRF's current digest"]


def test_unreadable_input_fails_with_the_checker_message(repo, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "crash")
    repo.dataset("PXD1")
    report = repo.gate(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert report.exit_code == 1
    assert report.results[0].problems == [
        "provenance check failed with exit code 2: error: cannot read provenance record: bad JSON"]


def test_missing_checker_is_a_failure(pg, repo):
    repo.dataset("PXD1")
    entries = pg.read_name_status(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv")))
    report = pg.run_gate(entries, repo.root, repo.base, ["/nonexistent/sdrf-tools-binary"])
    assert report.exit_code == 1
    assert report.results[0].problems[0].startswith("cannot run the provenance check")


# --- paths, rendering, command line ---------------------------------------------------------------

def test_paths_lists_base_copies_to_snapshot(pg, repo):
    repo.dataset("PXD1")
    entries = pg.read_name_status(ns(("M", "datasets/PXD1/PXD1.provenance.json"),
                                     ("D", "datasets/PXD2/PXD2.sdrf.tsv")))
    # Both SDRF suffixes for every stem: the published one is found by what the base holds.
    assert pg.base_paths(pg.collect_stems(entries, repo.root)) == [
        "datasets/PXD1/PXD1.sdrf.tsv", "datasets/PXD1/PXD1.sdrf", "datasets/PXD1/PXD1.provenance.json",
        "datasets/PXD1/PXD1.evidence.json",
        "datasets/PXD2/PXD2.sdrf.tsv", "datasets/PXD2/PXD2.sdrf", "datasets/PXD2/PXD2.provenance.json",
        "datasets/PXD2/PXD2.evidence.json",
    ]


def test_markdown_and_annotations(repo):
    repo.dataset("PXD1")
    repo.dataset("PXD2", sidecars=False)
    report = repo.gate(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "datasets/PXD2/PXD2.sdrf.tsv")))
    md = report.markdown()
    assert "1 of 2 SDRF(s) passed." in md
    assert "| `datasets/PXD1/PXD1.sdrf.tsv` | pass | 3 entries, final content reviewed in entries[1] |" in md
    assert "| `datasets/PXD2/PXD2.sdrf.tsv` | **fail** | missing datasets/PXD2/PXD2.evidence.json" in md
    assert "provenance-exempt" in md
    text = report.render()
    assert text.splitlines()[0].startswith("OK    datasets/PXD1/PXD1.sdrf.tsv")
    assert "FAIL  datasets/PXD2/PXD2.sdrf.tsv: 2 problem(s)" in text
    assert text.endswith("Provenance gate: 1 of 2 SDRF(s) passed.")
    notes = report.annotations().splitlines()
    assert len(notes) == 2 and all(n.startswith("::error file=datasets/PXD2/PXD2.sdrf.tsv::missing") for n in notes)


def test_main_check_writes_summary_and_json_and_exits(pg, repo, tmp_path, capsys):
    repo.dataset("PXD1")
    repo.dataset("PXD2", sidecars=False)
    name_status = tmp_path / "name-status.txt"
    summary = tmp_path / "summary.md"
    out = tmp_path / "out.json"
    argv = ["check", "--name-status", str(name_status), "--base-dir", str(repo.base), "--root", str(repo.root),
            "--command", shlex.join(repo.command), "--summary", str(summary), "--json", str(out), "--annotations"]

    name_status.write_text(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv")), encoding="utf-8")
    assert pg.main(argv) == 0
    name_status.write_text(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "datasets/PXD2/PXD2.sdrf.tsv")),
                           encoding="utf-8")
    assert pg.main(argv) == 1

    printed = capsys.readouterr().out
    assert "::error file=datasets/PXD2/PXD2.sdrf.tsv::" in printed
    assert summary.read_text(encoding="utf-8").count("### Provenance gate") == 2
    data = json.loads(out.read_text(encoding="utf-8"))
    assert (data["checked"], data["failed"], data["ok"]) == (2, 1, False)


def test_main_paths_prints_one_path_per_line(pg, repo, tmp_path, capsys):
    name_status = tmp_path / "name-status.txt"
    name_status.write_text(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "sandbox/X/X.sdrf.tsv")),
                           encoding="utf-8")
    assert pg.main(["paths", "--name-status", str(name_status), "--root", str(repo.root)]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "datasets/PXD1/PXD1.sdrf.tsv", "datasets/PXD1/PXD1.sdrf", "datasets/PXD1/PXD1.provenance.json",
        "datasets/PXD1/PXD1.evidence.json"]


# --- quoted paths and NUL-separated input ---------------------------------------------------------

def test_read_name_status_reads_nul_separated_records(pg):
    text = "A\0datasets/P1/a\"b.sdrf.tsv\0M\0datasets/P1/c\\d.provenance.json\0A\0sandbox/X/X.sdrf.tsv\0"
    assert pg.read_name_status(text) == [("A", 'datasets/P1/a"b.sdrf.tsv'),
                                         ("M", "datasets/P1/c\\d.provenance.json")]


def test_read_name_status_unquotes_c_quoted_lines(pg):
    # What `git -c core.quotepath=off diff --name-status` prints for these names.
    text = ('A\t"datasets/P1/a\\"b.sdrf.tsv"\n'
            'A\t"datasets/P1/c\\\\d.sdrf.tsv"\n'
            'A\t"datasets/P1/t\\tab.sdrf.tsv"\n'
            'A\t"datasets/P1/\\303\\244.sdrf.tsv"\n')
    assert [p for _, p in pg.read_name_status(text)] == [
        'datasets/P1/a"b.sdrf.tsv', "datasets/P1/c\\d.sdrf.tsv", "datasets/P1/t\tab.sdrf.tsv",
        "datasets/P1/\u00e4.sdrf.tsv"]


def test_quoted_sdrf_without_sidecars_fails(repo):
    repo.write('datasets/P1/a"b.sdrf.tsv')
    report = repo.gate('A\t"datasets/P1/a\\"b.sdrf.tsv"\n')
    assert report.exit_code == 1
    assert report.results[0].problems[0].startswith('missing datasets/P1/a"b.evidence.json')


def test_git_diff_z_with_unusual_names_is_checked(pg, repo, tmp_path, capsys):
    """End to end with real git output: names git would quote are neither dropped nor miscounted."""
    git = shutil.which("git")
    if git is None:
        pytest.skip("git not available")
    work = tmp_path / "work"
    work.mkdir()

    def run(*args):
        return subprocess.run([git, *args], cwd=work, check=True, capture_output=True).stdout

    run("init", "-q", "-b", "main")
    run("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "base")
    (work / "datasets" / "P1").mkdir(parents=True)
    (work / "datasets" / "P1" / 'a"b.sdrf.tsv').write_text("x\n", encoding="utf-8")
    (work / "datasets" / "P1" / "c\\d.sdrf.tsv").write_text("x\n", encoding="utf-8")
    run("add", "-A")
    run("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "pr")
    out = run("diff", "-z", "--name-status", "--no-renames", "--diff-filter=AMD", "HEAD~1...HEAD")
    name_status = tmp_path / "name-status.z"
    name_status.write_bytes(out)

    assert pg.main(["count", "--name-status", str(name_status)]) == 0
    assert capsys.readouterr().out == "2\n"
    report = pg.run_gate(pg.read_name_status(out.decode("utf-8")), work, repo.base, repo.command)
    assert sorted(r.sdrf for r in report.failed) == ['datasets/P1/a"b.sdrf.tsv', "datasets/P1/c\\d.sdrf.tsv"]
    # The quoted line format reads the same paths.
    lines = run("-c", "core.quotepath=off", "diff", "--name-status", "--no-renames", "HEAD~1...HEAD")
    assert sorted(pg.read_name_status(lines.decode("utf-8"))) == sorted(pg.read_name_status(out.decode("utf-8")))


def test_main_count_prints_dataset_files_only(pg, tmp_path, capsys):
    name_status = tmp_path / "name-status.z"
    name_status.write_text("A\0datasets/P1/P1.sdrf.tsv\0A\0datasets/P1/P1.evidence.json\0"
                           "A\0sandbox/X/X.sdrf.tsv\0M\0README.md\0", encoding="utf-8")
    assert pg.main(["count", "--name-status", str(name_status)]) == 0
    assert capsys.readouterr().out == "2\n"
    name_status.write_text("", encoding="utf-8")
    assert pg.main(["count", "--name-status", str(name_status)]) == 0
    assert capsys.readouterr().out == "0\n"


def test_main_paths_null_separates_paths(pg, repo, tmp_path, capsysbinary):
    name_status = tmp_path / "name-status.z"
    name_status.write_text("A\0datasets/P1/a\nb.sdrf.tsv\0", encoding="utf-8")
    assert pg.main(["paths", "--null", "--name-status", str(name_status), "--root", str(repo.root)]) == 0
    assert capsysbinary.readouterr().out.split(b"\0")[:-1] == [
        b"datasets/P1/a\nb.sdrf.tsv", b"datasets/P1/a\nb.sdrf", b"datasets/P1/a\nb.provenance.json",
        b"datasets/P1/a\nb.evidence.json"]


# --- two SDRFs with one stem ----------------------------------------------------------------------

def test_sdrf_and_sdrf_tsv_with_one_stem_fail(repo):
    repo.dataset("P2", folder="P2")
    repo.write("datasets/P2/P2.sdrf")
    report = repo.gate(ns(("A", "datasets/P2/P2.sdrf"), ("A", "datasets/P2/P2.sdrf.tsv"),
                          ("A", "datasets/P2/P2.evidence.json"), ("A", "datasets/P2/P2.provenance.json")))
    assert report.exit_code == 1
    (result,) = report.results
    assert "datasets/P2/P2.sdrf and datasets/P2/P2.sdrf.tsv share the stem datasets/P2/P2" in result.problems[0]
    assert repo.calls() == []


def test_second_sdrf_with_the_stem_of_a_published_one_fails(repo):
    repo.dataset("P2", folder="P2")
    repo.write("datasets/P2/P2.sdrf")
    report = repo.gate(ns(("A", "datasets/P2/P2.sdrf")))
    assert report.exit_code == 1
    assert "share the stem" in report.results[0].problems[0]


def test_rename_from_sdrf_tsv_to_sdrf_checks_the_new_file(repo):
    repo.write("datasets/P2/P2.sdrf")
    repo.write("datasets/P2/P2.evidence.json")
    repo.write("datasets/P2/P2.provenance.json")
    report = repo.gate(ns(("A", "datasets/P2/P2.sdrf"), ("D", "datasets/P2/P2.sdrf.tsv")))
    assert report.exit_code == 0
    assert [c["args"][2] for c in repo.calls()] == ["datasets/P2/P2.sdrf"]


@pytest.mark.parametrize("old, new", [(".sdrf.tsv", ".sdrf"), (".sdrf", ".sdrf.tsv")])
def test_rename_between_suffixes_passes_the_published_sdrf_and_record(repo, monkeypatch, old, new):
    """The base copy sits under the old name: the check still gets it and the published record."""
    for rel in ("P2.evidence.json", "P2.provenance.json"):
        repo.write(f"datasets/P2/{rel}", "{}\n")
        repo.write(f"datasets/P2/{rel}", "{}\n", where=repo.base)
    repo.write(f"datasets/P2/P2{new}", "source name\n")
    repo.write(f"datasets/P2/P2{old}", "source name\n", where=repo.base)
    name_status = ns(("A", f"datasets/P2/P2{new}"), ("D", f"datasets/P2/P2{old}"))
    report = repo.gate(name_status)
    assert report.exit_code == 0
    (call,) = repo.calls()
    args = call["args"]
    assert args[2] == f"datasets/P2/P2{new}"
    assert args[args.index("--base-sdrf") + 1] == str(repo.base / f"datasets/P2/P2{old}")
    assert args[args.index("--base-record") + 1] == str(repo.base / "datasets/P2/P2.provenance.json")
    assert report.results[0].published_sdrf == f"datasets/P2/P2{old}"
    assert "appends to the published record" in report.render()
    # The local reproduction fetches the published SDRF under its old name.
    monkeypatch.setenv("FAKE_MODE", "fail")
    md = repo.gate(name_status).markdown()
    assert f"git show upstream/main:datasets/P2/P2{old} > /tmp/published.sdrf.tsv" in md


def test_rename_paths_snapshot_the_published_name(pg, repo):
    repo.write("datasets/P2/P2.sdrf")
    entries = pg.read_name_status(ns(("A", "datasets/P2/P2.sdrf"), ("D", "datasets/P2/P2.sdrf.tsv")))
    assert pg.base_paths(pg.collect_stems(entries, repo.root))[:2] == ["datasets/P2/P2.sdrf.tsv", "datasets/P2/P2.sdrf"]


def test_uppercase_suffix_passes_the_published_sdrf_and_record(pg, repo):
    """A suffix in another letter case is an SDRF too, and git keeps its spelling: the snapshot and
    the lookup use the path as the PR spells it, not only the lowercase names."""
    for rel in ("P2.evidence.json", "P2.provenance.json"):
        repo.write(f"datasets/P2/{rel}", "{}\n")
        repo.write(f"datasets/P2/{rel}", "{}\n", where=repo.base)
    repo.write("datasets/P2/P2.SDRF.TSV", "source name\n")
    repo.write("datasets/P2/P2.SDRF.TSV", "source name\n", where=repo.base)
    entries = pg.read_name_status(ns(("M", "datasets/P2/P2.SDRF.TSV")))
    assert "datasets/P2/P2.SDRF.TSV" in pg.base_paths(pg.collect_stems(entries, repo.root))
    report = repo.gate(ns(("M", "datasets/P2/P2.SDRF.TSV")))
    assert report.exit_code == 0
    (call,) = repo.calls()
    args = call["args"]
    assert args[args.index("--base-sdrf") + 1] == str(repo.base / "datasets/P2/P2.SDRF.TSV")
    assert args[args.index("--base-record") + 1] == str(repo.base / "datasets/P2/P2.provenance.json")


def test_uppercase_rename_paths_snapshot_the_deleted_name(pg, repo):
    repo.write("datasets/P2/P2.sdrf")
    entries = pg.read_name_status(ns(("A", "datasets/P2/P2.sdrf"), ("D", "datasets/P2/P2.SDRF.TSV")))
    assert pg.base_paths(pg.collect_stems(entries, repo.root)) == [
        "datasets/P2/P2.sdrf.tsv", "datasets/P2/P2.sdrf", "datasets/P2/P2.SDRF.TSV",
        "datasets/P2/P2.provenance.json", "datasets/P2/P2.evidence.json"]


def test_sidecar_change_finds_an_uppercase_sdrf_at_head(repo):
    repo.write("datasets/P2/P2.SDRF.TSV", "source name\n")
    repo.write("datasets/P2/P2.evidence.json", "{}\n")
    repo.write("datasets/P2/P2.provenance.json", "{}\n")
    report = repo.gate(ns(("M", "datasets/P2/P2.provenance.json")))
    assert report.exit_code == 0
    assert [c["args"][2] for c in repo.calls()] == ["datasets/P2/P2.SDRF.TSV"]


def test_sdrfs_differing_in_suffix_case_share_the_stem(repo):
    repo.write("datasets/P2/P2.SDRF.TSV")
    repo.dataset("P2", folder="P2")
    report = repo.gate(ns(("A", "datasets/P2/P2.sdrf.tsv")))
    assert report.exit_code == 1
    assert report.results[0].problems[0].startswith(
        "datasets/P2/P2.SDRF.TSV and datasets/P2/P2.sdrf.tsv share the stem datasets/P2/P2")
    assert repo.calls() == []


def test_base_record_without_a_base_sdrf_fails_instead_of_checking_as_new(repo):
    """Main has the stem's record, but none of the SDRF names the PR uses: checked as a new
    artifact the record could be replaced, so the stem fails."""
    repo.dataset("P2", folder="P2")
    repo.write("datasets/P2/P2.provenance.json", "{}\n", where=repo.base)
    repo.write("datasets/P2/P2.Sdrf.Tsv", "source name\n", where=repo.base)
    report = repo.gate(ns(("A", "datasets/P2/P2.sdrf.tsv"), ("M", "datasets/P2/P2.provenance.json")))
    assert report.exit_code == 1
    (problem,) = report.results[0].problems
    assert problem.startswith("main has datasets/P2/P2.provenance.json but no SDRF under the names this PR uses")
    assert repo.calls() == []


def test_both_suffixes_on_the_base_are_an_ambiguous_base(repo):
    repo.write("datasets/P2/P2.sdrf")
    repo.write("datasets/P2/P2.evidence.json", "{}\n")
    repo.write("datasets/P2/P2.provenance.json", "{}\n")
    repo.dataset("P2", folder="P2", where=repo.base)
    repo.write("datasets/P2/P2.sdrf", where=repo.base)
    report = repo.gate(ns(("M", "datasets/P2/P2.sdrf"), ("D", "datasets/P2/P2.sdrf.tsv")))
    assert report.exit_code == 1
    (problem,) = report.results[0].problems
    assert problem.startswith("ambiguous base: main has both datasets/P2/P2.sdrf.tsv and datasets/P2/P2.sdrf "
                              "with the stem datasets/P2/P2")
    assert repo.calls() == []


# --- symbolic links and other non-regular files ---------------------------------------------------

def test_symlinked_new_sidecar_fails_without_running_the_check(repo):
    repo.dataset("PXD1", sidecars=False)
    repo.write("datasets/PXD1/PXD1.evidence.json", "{}\n")
    target = repo.write("elsewhere/record.json", "{}\n")
    (repo.root / "datasets/PXD1/PXD1.provenance.json").symlink_to(target)
    report = repo.gate(ns(("A", "datasets/PXD1/PXD1.sdrf.tsv"), ("A", "datasets/PXD1/PXD1.evidence.json"),
                          ("A", "datasets/PXD1/PXD1.provenance.json")))
    assert report.exit_code == 1
    assert report.results[0].problems == [
        ("datasets/PXD1/PXD1.provenance.json is a symbolic link: a dataset SDRF and its sidecars must be regular "
         "files committed in place; replace it with the file's content")]
    assert repo.calls() == []


@pytest.mark.parametrize("status", ["A", "M", "T"])
def test_symlinked_sdrf_fails_even_when_dangling(repo, status):
    for rel in ("P1.evidence.json", "P1.provenance.json"):
        repo.write(f"datasets/P1/{rel}", "{}\n")
    (repo.root / "datasets/P1/P1.sdrf.tsv").symlink_to("/nonexistent/P1.sdrf.tsv")
    report = repo.gate(ns((status, "datasets/P1/P1.sdrf.tsv")))
    assert report.exit_code == 1
    (result,) = report.results
    assert result.sdrf == "datasets/P1/P1.sdrf.tsv"
    assert result.problems[0].startswith("datasets/P1/P1.sdrf.tsv is a symbolic link")
    assert repo.calls() == []


def test_sidecar_that_is_a_directory_fails(repo):
    repo.dataset("PXD1", sidecars=False)
    repo.write("datasets/PXD1/PXD1.evidence.json", "{}\n")
    (repo.root / "datasets/PXD1/PXD1.provenance.json").mkdir()
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert report.results[0].problems[0].startswith("datasets/PXD1/PXD1.provenance.json is a directory")


def test_git_type_change_to_a_symlink_fails_the_gate(pg, repo, tmp_path, capsys):
    """Real git: a published SDRF replaced by a symbolic link is a T change, which the workflow's diff
    selects and the gate rejects (with --diff-filter=AMD it was invisible)."""
    git = shutil.which("git")
    if git is None:
        pytest.skip("git not available")
    work = tmp_path / "work"
    work.mkdir()

    def run(*args):
        return subprocess.run([git, "-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.symlinks=true", *args],
                              cwd=work, check=True, capture_output=True).stdout

    run("init", "-q", "-b", "main")
    folder = work / "datasets" / "P1"
    folder.mkdir(parents=True)
    for rel in ("P1.sdrf.tsv", "P1.evidence.json", "P1.provenance.json"):
        (folder / rel).write_text("x\n", encoding="utf-8")
    (work / "sandbox").mkdir()
    (work / "sandbox" / "other.sdrf.tsv").write_text("y\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-q", "-m", "published")
    run("checkout", "-q", "-b", "pr")
    (folder / "P1.sdrf.tsv").unlink()
    (folder / "P1.sdrf.tsv").symlink_to("../../sandbox/other.sdrf.tsv")
    run("add", "-A")
    run("commit", "-q", "-m", "symlink")

    # The workflow's exact command.
    out = run("diff", "-z", "--name-status", "--no-renames", "--diff-filter=AMDT", "main...HEAD")
    assert out == b"T\0datasets/P1/P1.sdrf.tsv\0"
    assert run("diff", "-z", "--name-status", "--no-renames", "--diff-filter=AMD", "main...HEAD") == b""
    name_status = tmp_path / "name-status.z"
    name_status.write_bytes(out)
    assert pg.main(["count", "--name-status", str(name_status)]) == 0
    assert capsys.readouterr().out == "1\n"
    report = pg.run_gate(pg.read_name_status(out.decode("utf-8")), work, repo.base, repo.command)
    assert report.exit_code == 1
    assert report.results[0].problems[0].startswith("datasets/P1/P1.sdrf.tsv is a symbolic link")
    assert repo.calls() == []


# --- with the real checker from sdrf-skills -------------------------------------------------------

def _sdrf_skills_env():
    """Environment that runs `python -m tools` from sdrf-skills: $SDRF_SKILLS_DIR, or an installed
    package. None when neither is available (the tests using it are skipped)."""
    env = dict(os.environ, PYTHONSAFEPATH="1", SDRF_PROVENANCE_NOW="2026-01-01T00:00:00Z")
    if os.environ.get("SDRF_SKILLS_DIR"):
        env["PYTHONPATH"] = os.environ["SDRF_SKILLS_DIR"]
    probe = subprocess.run([sys.executable, "-c", "import tools.provenance"], env=env, capture_output=True,
                           cwd=tempfile.gettempdir(), check=False)
    return env if probe.returncode == 0 else None


@pytest.mark.parametrize("old, new", [("PXD1.sdrf.tsv", "PXD1.sdrf"), ("PXD1.SDRF.TSV", "PXD1.sdrf"),
                                      ("PXD1.SDRF.TSV", "PXD1.SDRF.TSV")])
def test_rename_with_the_real_checker_keeps_the_record_append_only(pg, tmp_path, monkeypatch, old, new):
    """sdrf-tools from sdrf-skills: after a rename X.sdrf.tsv -> X.sdrf (or an edit or rename of an
    SDRF whose suffix is not lowercase), a history rewritten to start from scratch (sha256_before
    null) is rejected, and a record that continues the published one passes."""
    env = _sdrf_skills_env()
    if env is None:
        pytest.skip("sdrf-skills is not importable (set SDRF_SKILLS_DIR to a checkout)")
    for key in ("PYTHONPATH", "SDRF_PROVENANCE_NOW"):
        if key in env:
            monkeypatch.setenv(key, env[key])
    tools = [sys.executable, "-m", "tools"]

    def append(cwd, sdrf, *args):
        subprocess.run([*tools, "provenance", "append", sdrf, *args], cwd=cwd, env=env, check=True,
                       capture_output=True)

    header = "source name\tcharacteristics[organism]\tassay name\n"
    prior = tmp_path / "v0.sdrf.tsv"
    prior.write_text(header + "S1\thomo sapiens\trun 1\n", encoding="utf-8")
    # main: PXD1.sdrf.tsv with a one-entry record (a person's correction) and its evidence manifest.
    base = tmp_path / "base"
    (base / "datasets/PXD1").mkdir(parents=True)
    (base / f"datasets/PXD1/{old}").write_text(header + "S1\tHomo sapiens\trun 1\n", encoding="utf-8")
    append(base, f"datasets/PXD1/{old}", "--step", "manual-edit", "--actor-kind", "human", "--actor-name",
           "alice", "--role", "maintainer", "--diff-from", str(prior), "--note", "organism case; see the PR")
    published = base / f"datasets/PXD1/{old}"
    sdrf_rows = [("M", f"datasets/PXD1/{new}")] if old == new else [
        ("A", f"datasets/PXD1/{new}"), ("D", f"datasets/PXD1/{old}")]
    name_status = ns(*sdrf_rows, ("M", "datasets/PXD1/PXD1.evidence.json"), ("M", "datasets/PXD1/PXD1.provenance.json"))
    # The snapshot the workflow takes holds the published SDRF.
    entries = pg.read_name_status(name_status)
    assert f"datasets/PXD1/{old}" in pg.base_paths(pg.collect_stems(entries, base))

    def head(name):
        root = tmp_path / name
        (root / "datasets/PXD1").mkdir(parents=True)
        (root / f"datasets/PXD1/{new}").write_text(header + "S1\tHomo sapiens\trun 01\n", encoding="utf-8")
        shutil.copy(base / "datasets/PXD1/PXD1.evidence.json", root / "datasets/PXD1/PXD1.evidence.json")
        return root

    # A valid continuation: main's sidecars, one more entry for the renamed file.
    good = head("good")
    shutil.copy(base / "datasets/PXD1/PXD1.provenance.json", good / "datasets/PXD1/PXD1.provenance.json")
    append(good, f"datasets/PXD1/{new}", "--step", "manual-edit", "--actor-kind", "human", "--actor-name",
           "bob", "--role", "maintainer", "--diff-from", str(published), "--note", "run name; see the PR")
    report = pg.run_gate(pg.read_name_status(name_status), good, base, tools)
    assert report.exit_code == 0, report.render()
    (result,) = report.results
    assert (result.base_sdrf, result.base_record) == (str(published), str(base / "datasets/PXD1/PXD1.provenance.json"))

    # A replacement history: a fresh record from scratch, reviewed, with main's entries gone.
    bad = head("bad")
    evidence = json.loads((good / "datasets/PXD1/PXD1.evidence.json").read_text(encoding="utf-8"))
    (bad / "datasets/PXD1/PXD1.evidence.json").write_text(json.dumps(evidence), encoding="utf-8")
    append(bad, f"datasets/PXD1/{new}", "--step", "annotate", "--actor-kind", "agent", "--actor-name", "a",
           "--model", "m", "--role", "producer")
    append(bad, f"datasets/PXD1/{new}", "--step", "review", "--actor-kind", "agent", "--actor-name", "r",
           "--model", "m2", "--role", "reviewer", "--verdict", "PASS", "--independent")
    record = json.loads((bad / "datasets/PXD1/PXD1.provenance.json").read_text(encoding="utf-8"))
    assert record["entries"][0]["sha256_before"] is None
    report = pg.run_gate(pg.read_name_status(name_status), bad, base, tools)
    assert report.exit_code == 1
    assert any("does not start with the 1 entries of the base record" in p for p in report.results[0].problems)
    # Without the published copies (what the gate passed before), the rewrite would have passed.
    empty = tmp_path / "empty"
    empty.mkdir()
    assert pg.run_gate(pg.read_name_status(name_status), bad, empty, tools).exit_code == 0


# --- hints for a correction -----------------------------------------------------------------------

def test_correction_of_a_published_sdrf_without_sidecars_points_to_correcting_a_dataset(repo):
    repo.dataset("PXD1", sidecars=False)
    repo.dataset("PXD1", sidecars=False, where=repo.base)
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv")))
    problems = report.results[0].problems
    assert len(problems) == 1 and "'Correcting a dataset'" in problems[0]
    assert problems[0].startswith("missing datasets/PXD1/PXD1.evidence.json and datasets/PXD1/PXD1.provenance.json")
    assert "sdrf-tools provenance append datasets/PXD1/PXD1.sdrf.tsv --step manual-edit" in problems[0]
    assert ("if you already ran `sdrf-tools provenance append`, it wrote them: commit them with the SDRF "
            "(`git add datasets/PXD1/PXD1.evidence.json datasets/PXD1/PXD1.provenance.json`) and push") in problems[0]
    assert "--diff-from /tmp/published.sdrf.tsv" in problems[0]
    assert repo.calls() == []


def test_sidecar_on_main_missing_at_head_says_restore_it(repo):
    repo.dataset("PXD1", sidecars=False)
    repo.write("datasets/PXD1/PXD1.evidence.json", "{}\n")
    repo.dataset("PXD1", where=repo.base)
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv"), ("D", "datasets/PXD1/PXD1.provenance.json")))
    (problem,) = report.results[0].problems
    assert problem.startswith("missing datasets/PXD1/PXD1.provenance.json: main has it; restore it with "
                              "`git checkout upstream/main -- datasets/PXD1/PXD1.provenance.json`")
    assert "sdrf-tools provenance append" not in problem


def test_renamed_record_names_the_right_file_and_invents_no_sdrf(repo):
    repo.dataset("PXD1", sidecars=False)
    repo.write("datasets/PXD1/PXD1.evidence.json", "{}\n")
    repo.write("datasets/PXD1/PXD1.sdrf.provenance.json", "{}\n")
    repo.dataset("PXD1", where=repo.base)
    report = repo.gate(ns(("D", "datasets/PXD1/PXD1.provenance.json"),
                          ("A", "datasets/PXD1/PXD1.sdrf.provenance.json")))
    text = report.render()
    assert "sdrf.sdrf.tsv" not in text
    orphan = next(r for r in report.results if r.action == "orphan")
    assert orphan.sdrf == "datasets/PXD1/PXD1.sdrf.provenance.json"
    assert "name it PXD1.provenance.json" in orphan.problems[0]
    kept = next(r for r in report.results if r.action == "check")
    assert "restore it with `git checkout upstream/main --" in kept.problems[0]


def test_failure_footer_names_correcting_a_dataset_and_the_local_check(repo, monkeypatch):
    repo.dataset("PXD1")
    repo.dataset("PXD1", where=repo.base)
    monkeypatch.setenv("FAKE_MODE", "fail")
    md = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv"))).markdown()
    assert "'Correcting a dataset'" in md
    assert "git show upstream/main:datasets/PXD1/PXD1.sdrf.tsv > /tmp/published.sdrf.tsv" in md
    assert "git show upstream/main:datasets/PXD1/PXD1.provenance.json > /tmp/published.provenance.json" in md
    assert ("sdrf-tools provenance check datasets/PXD1/PXD1.sdrf.tsv --evidence datasets/PXD1/PXD1.evidence.json "
            "--require-review --base-sdrf /tmp/published.sdrf.tsv --base-record /tmp/published.provenance.json") in md


def test_a_persons_correction_is_flagged_for_the_approving_maintainer(repo, monkeypatch):
    repo.dataset("PXD1")
    repo.dataset("PXD1", where=repo.base)
    actor = {"kind": "human", "role": "maintainer"}
    entries = [{"actor": {**actor, "name": "old"}}, {"actor": {**actor, "name": "alice"}},
               {"actor": {**actor, "name": "bob"}}]
    repo.write("datasets/PXD1/PXD1.provenance.json", json.dumps({"entries": entries}))
    repo.write("datasets/PXD1/PXD1.provenance.json", json.dumps({"entries": entries[:2]}), where=repo.base)
    monkeypatch.setenv("FAKE_MODE", "human")
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv")))
    (result,) = report.results
    assert result.ok and result.human_edits == ["2 by bob"]
    note = "includes a person's correction (entries 2 by bob): this PR's review is its review"
    assert note in report.render() and note in report.markdown()
    assert report.annotations() == f"::notice file=datasets/PXD1/PXD1.sdrf.tsv::{note}"
    assert report.exit_code == 0


def test_a_stale_record_points_to_another_pr_changed_the_same_dataset(repo, monkeypatch):
    repo.dataset("PXD1")
    repo.dataset("PXD1", where=repo.base)
    monkeypatch.setenv("FAKE_MODE", "stale")
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert "append again (CONTRIBUTING.md, 'Another PR changed the same dataset')" in report.render()
    assert "see CONTRIBUTING.md, 'Another PR changed the same dataset'." in report.markdown()
    monkeypatch.setenv("FAKE_MODE", "fail")
    report = repo.gate(ns(("M", "datasets/PXD1/PXD1.sdrf.tsv")))
    assert "Another PR changed the same dataset" not in report.render() + report.markdown()


# --- edge cases (CodeRabbit review) ---------------------------------------------------------------

def _git_repo(tmp_path):
    git = shutil.which("git")
    if git is None:
        pytest.skip("git not available")
    work = tmp_path / "work"
    work.mkdir()

    def run(*args):
        return subprocess.run([git, "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=work, check=True,
                              capture_output=True).stdout

    run("init", "-q", "-b", "main")
    return work, run


def test_line_format_splits_records_on_newlines_only(pg, tmp_path):
    """Real git with core.quotepath=off prints U+2028 and U+0085 raw; str.splitlines() would split
    the record there and drop the SDRF."""
    work, run = _git_repo(tmp_path)
    run("commit", "-q", "--allow-empty", "-m", "base")
    names = ["a\u2028b.sdrf.tsv", "c\u0085d.sdrf.tsv"]
    (work / "datasets" / "P1").mkdir(parents=True)
    for name in names:
        (work / "datasets" / "P1" / name).write_text("x\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-q", "-m", "pr")
    lines = run("-c", "core.quotepath=off", "diff", "--name-status", "--no-renames", "HEAD~1...HEAD")
    assert sorted(pg.read_name_status(lines.decode("utf-8"))) == [("A", f"datasets/P1/{n}") for n in names]


def test_nul_name_status_file_keeps_carriage_returns_in_paths(pg, repo, tmp_path, capsysbinary):
    """Real git -z keeps a CR in a path verbatim; reading the file in text mode turned it into LF."""
    work, run = _git_repo(tmp_path)
    run("commit", "-q", "--allow-empty", "-m", "base")
    (work / "datasets" / "P1").mkdir(parents=True)
    (work / "datasets" / "P1" / "a\rb.sdrf.tsv").write_text("x\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-q", "-m", "pr")
    name_status = tmp_path / "name-status.z"
    name_status.write_bytes(run("diff", "-z", "--name-status", "--no-renames", "--diff-filter=AMDT",
                                "HEAD~1...HEAD"))
    assert pg.main(["paths", "--null", "--name-status", str(name_status), "--root", str(work)]) == 0
    assert capsysbinary.readouterr().out.split(b"\0")[0] == b"datasets/P1/a\rb.sdrf.tsv"
    # The SDRF has no sidecars: it fails instead of being looked up under a path with LF.
    assert pg.main(["check", "--name-status", str(name_status), "--root", str(work), "--base-dir",
                    str(repo.base), "--command", shlex.join(repo.command)]) == 1


def test_deleted_sdrf_with_a_changed_sidecar_in_other_case_fails(repo):
    repo.write("datasets/P1/P1.PROVENANCE.JSON", "{}\n")
    report = repo.gate(ns(("D", "datasets/P1/P1.sdrf.tsv"), ("A", "datasets/P1/P1.PROVENANCE.JSON")))
    assert report.exit_code == 1
    assert report.results[0].problems == [
        "the SDRF is deleted but datasets/P1/P1.PROVENANCE.JSON is not: delete or move it with the SDRF"]


def test_deleting_one_of_two_published_sdrfs_checks_the_remaining_one(repo):
    """Main has P2.sdrf.tsv and P2.sdrf; the PR deletes P2.sdrf.tsv (and the sidecars), P2.sdrf stays
    unchanged: that is not a complete deletion, and the base is ambiguous."""
    repo.write("datasets/P2/P2.sdrf")
    repo.dataset("P2", folder="P2", where=repo.base)
    repo.write("datasets/P2/P2.sdrf", where=repo.base)
    report = repo.gate(ns(("D", "datasets/P2/P2.sdrf.tsv"), ("D", "datasets/P2/P2.evidence.json"),
                          ("D", "datasets/P2/P2.provenance.json")))
    assert report.exit_code == 1
    (result,) = report.results
    assert result.action == "check" and result.sdrf == "datasets/P2/P2.sdrf"
    assert result.problems[0].startswith("ambiguous base: main has both datasets/P2/P2.sdrf.tsv and "
                                         "datasets/P2/P2.sdrf")
    # Deleting both is a complete deletion and passes.
    (repo.root / "datasets/P2/P2.sdrf").unlink()
    report = repo.gate(ns(("D", "datasets/P2/P2.sdrf.tsv"), ("D", "datasets/P2/P2.sdrf"),
                          ("D", "datasets/P2/P2.evidence.json"), ("D", "datasets/P2/P2.provenance.json")))
    assert report.exit_code == 0 and report.results[0].action == "deleted"
    assert repo.calls() == []


WORKFLOW = (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         ".github", "workflows", "sdrf-provenance.yml"))
GATE_SCRIPT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           ".github", "scripts", "sdrf_provenance_gate.py")


def _snapshot_script():
    with open(WORKFLOW, encoding="utf-8") as handle:
        text = handle.read()
    step = next(part for part in text.split("\n      - ") if part.startswith("name: Snapshot base versions"))
    return textwrap.dedent(step.split("\n        run: |\n", 1)[1])


def test_snapshot_keeps_a_folder_name_ending_in_a_newline(tmp_path):
    """Real git and the workflow's snapshot step: $(dirname ...) strips trailing newlines, so the
    base copy of an SDRF in a folder whose name ends in LF was lost (and the update checked as new)."""
    work, run = _git_repo(tmp_path)
    folder = work / "datasets" / "P1\n"
    folder.mkdir(parents=True)
    (folder / "P1.sdrf.tsv").write_text("published\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-q", "-m", "base")
    (folder / "P1.sdrf.tsv").write_text("changed\n", encoding="utf-8")
    run("commit", "-q", "-am", "pr")
    (work / ".github" / "scripts").mkdir(parents=True)
    shutil.copy(GATE_SCRIPT, work / ".github" / "scripts")
    temp = tmp_path / "runner"
    temp.mkdir()
    (temp / "name-status.z").write_bytes(run("diff", "-z", "--name-status", "--no-renames", "--diff-filter=AMDT",
                                             "HEAD~1...HEAD"))
    script = tmp_path / "snapshot.sh"
    script.write_text(_snapshot_script(), encoding="utf-8")
    base = run("rev-parse", "HEAD~1").decode().strip()
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "python3").symlink_to(sys.executable)
    subprocess.run(["bash", "--noprofile", "--norc", "-e", "-o", "pipefail", str(script)], cwd=work, check=True,
                   env={**os.environ, "BASE": base, "RUNNER_TEMP": str(temp),
                        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"})
    assert (temp / "base" / "datasets" / "P1\n" / "P1.sdrf.tsv").read_text(encoding="utf-8") == "published\n"


def test_line_format_accepts_crlf_line_endings(pg):
    text = "A\tdatasets/P1/P1.sdrf.tsv\r\nM\tdatasets/P2/P2.sdrf.tsv\r\n"
    assert pg.read_name_status(text) == [("A", "datasets/P1/P1.sdrf.tsv"), ("M", "datasets/P2/P2.sdrf.tsv")]

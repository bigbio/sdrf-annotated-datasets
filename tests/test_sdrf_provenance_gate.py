"""Tests for the provenance gate: which SDRFs it checks, and how it reports the check's results.

The check itself lives in sdrf-skills and is not installed here; a fake command stands in for
`python -m tools`. It records its arguments and answers with the JSON report the real
`provenance check --json` prints.
"""

from __future__ import annotations

import json
import shlex
import shutil
import subprocess
import sys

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
              ("M", "README.md"), ("A", "datasets/PXD3/notes.json"), ("R100", "datasets/PXD4/PXD4.sdrf.tsv"))
    assert pg.read_name_status(text) == [("A", "datasets/PXD1/PXD1.sdrf.tsv"),
                                         ("M", "datasets/PXD1/PXD1.provenance.json")]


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
    assert pg.base_paths(pg.collect_stems(entries, repo.root)) == [
        "datasets/PXD1/PXD1.sdrf.tsv", "datasets/PXD1/PXD1.provenance.json", "datasets/PXD1/PXD1.evidence.json",
        "datasets/PXD2/PXD2.sdrf.tsv", "datasets/PXD2/PXD2.provenance.json", "datasets/PXD2/PXD2.evidence.json",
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
        "datasets/PXD1/PXD1.sdrf.tsv", "datasets/PXD1/PXD1.provenance.json", "datasets/PXD1/PXD1.evidence.json"]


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
        b"datasets/P1/a\nb.sdrf.tsv", b"datasets/P1/a\nb.provenance.json", b"datasets/P1/a\nb.evidence.json"]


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

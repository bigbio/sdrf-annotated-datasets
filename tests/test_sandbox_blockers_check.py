"""sandbox_blockers_check.py: which folders it checks and what it accepts.

sdrf-skills is not installed here; a fake command stands in for `python -m tools` and answers with
the JSON of `blockers --json`. A manifest that contains the word `bad` counts as invalid.
"""

from __future__ import annotations

import shlex
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import load_script

FAKE = '''
import json, sys
from pathlib import Path
assert sys.argv[1:3] == ["blockers", "--json"]
out = {"files": [], "invalid": {}, "unreadable": {}}
for folder in sys.argv[3:]:
    for f in sorted(Path(folder).rglob("*.evidence.json")):
        text = f.read_text()
        if "crash" in text:
            sys.exit("boom")
        if "bad" in text:
            out["invalid"][str(f)] = ["blockers[0].reason must be one of: ..."]
        elif "blockers" in text:
            out["files"].append({"path": str(f)})
print(json.dumps(out))
sys.exit(1 if out["invalid"] else 0)
'''


@pytest.fixture(scope="module")
def sb():
    return load_script("sandbox_blockers_check")


@pytest.fixture
def repo(tmp_path, monkeypatch, sb):
    fake = tmp_path / "fake.py"
    fake.write_text(FAKE, encoding="utf-8")
    root = tmp_path / "repo"
    root.mkdir()
    monkeypatch.chdir(root)

    def git(*args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org",
                               "-c", "commit.gpgsign=false", *args],
                              check=True, capture_output=True, text=True).stdout.strip()

    class Repo:
        run = staticmethod(git)

        @staticmethod
        def commit(files):
            for name, text in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            git("add", "-A")
            git("commit", "-qm", "x", "--allow-empty")
            return git("rev-parse", "HEAD")

        def check(self):
            return sb.main(["--base", self.base, "--command", shlex.join([sys.executable, str(fake)])])

    git("init", "-q")
    r = Repo()
    r.base = r.commit({"sandbox/README.md": "r", "sandbox/PXD1/BLOCKED.md": "old",
                       "datasets/PXD2/PXD2.sdrf.tsv": "a"})
    return r


def test_new_folder_with_blockers_passes(repo, capsys):
    repo.commit({"sandbox/PXD3/PXD3.evidence.json": "blockers", "sandbox/PXD4/partial/x.evidence.json": "blockers"})
    assert repo.check() == 0
    assert "2 of 2" in capsys.readouterr().out


@pytest.mark.parametrize("files, message", [
    ({"BLOCKED.md": "why"}, "no evidence manifest"),
    ({"PXD3.evidence.json": "claims"}, "no evidence manifest"),
    ({"PXD3.evidence.json": "bad blockers"}, "must be one of"),
])
def test_new_folder_without_valid_blockers_fails(repo, capsys, files, message):
    repo.commit({f"sandbox/PXD3/{name}": text for name, text in files.items()})
    assert repo.check() == 1
    out = capsys.readouterr().out
    assert "[FAIL] sandbox/PXD3: " in out and message in out


def test_folder_whose_name_is_a_prefix_is_not_confused(repo, capsys):
    repo.commit({"sandbox/PXD3/BLOCKED.md": "x", "sandbox/PXD30/PXD30.evidence.json": "blockers"})
    assert repo.check() == 1
    out = capsys.readouterr().out
    assert "[FAIL] sandbox/PXD3:" in out and "[OK] sandbox/PXD30" in out


def test_old_and_removed_folders_are_left_alone(repo):
    repo.commit({"sandbox/PXD1/BLOCKED.md": "changed", "sandbox/README.md": "s"})
    assert repo.check() == 0
    repo.run("rm", "-rq", "sandbox/PXD1")
    repo.commit({})
    assert repo.check() == 0


def test_move_from_datasets_is_checked(repo):
    repo.run("mv", "datasets/PXD2", "sandbox/PXD2")
    repo.commit({})
    assert repo.check() == 1


def test_folder_added_on_the_base_branch_is_not_the_changes_fault(repo):
    fork = repo.base
    repo.base = repo.commit({"sandbox/PXD9/BLOCKED.md": "from main"})
    repo.run("checkout", "-q", "-b", "topic", fork)
    repo.commit({"sandbox/PXD3/PXD3.evidence.json": "blockers"})
    assert repo.check() == 0


def test_count_needs_no_tool(repo, sb, capsys):
    assert sb.main(["--base", repo.base, "--count", "--command", "false"]) == 0
    repo.commit({"sandbox/PXD3/BLOCKED.md": "x", "datasets/PXD4/PXD4.sdrf.tsv": "a"})
    assert sb.main(["--base", repo.base, "--count", "--command", "false"]) == 0
    assert capsys.readouterr().out.split() == ["0", "1"]


def test_workflow_runs_on_every_pull_request():
    """A `paths` filter would leave the check pending, and the merge blocked, once it is required."""
    text = (Path(__file__).parents[1] / ".github/workflows/sandbox-blockers.yml").read_text(encoding="utf-8")
    assert "paths:" not in text and "paths-ignore:" not in text


def test_tool_failure_is_not_a_pass(repo):
    repo.commit({"sandbox/PXD3/PXD3.evidence.json": "crash"})
    with pytest.raises(SystemExit, match="boom"):
        repo.check()

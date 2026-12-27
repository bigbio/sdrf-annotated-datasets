"""sandbox_blocked_check.py: new sandbox/ folders need a BLOCKED.md with a reason code."""

from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "sandbox_blocked_check.py"

GOOD = "# PXD000001 - BLOCKED\n\nReason: no-channel-map\nUnblock: channel table from the submitter\n"


@pytest.fixture(scope="module")
def sb():
    spec = importlib.util.spec_from_file_location("sandbox_blocked_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_valid_header(sb):
    assert sb.check_text(GOOD) == []


def test_several_codes(sb):
    assert sb.check_text("Reason: no-sample-map, replicates-unknown\nUnblock: x\n") == []


@pytest.mark.parametrize("text, expected", [
    ("Unblock: x\n", "no 'Reason:"),
    ("Reason: no-idea\nUnblock: x\n", "unknown reason code 'no-idea'"),
    ("Reason: duplicate\n", "no 'Unblock:"),
    ("Reason: duplicate\nUnblock:\n", "no 'Unblock:"),
    ("\n" * 10 + GOOD, "no 'Reason:"),
])
def test_invalid_header(sb, text, expected):
    assert any(expected in p for p in sb.check_text(text))


def run(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def commit(repo, files):
    for name, text in files.items():
        p = repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    run(repo, "add", "-A")
    run(repo, "-c", "user.name=t", "-c", "user.email=t@example.org",
        "-c", "commit.gpgsign=false", "commit", "-qm", "x")
    return run(repo, "rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path, monkeypatch):
    run(tmp_path, "init", "-q")
    commit(tmp_path, {"sandbox/README.md": "r\n", "sandbox/PXD000001/draft.sdrf.tsv": "a\n",
                      "datasets/PXD000002/PXD000002.sdrf.tsv": "b\n"})
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_old_folder_without_note_is_left_alone(sb, repo):
    base = run(repo, "rev-parse", "HEAD")
    commit(repo, {"sandbox/PXD000001/draft.sdrf.tsv": "changed\n", "sandbox/README.md": "s\n"})
    assert sb.main(["--base", base]) == 0


def test_new_folder_without_note_fails(sb, repo, capsys):
    base = run(repo, "rev-parse", "HEAD")
    commit(repo, {"sandbox/PXD000003/draft.sdrf.tsv": "a\n"})
    assert sb.main(["--base", base]) == 1
    assert "sandbox/PXD000003: BLOCKED.md is missing" in capsys.readouterr().out


def test_new_folder_with_note_passes(sb, repo):
    base = run(repo, "rev-parse", "HEAD")
    commit(repo, {"sandbox/PXD000003/BLOCKED.md": GOOD})
    assert sb.main(["--base", base]) == 0


def test_move_from_datasets_to_sandbox_is_checked(sb, repo):
    base = run(repo, "rev-parse", "HEAD")
    run(repo, "mv", "datasets/PXD000002", "sandbox/PXD000002")
    commit(repo, {})
    assert sb.main(["--base", base]) == 1


def test_removed_folder_is_ignored(sb, repo):
    base = run(repo, "rev-parse", "HEAD")
    run(repo, "rm", "-rq", "sandbox/PXD000001")
    commit(repo, {})
    assert sb.main(["--base", base]) == 0

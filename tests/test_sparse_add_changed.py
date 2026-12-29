"""The sparse checkout must hold every changed dataset file: a gate would pass a file it cannot see."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github/scripts/sparse_add_changed.py"


def git(cwd, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
    return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True)


def write(root, files):
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8")


def checkout(tmp_path, change):
    """A sparse clone, as the workflows make it, of a base commit followed by `change`."""
    origin = tmp_path / "origin"
    origin.mkdir()
    git(origin, "init", "-q")
    write(origin, {".github/x": "x", "datasets/P1/P1.sdrf.tsv": "a", "datasets/P1/P1.evidence.json": "e",
                   "datasets/P2/P2.sdrf.tsv": "a", "datasets/P3/P3.sdrf.tsv": "a",
                   "sandbox/S1/S1.sdrf.tsv": "a"})
    git(origin, "add", "-A")
    git(origin, "commit", "-q", "-m", "base")
    change(origin)
    git(origin, "add", "-A")
    git(origin, "commit", "-q", "-m", "change")
    work = tmp_path / "work"
    git(tmp_path, "clone", "-q", "--no-checkout", str(origin), str(work))
    git(work, "sparse-checkout", "set", ".github")
    git(work, "checkout", "-q")
    return work


def add(work):
    return subprocess.run([sys.executable, str(SCRIPT), "HEAD^1"], cwd=work, capture_output=True, text=True)


def test_adds_only_the_changed_folders(tmp_path):
    def change(o):
        write(o, {"datasets/P1/P1.sdrf.tsv": "b", "datasets/new one/N.sdrf.tsv": "n",
                  "sandbox/S2/S2.sdrf.tsv": "n"})
        git(o, "rm", "-q", "datasets/P3/P3.sdrf.tsv")

    work = checkout(tmp_path, change)
    assert not (work / "datasets").exists()
    result = add(work)
    assert result.returncode == 0, result.stdout + result.stderr
    assert (work / "datasets/P1/P1.sdrf.tsv").read_text() == "b"
    assert (work / "datasets/P1/P1.evidence.json").is_file()  # unchanged files of the folder too
    assert (work / "datasets/new one/N.sdrf.tsv").is_file()
    assert (work / "sandbox/S2/S2.sdrf.tsv").is_file()
    assert not (work / "datasets/P2").exists()
    assert not (work / "sandbox/S1").exists()


def test_file_directly_in_datasets_does_not_check_out_the_corpus(tmp_path):
    work = checkout(tmp_path, lambda o: write(o, {"datasets/loose.sdrf.tsv": "a"}))
    assert add(work).returncode == 0
    assert (work / "datasets/loose.sdrf.tsv").is_file()
    assert not (work / "datasets/P1").exists()


@pytest.mark.skipif(os.name == "nt", reason="needs a newline in a file name")
def test_a_file_that_cannot_be_checked_out_fails(tmp_path):
    work = checkout(tmp_path, lambda o: write(o, {"datasets/P\n9/P9.sdrf.tsv": "a"}))
    assert add(work).returncode != 0

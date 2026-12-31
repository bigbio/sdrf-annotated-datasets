"""Repository coverage in .github/scripts/generate_readme_stats.py (jPOST), without network."""

from __future__ import annotations

import importlib.util
import json
import sys
import urllib.error
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")  # the stats script imports it at module level

_PATH = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "generate_readme_stats.py"
_spec = importlib.util.spec_from_file_location("generate_readme_stats_coverage", _PATH)
g = importlib.util.module_from_spec(_spec)
sys.modules["generate_readme_stats_coverage"] = g  # dataclasses resolve annotations via sys.modules
_spec.loader.exec_module(g)

CATALOGUE = {"PRIDE": ["PXD000001"], "MassIVE": ["PXD000002"], "iProX": ["PXD000003"],
             "jPOST": ["PXD000010", "PXD000011", "PXD000012", "RPXD000013"]}
# JPST id -> (current revision, ProteomeXchange accession)
JPOST = {"JPST000010": (0, "PXD000010"), "JPST000011": (3, "PXD000011"), "JPST000099": (0, None), "JPST000013": (0, "RPXD000013")}


@pytest.fixture
def web(monkeypatch, tmp_path):
    state = {"down": set(), "urls": []}

    def get(url, *, timeout):
        state["urls"].append(url)
        if any(word in url for word in state["down"]):
            raise urllib.error.URLError("down")
        if url == g.PRIDE_COUNT_URL:
            return b"1"
        if "jpostdb.org" in url:
            accession, revision = url.rsplit("/", 1)[-1].split(".")[:2]
            current, pxd = JPOST[accession]
            if int(revision) != current:
                raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
            pxid = f' pxid="{pxd}"' if pxd else ""
            return f'<jPostDataset id="{accession}"><Project id="{accession}"{pxid}/></jPostDataset>'.encode()
        if "repository=" in url:
            repository = url.split("repository=")[1].split("&")[0]
            return json.dumps({"datasets": [[name] for name in CATALOGUE[repository]]}).encode()
        return json.dumps({"result_set": {"n_available_rows": 7}}).encode()

    monkeypatch.setattr(g, "_http_get", get)
    monkeypatch.setattr(g, "_load_previous_coverage", dict)
    monkeypatch.setattr(g, "JPOST_LIST_PATH", tmp_path / "jpost_datasets.txt")
    return state


def test_reprocessed_datasets_are_not_counted(web):
    assert g.fetch_repository_coverage(set())["jpost_public"] == 3


def test_a_dataset_curated_under_both_accessions_counts_once(web):
    coverage = g.fetch_repository_coverage({"PXD000010", "JPST000010", "JPST000011"})
    assert coverage["jpost_annotated"] == 2


def test_a_jpost_dataset_without_a_px_accession_counts(web):
    assert g.fetch_repository_coverage({"JPST000099", "PXD000012"})["jpost_annotated"] == 2


def test_a_curated_reanalysis_is_not_counted(web):
    assert g.fetch_repository_coverage({"JPST000013", "PXD000010"})["jpost_annotated"] == 1


def test_an_unreachable_repository_keeps_the_last_counts(web, monkeypatch):
    monkeypatch.setattr(g, "_load_previous_coverage", lambda: {"jpost_public": 5, "jpost_annotated": 4})
    web["down"] = {"jpostdb.org"}
    coverage = g.fetch_repository_coverage({"JPST000010"})
    assert (coverage["jpost_public"], coverage["jpost_annotated"]) == (5, 4)


def test_the_jpost_list_is_saved_without_reprocessed_datasets(web):
    g.fetch_repository_coverage(set())
    assert g.JPOST_LIST_PATH.read_text(encoding="utf-8") == "PXD000010\nPXD000011\nPXD000012\n"


def test_new_jpost_datasets_count_while_proteomecentral_is_down(web, monkeypatch):
    g.fetch_repository_coverage({"PXD000010"})
    monkeypatch.setattr(g, "_load_previous_coverage", lambda: {"jpost_public": 3, "jpost_annotated": 1})
    web["down"] = {"proteomecentral"}
    coverage = g.fetch_repository_coverage({"PXD000010", "PXD000012", "JPST000011", "PXD000001"})
    assert (coverage["jpost_public"], coverage["jpost_annotated"]) == (3, 3)
    assert g.JPOST_LIST_PATH.read_text(encoding="utf-8").split() == ["PXD000010", "PXD000011", "PXD000012"]


def test_without_a_saved_list_the_last_jpost_count_stays(web, monkeypatch):
    monkeypatch.setattr(g, "_load_previous_coverage", lambda: {"jpost_public": 3, "jpost_annotated": 1})
    web["down"] = {"proteomecentral"}
    coverage = g.fetch_repository_coverage({"PXD000010", "PXD000012"})
    assert (coverage["jpost_public"], coverage["jpost_annotated"]) == (3, 1)


def test_the_figure_has_a_jpost_panel(web, tmp_path, monkeypatch):
    titles = []
    monkeypatch.setattr(g, "_draw_coverage_bar", lambda ax, **kw: titles.append((kw["title"], kw["annotated"], kw["total"])))
    g.render_coverage_figure(tmp_path / "coverage.png", g.fetch_repository_coverage({"PXD000010"}))
    assert [t[0] for t in titles] == ["ProteomeXchange", "PRIDE", "MassIVE", "iProX", "jPOST"]
    assert titles[-1] == ("jPOST", 1, 3)

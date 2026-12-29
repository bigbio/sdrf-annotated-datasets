"""validate-sdrf.yml passes the templates each SDRF declares to parse_sdrf; sdrf_template_args.py reads them."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "sdrf_template_args.py"


@pytest.fixture(scope="module")
def ta():
    spec = importlib.util.spec_from_file_location("sdrf_template_args", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write(tmp_path, header, rows, name="PXD000001.sdrf.tsv"):
    p = tmp_path / name
    p.write_text("\n".join("\t".join(r) for r in [header, *rows]) + "\n", encoding="utf-8")
    return p


@pytest.mark.parametrize("value, name", [
    ("NT=ms-proteomics;VV=v2.0.0", "ms-proteomics"),
    ("NT=human;VV=1.1.0", "human"),
    ("VV=v1.1.0;NT=human", "human"),
    ("nt=Human,version=1.1.0", "human"),
    ("human v1.1.0", "human"),             # the older form, still in about a hundred files here
    ("dia-acquisition v1.1.0", "dia-acquisition"),
    ("NT=ms-proteomics", "ms-proteomics"),
    ("NT=human;VV=v1.1.0rc1", "human"),    # a pre-release written without '-'
    ("NT=ms-proteomics;VV=2.0.0-dev", "ms-proteomics"),
    ("NT=human;VV=v1.1.0;version=1.1.0", "human"),
    ("cell-lines", "cell-lines"),
])
def test_declaration_forms_sdrf_pipelines_reads(ta, value, name):
    assert ta.declared_name(value) == name


@pytest.mark.parametrize("value", ["", "  ", "not available", "Not Applicable"])
def test_values_that_declare_no_template(ta, value):
    assert ta.declared_name(value) is None


@pytest.mark.parametrize("value", ["NT=;VV=v1.1.0", "human/vertebrates", "VV=v1.1.0", "2.0.0",
                                   "human v1.l.0", "NT=human;VV=vx", "NT=human;VV=",
                                   "NT=human;version=abc", "NT=human;VV=2.0.0;version=abc",
                                   "NT=human;VV=abc;version=2.0.0", "NT=human;VV=v1l.0",
                                   "NT=human;version=1x.2", "NT=human;VV=;version=1.1.0"])
def test_a_value_that_names_no_template_is_an_error(ta, value):
    with pytest.raises(ValueError, match="Invalid template declaration"):
        ta.declared_name(value)


def test_repeated_columns_and_rows_are_all_read(ta, tmp_path):
    p = write(tmp_path, ["source name", "comment[sdrf template]", "comment[sdrf template]"],
              [["s1", "ms-proteomics v1.1.0", "human v1.1.0"],
               ["s2", "NT=ms-proteomics;VV=v1.1.0", "NT=cell-lines;VV=v1.1.0"]])
    assert ta.template_args(p) == ["-t", "cell-lines", "-t", "human", "-t", "ms-proteomics"]


def test_no_declaration_keeps_the_historical_default(ta, tmp_path):
    assert ta.template_args(write(tmp_path, ["source name"], [["s1"]])) == ["-t", "ms-proteomics"]
    p = write(tmp_path, ["source name", "comment[sdrf template]"], [["s1", "not applicable"]], name="PAD000001.sdrf.tsv")
    assert ta.template_args(p) == ["-t", "affinity-proteomics"]

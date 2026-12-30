"""Tests for the SDRF review gate in .github/scripts/sdrf_review.py.

Every dataset PR in this repository is judged by this script, and until now a change to it
ran nothing: both dataset workflows are path-filtered to `datasets/**`, so a PR touching only
`.github/scripts/` triggered no checks at all.

The cases below pin the behaviour the gate is relied on for, including the two things that
are easy to break silently: the advisory/blocking split, and the `--baseline` subtraction that
decides whether a pre-existing defect blocks an unrelated change.
"""

from __future__ import annotations

import pytest

BASE_HEADER = [
    "source name",
    "characteristics[organism]",
    "characteristics[organism part]",
    "characteristics[disease]",
    "characteristics[biological replicate]",
    "assay name",
    "technology type",
    "comment[label]",
    "comment[instrument]",
    "comment[cleavage agent details]",
    "comment[technical replicate]",
    "comment[fraction identifier]",
    "comment[data file]",
    "comment[sdrf template]",
    "factor value[disease]",
]


def row(src="PXD000001-Sample-1", organism="Homo sapiens", part="heart", disease="normal",
        bio="1", assay="r1", label="NT=label free sample;AC=MS:1002038",
        instrument="NT=Q Exactive;AC=MS:1001911", tech="1", frac="1", data="r1.raw",
        template="NT=ms-proteomics;VV=v1.1.0", factor="normal"):
    return [src, organism, part, disease, bio, assay,
            "proteomic profiling by mass spectrometry", label, instrument,
            "NT=Trypsin;AC=MS:1001251", tech, frac, data, template, factor]


class TestStructuralCheck:
    def test_clean_file_has_no_defects(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(assay="r1", data="r1.raw"),
                                     row(src="PXD000001-Sample-2", assay="r2", data="r2.raw")])
        assert gate.structural_check(str(p)) == (0, 0)

    def test_ragged_row_is_counted(self, gate, write_sdrf):
        good = row()
        p = write_sdrf(BASE_HEADER, [good, good[:-2]])
        ragged, _ = gate.structural_check(str(p))
        assert ragged == 1

    def test_coordinate_collision_is_counted(self, gate, write_sdrf):
        # identical (source, bio rep, tech rep, fraction, label); only the file name differs,
        # and comment[data file] is explicitly not an explainer
        p = write_sdrf(BASE_HEADER, [row(assay="r1", data="r1.raw"),
                                     row(assay="r2", data="r2.raw")])
        _, collisions = gate.structural_check(str(p))
        assert collisions == 1

    def test_label_channels_are_not_a_collision(self, gate, write_sdrf):
        """Multiplexed data legitimately repeats a coordinate once per label channel."""
        p = write_sdrf(BASE_HEADER, [
            row(label="NT=TMT126;AC=MS:1002623", data="mix.raw"),
            row(label="NT=TMT127N;AC=MS:1002624", data="mix.raw"),
        ])
        assert gate.structural_check(str(p))[1] == 0

    def test_a_descriptive_column_explains_a_repeated_coordinate(self, gate, write_sdrf):
        """A second design axis carried in another column is annotation, not collision."""
        p = write_sdrf(BASE_HEADER, [
            row(part="heart", assay="r1", data="r1.raw"),
            row(part="liver", assay="r2", data="r2.raw"),
        ])
        assert gate.structural_check(str(p))[1] == 0

    def test_empty_file_is_safe(self, gate, tmp_path):
        p = tmp_path / "empty.sdrf.tsv"
        p.write_text("", encoding="utf-8")
        assert gate.structural_check(str(p)) == (0, 0)


class TestContentCheck:
    def test_clean_file_reports_nothing(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(assay="r1", data="r1.raw"),
                                     row(src="PXD000001-Sample-2", assay="r2", data="r2.raw")])
        assert gate.content_check(str(p)) == {}

    def test_reserved_word_must_be_lowercase(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(disease="Not Available", factor="Not Available")])
        assert gate.content_check(str(p))["reserved_word_case"] >= 1

    def test_characteristics_take_a_bare_label(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(part="NT=heart;AC=UBERON:0000948")])
        assert gate.content_check(str(p))["characteristics_not_bare_label"] == 1

    def test_pandas_artifact_header_is_detected(self, gate, write_sdrf):
        header = list(BASE_HEADER)
        header[13] = "comment[sdrf template].1"
        p = write_sdrf(header, [row()])
        assert gate.content_check(str(p))["artifact_headers"] == 1

    def test_peak_list_data_file_is_advisory(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(data="r1.mzML")])
        found = gate.content_check(str(p))
        assert found["peak_list_data_file"] == 1
        assert "peak_list_data_file" in gate.ADVISORY

    def test_missing_factor_value_is_advisory(self, gate, write_sdrf):
        header = BASE_HEADER[:-1]
        p = write_sdrf(header, [row()[:-1]])
        found = gate.content_check(str(p))
        assert found["no_factor_value"] == 1
        assert "no_factor_value" in gate.ADVISORY

    def test_all_sentinel_factor_is_hollow_and_blocks(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(factor="not available"),
                                     row(src="PXD000001-Sample-2", assay="r2",
                                         data="r2.raw", factor="not available")])
        found = gate.content_check(str(p))
        assert found["hollow_factor_value"] == 1
        assert "hollow_factor_value" not in gate.ADVISORY

    def test_a_constant_real_factor_is_not_hollow(self, gate, write_sdrf):
        """A single-condition study has no contrast; the corpus norm is a constant value."""
        p = write_sdrf(BASE_HEADER, [row(factor="dilated cardiomyopathy"),
                                     row(src="PXD000001-Sample-2", assay="r2",
                                         data="r2.raw", factor="dilated cardiomyopathy")])
        assert "hollow_factor_value" not in gate.content_check(str(p))


class TestInstrumentVendorCheck:
    """A vendor's acquisition software writes its own container format."""

    @pytest.mark.parametrize("instrument,files,expected", [
        ("Q Exactive", ["a.d.zip", "b.d.zip"], 2),        # Thermo model, Bruker files
        ("timsTOF Pro", ["a.raw"], 1),                     # Bruker model, Thermo file
        ("Q Exactive", ["a.raw", "b.raw"], 0),
        ("timsTOF Pro", ["a.d.zip"], 0),
        ("timsTOF Pro", ["a.d.raw", "b.d.RAW"], 0),        # archived .d deposited as .d.raw
        ("timsTOF Pro", ["a.d.rar.RAW"], 0),
        ("Q Exactive", ["a.d.rar.RAW"], 1),
        ("timsTOF Pro", ["ctr1.raw.zip"], 0),              # .d folder in an archive named .raw.zip
        ("Q Exactive", ["a.raw.zip"], 0),
        ("TripleTOF 6600", ["a.raw.zip"], 1),
        ("timsTOF Pro", ["a.raw.zip", "b.raw"], 1),        # a plain .raw still counts
        ("timsTOF Pro", ["a.d.raw", "b.raw"], 1),          # a plain .raw still counts
        ("Q Exactive", ["rep.D.raw"], 0),                  # Thermo run whose stem ends in .D
        ("TripleTOF 6600", ["a.d.raw"], 1),
        ("Q Exactive", ["a.mzML"], 0),                     # converted, vendor-neutral
        ("Some Unlisted Analyzer", ["a.d"], 0),            # unrecognised model: silent
    ])
    def test_vendor_and_format(self, gate, instrument, files, expected):
        assert gate.instrument_vendor_check({instrument}, files) == expected

    def test_verified_container_is_limited_to_its_dataset(self, gate):
        files = ["a.raw"]
        assert gate.instrument_vendor_check({"timsTOF Pro 2"}, files, "PXD079851") == 0
        assert gate.instrument_vendor_check({"timsTOF Pro 2"}, files, "PXD000001") == 1
        assert gate.instrument_vendor_check({"timsTOF Pro 2"}, files) == 1
        # The exception covers the vendor whose container was found, not every vendor.
        assert gate.instrument_vendor_check({"ZenoTOF 7600"}, files, "PXD079851") == 1

    def test_several_instruments_any_may_match(self, gate):
        assert gate.instrument_vendor_check({"Q Exactive", "timsTOF Pro"},
                                            ["a.raw", "b.d.zip"]) == 0

    def test_unrecognised_model_among_several_is_silent(self, gate):
        # An Agilent Q-TOF writes .d folders, but its model name is not in the vendor list.
        assert gate.instrument_vendor_check({"Q Exactive Plus", "6550A iFunnel Q-TOF LC/MS"},
                                            ["a.raw", "b.d.zip"]) == 0

    def test_no_files_is_silent(self, gate):
        assert gate.instrument_vendor_check({"Q Exactive"}, []) == 0

    def test_reported_through_content_check(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(instrument="NT=Q Exactive;AC=MS:1001911",
                                         data="a.d.zip")])
        assert gate.content_check(str(p))["instrument_cannot_write_data_file"] == 1


class TestDeclaredTemplates:
    def test_parameter_spelling(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(template="NT=ms-proteomics;VV=v1.1.0")])
        assert gate.declared_templates(str(p)) == ["ms-proteomics"]

    def test_plain_spelling(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(template="ms-proteomics v1.1.0")])
        assert gate.declared_templates(str(p)) == ["ms-proteomics"]

    def test_repeated_column_collects_every_template(self, gate, write_sdrf):
        """A DIA file declares two templates in two columns of the same name.

        A plain csv.DictReader would keep only the last, so the gate reads raw indices.
        """
        header = list(BASE_HEADER) + ["comment[sdrf template]"]
        p = write_sdrf(header, [row() + ["NT=dia-acquisition;VV=v1.1.0"]])
        assert gate.declared_templates(str(p)) == ["ms-proteomics", "dia-acquisition"]

    def test_sentinel_is_not_a_template(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(template="not available")])
        assert gate.declared_templates(str(p)) == []


class TestParseSdrf:
    def test_all_declared_templates_are_validated_together(self, gate, write_sdrf, monkeypatch):
        header = BASE_HEADER + ["comment[sdrf template]", "comment[sdrf template]"]
        p = write_sdrf(header, [row() + ["NT=human;VV=v1.1.0", "NT=clinical-metadata;VV=v1.0.0"]])
        calls = []

        def run(command, **kwargs):
            calls.append(command)
            return gate.subprocess.CompletedProcess(command, 0, "Validation passed\n", "")

        monkeypatch.setattr(gate.subprocess, "run", run)
        assert gate.parse_sdrf_ok(str(p)) == (True, "Validation passed")
        assert calls == [[
            "parse_sdrf", "validate-sdrf", "--sdrf_file", str(p), "--use_ols_cache_only",
            "-t", "ms-proteomics", "-t", "human", "-t", "clinical-metadata",
        ]]

    def test_successful_exit_is_not_hidden_by_trailing_warning(
            self, gate, write_sdrf, monkeypatch):
        """Warnings may be written to stderr after the success message on stdout."""
        p = write_sdrf(BASE_HEADER, [row()])

        class Result:
            returncode = 0
            stdout = "Everything seems to be fine. Well done.\n"
            stderr = "WARNING: Validator type 'numeric' not found in registry\n"

        monkeypatch.setattr(gate.subprocess, "run", lambda *args, **kwargs: Result())
        assert gate.parse_sdrf_ok(str(p))[0] is True

    def test_nonzero_exit_fails_even_without_expected_tail(
            self, gate, write_sdrf, monkeypatch):
        p = write_sdrf(BASE_HEADER, [row()])

        class Result:
            returncode = 1
            stdout = ""
            stderr = "There were validation errors.\n"

        monkeypatch.setattr(gate.subprocess, "run", lambda *args, **kwargs: Result())
        ok, message = gate.parse_sdrf_ok(str(p))
        assert ok is False
        assert "validation errors" in message

    def test_no_column_returns_empty(self, gate, write_sdrf):
        header = [c for c in BASE_HEADER if c != "comment[sdrf template]"]
        r = [v for c, v in zip(BASE_HEADER, row()) if c != "comment[sdrf template]"]
        p = write_sdrf(header, [r])
        assert gate.declared_templates(str(p)) == []


class TestBaselinePath:
    def test_relative_path_resolves_inside_the_baseline(self, gate):
        got = gate._baseline_path("/base", "datasets/PXD1/PXD1.sdrf.tsv")
        assert str(got) == "/base/datasets/PXD1/PXD1.sdrf.tsv"

    def test_absolute_path_does_not_escape_the_baseline(self, gate):
        """Path('/base') / '/abs' returns '/abs', which would make the baseline the file
        itself and silently disable every check."""
        got = gate._baseline_path("/base", "/abs/datasets/PXD1/PXD1.sdrf.tsv")
        assert str(got).startswith("/base/")


class TestBaselineSubtraction:
    """The mechanism that decides whether a pre-existing defect blocks an unrelated change.

    Nothing else exercises it, and every new gate rule depends on it behaving this way.
    """

    def _counts(self, gate, before, after):
        base = gate.content_check(str(before))
        head = gate.content_check(str(after))
        return {k: v - base.get(k, 0) for k, v in head.items() if v - base.get(k, 0) > 0}

    def test_unchanged_pre_existing_defect_is_not_new(self, gate, write_sdrf, tmp_path):
        bad = [row(part="NT=heart;AC=UBERON:0000948")]
        before = write_sdrf(BASE_HEADER, bad, root=tmp_path / "base")
        after = write_sdrf(BASE_HEADER, bad, root=tmp_path / "head")
        assert self._counts(gate, before, after) == {}

    def test_an_increase_is_reported(self, gate, write_sdrf, tmp_path):
        before = write_sdrf(BASE_HEADER, [row(part="NT=heart;AC=UBERON:0000948")],
                            root=tmp_path / "base")
        after = write_sdrf(BASE_HEADER, [row(part="NT=heart;AC=UBERON:0000948"),
                                         row(src="PXD000001-Sample-2", assay="r2", data="r2.raw",
                                             part="NT=liver;AC=UBERON:0002107")],
                           root=tmp_path / "head")
        assert self._counts(gate, before, after)["characteristics_not_bare_label"] == 1

    def test_a_fix_is_not_reported_as_a_defect(self, gate, write_sdrf, tmp_path):
        before = write_sdrf(BASE_HEADER, [row(part="NT=heart;AC=UBERON:0000948")],
                            root=tmp_path / "base")
        after = write_sdrf(BASE_HEADER, [row(part="heart")], root=tmp_path / "head")
        assert self._counts(gate, before, after) == {}


class TestDroppedRuns:
    """A change that replaces a curated annotation with a small subset of it must not pass."""

    def _lost(self, gate, head, tmp_path, monkeypatch):
        # CI passes repo-relative paths (datasets/...), which is what the baseline mirrors.
        monkeypatch.chdir(tmp_path / "head")
        return gate.dropped_runs(str(head.relative_to(tmp_path / "head")), str(tmp_path / "base"))

    def _rows(self, n, ext="raw"):
        return [row(src=f"PXD000001-Sample-{i}", assay=f"r{i}", data=f"r{i}.{ext}")
                for i in range(1, n + 1)]

    def test_replacing_most_runs_is_counted(self, gate, write_sdrf, tmp_path, monkeypatch):
        write_sdrf(BASE_HEADER, self._rows(20), root=tmp_path / "base")
        head = write_sdrf(BASE_HEADER, self._rows(1), root=tmp_path / "head")
        assert self._lost(gate, head, tmp_path, monkeypatch) == (19, 20)

    def test_changing_the_extension_is_not_a_lost_run(self, gate, write_sdrf, tmp_path, monkeypatch):
        write_sdrf(BASE_HEADER, self._rows(5, "mzML"), root=tmp_path / "base")
        head = write_sdrf(BASE_HEADER, self._rows(5, "raw"), root=tmp_path / "head")
        assert self._lost(gate, head, tmp_path, monkeypatch) == (0, 5)

    def test_splitting_into_two_sdrfs_is_not_a_lost_run(self, gate, write_sdrf, tmp_path, monkeypatch):
        write_sdrf(BASE_HEADER, self._rows(4), root=tmp_path / "base")
        rows = self._rows(4)
        head = write_sdrf(BASE_HEADER, rows[:2], name="PXD000001.sdrf.tsv", root=tmp_path / "head")
        (head.parent / "PXD000001-2.sdrf.tsv").write_text(
            "\n".join(["\t".join(BASE_HEADER)] + ["\t".join(r) for r in rows[2:]]) + "\n")
        assert self._lost(gate, head, tmp_path, monkeypatch) == (0, 4)

    def test_expanding_an_archive_into_its_runs_is_not_a_lost_run(
            self, gate, write_sdrf, tmp_path, monkeypatch):
        write_sdrf(BASE_HEADER, [row(data="RawFiles.zip")], root=tmp_path / "base")
        head = write_sdrf(BASE_HEADER, self._rows(3), root=tmp_path / "head")
        assert self._lost(gate, head, tmp_path, monkeypatch) == (0, 0)

    def test_dropping_non_run_files_is_not_a_lost_run(
            self, gate, write_sdrf, tmp_path, monkeypatch):
        extras = ["checksum.txt", "library.tsv", "search.msf"]
        write_sdrf(BASE_HEADER, self._rows(2) + [row(src=f"x{i}", assay=f"x{i}", data=d)
                                                 for i, d in enumerate(extras)],
                   root=tmp_path / "base")
        head = write_sdrf(BASE_HEADER, self._rows(2), root=tmp_path / "head")
        assert self._lost(gate, head, tmp_path, monkeypatch) == (0, 2)

    def test_new_dataset_has_no_baseline(self, gate, write_sdrf, tmp_path, monkeypatch):
        (tmp_path / "base").mkdir()
        head = write_sdrf(BASE_HEADER, self._rows(3), root=tmp_path / "head")
        assert self._lost(gate, head, tmp_path, monkeypatch) == (0, 0)


MOD = "comment[modification parameters]"
LF = "NT=label free sample;AC=MS:1002038"
TMT_LABEL = "NT=TMT126;AC=MS:1002616"
TMT_MOD = "NT=TMT6plex;AC=UNIMOD:737;TA=K;MT=Fixed"
CARB = "NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed"
SILAC_MOD = "NT=Label:13C(6);AC=UNIMOD:188;TA=K;MT=Fixed"
HEAVY_K = "NT=Label:13C(6)15N(2);AC=UNIMOD:259;TA=K;MT=Variable"
TARGETED = "NT=targeted-proteomics;VV=v1.0.0"
SPIKE = "characteristics[spiked compound]"


def with_mod(mod, **kw):
    r = row(**kw)
    return r + [mod]


class TestLabelModificationConsistency:
    HEADER = BASE_HEADER + [MOD]

    def test_label_free_file_with_a_tmt_modification_blocks(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER, [with_mod(TMT_MOD)])
        found = gate.content_check(str(p))
        assert found["label_free_with_label_modification"] == 1
        assert "label_free_with_label_modification" not in gate.ADVISORY

    def test_label_free_file_with_a_silac_modification_blocks(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER, [with_mod(SILAC_MOD)])
        assert gate.content_check(str(p))["label_free_with_label_modification"] == 1

    def test_unlabelled_targeted_sample_can_include_heavy_standard(self, gate, write_sdrf):
        header = BASE_HEADER + ["comment[sdrf template]", MOD, SPIKE]
        p = write_sdrf(header, [
            row() + [TARGETED, HEAVY_K, "CT=mixture;CN=SIS peptides"],
            row(src="PXD000001-Sample-2", data="r2.raw") + [
                "targeted-proteomics v1.0.0",
                "NT=Label:13C(6)15N(4);AC=UNIMOD:267;TA=R;MT=Variable",
                "CT=mixture;CN=SIS peptides"],
        ])
        assert "label_free_with_label_modification" not in gate.content_check(p)

    def test_targeted_template_alone_does_not_exempt_a_heavy_label(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER + ["comment[sdrf template]", MOD],
                       [row() + [TARGETED, HEAVY_K]])
        assert gate.content_check(p)["label_free_with_label_modification"] == 1

    @pytest.mark.parametrize("spike", ["not applicable", "not available", ""])
    def test_every_heavy_row_needs_a_named_spiked_compound(self, gate, write_sdrf, spike):
        header = BASE_HEADER + ["comment[sdrf template]", MOD, SPIKE]
        p = write_sdrf(header, [
            row() + [TARGETED, HEAVY_K, "CT=mixture;CN=SIS peptides"],
            row(src="PXD000001-Sample-2", data="r2.raw") + [TARGETED, HEAVY_K, spike],
        ])
        assert gate.content_check(p)["label_free_with_label_modification"] == 1

    def test_targeted_template_does_not_exempt_a_different_rows_label(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER + [SPIKE], [
            with_mod(SILAC_MOD, template=TARGETED) + ["CT=mixture;CN=SIS peptides"],
            with_mod(SILAC_MOD, src="PXD000001-Sample-2", data="r2.raw") + ["CT=mixture;CN=SIS peptides"],
        ])
        assert gate.content_check(p)["label_free_with_label_modification"] == 1

    def test_targeted_template_does_not_exempt_a_tmt_label(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER + [SPIKE], [
            with_mod(TMT_MOD, template=TARGETED) + ["CT=mixture;CN=SIS peptides"],
        ])
        assert gate.content_check(p)["label_free_with_label_modification"] == 1

    def test_label_free_file_with_ordinary_modifications_is_clean(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER, [with_mod(CARB)])
        assert "label_free_with_label_modification" not in gate.content_check(str(p))

    def test_dimethylation_is_a_ptm_not_a_label(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER, [with_mod("NT=Dimethyl;AC=UNIMOD:36;TA=K;MT=Variable")])
        assert "label_free_with_label_modification" not in gate.content_check(str(p))

    def test_tmt_labelled_file_with_its_modification_is_clean(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER, [with_mod(TMT_MOD, label=TMT_LABEL)])
        found = gate.content_check(str(p))
        assert "label_free_with_label_modification" not in found
        assert "labelled_without_label_modification" not in found

    def test_tmt_labelled_file_without_the_modification_is_advisory(self, gate, write_sdrf):
        p = write_sdrf(self.HEADER, [with_mod(CARB, label=TMT_LABEL)])
        found = gate.content_check(str(p))
        assert found["labelled_without_label_modification"] == 1
        assert "labelled_without_label_modification" in gate.ADVISORY

    def test_file_without_a_modification_column_is_not_checked(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(label=TMT_LABEL)])
        found = gate.content_check(str(p))
        assert "labelled_without_label_modification" not in found


class TestRecordLabelClasses:
    def test_quantification_method_and_ptm_strings_give_the_classes(self, gate):
        rec = {"quantificationMethods": [{"name": "TMT"}],
               "identifiedPTMStrings": [{"name": "iTRAQ4plex-114 reporter+balance reagent acylated residue"}]}
        assert gate.record_label_classes(rec) == {"tmt", "itraq"}

    def test_dimethyl_modification_is_not_a_label_class(self, gate):
        rec = {"identifiedPTMStrings": [{"name": "dimethylated residue"}]}
        assert gate.record_label_classes(rec) == set()

    def test_missing_fields_give_no_classes(self, gate):
        assert gate.record_label_classes({}) == set()
        assert gate.record_label_classes(None) == set()


class TestRecordLabelCheck:
    def test_label_free_sdrf_against_a_tmt_record_is_a_defect(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row()])
        assert gate.record_label_defect(str(p), {"tmt"}) == {"label_contradicts_record": 1}

    def test_matching_class_is_clean(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(label=TMT_LABEL)])
        assert gate.record_label_defect(str(p), {"tmt"}) == {}

    def test_record_without_a_label_class_is_clean(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row()])
        assert gate.record_label_defect(str(p), set()) == {}

    def test_label_contradicts_record_is_advisory_until_strict(self, gate):
        assert "label_contradicts_record" in gate.ADVISORY


class TestRecordLabelsInMain:
    @pytest.fixture
    def patched(self, gate, monkeypatch):
        monkeypatch.setattr(gate, "parse_sdrf_ok", lambda path: (True, "ok"))
        monkeypatch.setattr(gate, "fetch_record", lambda acc: {"quantificationMethods": [{"name": "TMT"}]})

    def _file(self, write_sdrf, tmp_path):
        return str(write_sdrf(BASE_HEADER, [row()]))

    def test_default_run_makes_no_record_check(self, gate, write_sdrf, tmp_path, patched, capsys):
        assert gate.main([self._file(write_sdrf, tmp_path)]) == 0
        assert "label_contradicts_record" not in capsys.readouterr().out

    def test_record_labels_reports_an_advisory(self, gate, write_sdrf, tmp_path, patched, capsys):
        assert gate.main(["--record-labels", self._file(write_sdrf, tmp_path)]) == 0
        assert "label_contradicts_record" in capsys.readouterr().out

    def test_strict_record_labels_blocks(self, gate, write_sdrf, tmp_path, patched, capsys):
        assert gate.main(["--strict-record-labels", self._file(write_sdrf, tmp_path)]) == 1

    def test_unreachable_record_does_not_block(self, gate, write_sdrf, tmp_path, monkeypatch):
        monkeypatch.setattr(gate, "parse_sdrf_ok", lambda path: (True, "ok"))
        monkeypatch.setattr(gate, "fetch_record", lambda acc: None)
        assert gate.main(["--strict-record-labels", self._file(write_sdrf, tmp_path)]) == 0

    def test_defect_already_on_the_baseline_is_not_new(self, gate, write_sdrf, tmp_path, patched, monkeypatch):
        head = write_sdrf(BASE_HEADER, [row()], root=tmp_path / "head")
        write_sdrf(BASE_HEADER, [row()], root=tmp_path / "base")
        monkeypatch.chdir(tmp_path / "head")
        rel = str(head.relative_to(tmp_path / "head"))
        assert gate.main(["--baseline", str(tmp_path / "base"), "--strict-record-labels", rel]) == 0

    def test_defect_introduced_against_a_clean_baseline_blocks(self, gate, write_sdrf, tmp_path, patched, monkeypatch):
        head = write_sdrf(BASE_HEADER, [row()], root=tmp_path / "head")
        write_sdrf(BASE_HEADER, [row(label="NT=TMT126;AC=MS:1002616")], root=tmp_path / "base")
        monkeypatch.chdir(tmp_path / "head")
        rel = str(head.relative_to(tmp_path / "head"))
        assert gate.main(["--baseline", str(tmp_path / "base"), "--strict-record-labels", rel]) == 1


class TestGenericLabelling:
    def test_isotope_labeling_without_a_reagent_is_not_label_free(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER + [MOD], [with_mod(TMT_MOD, label="NT=isotope labeling;AC=PRIDE:0000310")])
        found = gate.content_check(str(p))
        assert "label_free_with_label_modification" not in found

    def test_generic_labelling_is_not_compared_with_the_record(self, gate, write_sdrf):
        p = write_sdrf(BASE_HEADER, [row(label="NT=isotope labeling;AC=PRIDE:0000310")])
        assert gate.record_label_defect(str(p), {"tmt"}) == {}

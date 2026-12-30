#!/usr/bin/env python3
"""Self-contained SDRF review gate for CI.

Runs the checks parse_sdrf is blind to -- coordinate collisions, ragged rows,
reserved-word casing, characteristics value encoding, hollow/missing factor values,
pandas artifact headers and peak-list data files -- plus parse_sdrf validation itself,
over the SDRF files given as arguments.
Canonical logic lives in the sdrf-harness package (validator.py); this is a
vendored, dependency-light copy so CI needs only sdrf-pipelines.

Usage: python sdrf_review.py [--baseline <dir>] [--record-labels | --strict-record-labels] <file.sdrf.tsv> [more...]
Exit 0 if all clean (warnings allowed), 1 if any defect.

With --baseline <dir>, structural and content defects are
reported only when the file INTRODUCES them: a file that already had N collisions on
the base branch (a copy of which lives at <dir>/<path>) and still has <= N is not
flagged, so a change that never touches the coordinate columns is not blocked by a
pre-existing defect. parse_sdrf validity is always checked in full.

--record-labels also compares the file's labelling (label free, TMT, iTRAQ, SILAC) with the
quantification method and modifications the PRIDE record states, and reports a contradiction
as an advisory. --strict-record-labels makes that contradiction a defect. A record that
cannot be fetched is skipped.
"""
import json
import re
import subprocess
import sys
import urllib.request
from collections import Counter
from pathlib import Path


def structural_check(path):
    lines = Path(path).read_text(encoding="utf-8", errors="ignore").splitlines()
    if not lines:
        return 0, 0
    h = lines[0].split("\t")
    rows = [ln.split("\t") for ln in lines[1:] if ln.strip()]
    ragged = sum(1 for r in rows if len(r) != len(h))
    def col(n):
        return h.index(n) if n in h else None
    bi, ti, fr = (col("characteristics[biological replicate]"),
                  col("comment[technical replicate]"),
                  col("comment[fraction identifier]"))
    # comment[label] is part of the identity: in multiplexed data (TMT/SILAC) the same
    # sample+replicate+fraction legitimately repeats once per label channel of one raw
    # file. Excluding the label flags every correct SILAC/TMT annotation as a collision.
    lb = col("comment[label]")
    collisions = 0
    if None not in (bi, ti, fr):
        need = max(x for x in (bi, ti, fr, lb) if x is not None)
        groups = {}
        for r in rows:
            if len(r) <= need:
                continue
            k = (r[0], r[bi], r[ti], r[fr]) + ((r[lb],) if lb is not None else ())
            groups.setdefault(k, []).append(r)
        dup = [v for v in groups.values() if len(v) > 1]
        # A collision is only a defect if the file does not record the distinction
        # anywhere. Multi-dimensional designs (a second fractionation scheme, an
        # enrichment arm, a preparation batch) repeat the coordinate legitimately and
        # carry the distinguishing value in another column, so a group that some
        # descriptive column separates completely is annotated, not colliding.
        # Identity columns are excluded: comment[data file] differing IS the collision,
        # and assay name/source name are derived run labels, not sample description.
        if dup:
            ignore = {"source name", "assay name", "comment[data file]", "comment[file uri]"}
            explainers = [i for i, name in enumerate(h)
                          if name.strip().lower() not in ignore
                          and (name.strip().lower().startswith(("characteristics[", "comment["))
                               or name.strip().lower().startswith("factor value["))]
            explained = any(
                all(len({r[i] if i < len(r) else "" for r in v}) == len(v) for v in dup)
                for i in explainers)
            collisions = 0 if explained else len(dup)
    return ragged, collisions


# Advisory findings: reported so they are visible, but they do not fail the gate.
# - peak lists are sometimes all a public deposit contains, so the annotation is
#   faithful to the data that exists and there is no vendor RAW to point at
# - a factor value is recommended, not required: a single-condition descriptive
#   study has no contrast to encode and a placeholder would be worse than none
ADVISORY = {"peak_list_data_file", "no_factor_value", "labelled_without_label_modification",
            "label_contradicts_record"}

SENTINELS = {"not available", "not applicable"}
RESERVED = SENTINELS | {"pooled", "normal"}
PEAK_LIST = (".mgf", ".mzml", ".mzxml")

# Labelling classes. Dimethylation is left out on purpose: "dimethyl" in a modification list
# is almost always the methylation PTM, not the labelling reagent, so it cannot settle the label.
LABEL_CLASSES = (
    ("tmt", re.compile(r"tmt|tandem mass tag", re.I)),
    ("itraq", re.compile(r"itraq", re.I)),
    ("silac", re.compile(r"silac|label:(?:13c|15n|2h)|\b(?:lys|arg)\s?(?:4|6|8|10)\b", re.I)),
)


def is_label_free(cell):
    """A comment[label] value that states no labelling (label free, or nothing)."""
    v = (cell or "").strip().lower()
    return not v or "label free" in v or "label-free" in v or v in SENTINELS


def label_classes(text):
    """Labelling classes (tmt, itraq, silac) named in a label or modification string."""
    return {name for name, rx in LABEL_CLASSES if rx.search(text or "")}


def record_label_classes(record):
    """Labelling classes the PRIDE record states in its structured fields.

    Only `quantificationMethods` and `identifiedPTMStrings` count: they are chosen by the
    submitter, unlike free text, where a method is often mentioned only to be contrasted.
    """
    if not record:
        return set()
    names = [str(q.get("name", "")) for q in record.get("quantificationMethods") or []]
    names += [str(p.get("name", p)) if isinstance(p, dict) else str(p)
              for p in record.get("identifiedPTMStrings") or []]
    return label_classes(" ".join(names))


def fetch_record(accession):
    """The PRIDE project record, or None when it cannot be read (never blocks a review)."""
    try:
        url = f"https://www.ebi.ac.uk/pride/ws/archive/v3/projects/{accession}"
        return json.load(urllib.request.urlopen(url, timeout=30))
    except Exception:
        return None


def sdrf_label_classes(path):
    """Labelling classes named in the file's comment[label] column. An empty set means label
    free; None means labelled with a generic term that names no reagent."""
    lines = Path(path).read_text(encoding="utf-8", errors="ignore").splitlines()
    if not lines:
        return set()
    H = [c.strip().lower() for c in lines[0].split("\t")]
    li = [i for i, c in enumerate(H) if c == "comment[label]"]
    cells = [c[i] for c in (ln.split("\t") for ln in lines[1:] if ln.strip()) for i in li if i < len(c)]
    classes = label_classes(" ".join(cells))
    # a generic value such as "isotope labeling" is labelled without naming the reagent
    if not classes and any(not is_label_free(c) for c in cells):
        return None
    return classes


def record_label_defect(path, record_classes):
    """The SDRF's labelling class shares nothing with what the record states."""
    if not record_classes:
        return {}
    classes = sdrf_label_classes(path)
    if classes is None or classes & record_classes:
        return {}
    return {"label_contradicts_record": 1}

# A vendor's acquisition software writes its own container format, so an instrument that
# could not physically have produced the deposited files is a hard contradiction -- one that
# needs no protocol text and admits no judgement. It catches an instrument copied from an
# archive's metadata dropdown without checking it against the deposit.
VENDOR_PATTERNS = (
    (re.compile(r"orbitrap|q\s*exactive|ltq|exploris|astral|velos|lcq|fusion|lumos|ascend",
                re.I), "thermo"),
    (re.compile(r"timstof|maxis|impact|amazon|hct|ultraflex|autoflex", re.I), "bruker"),
    (re.compile(r"triple\s*tof|qstar|q\s*trap|x500|zenotof", re.I), "sciex"),
    (re.compile(r"synapt|xevo", re.I), "waters"),
)
# `.d.raw` is ambiguous: repositories deposit archived Bruker .d folders under that name, and
# it is also a plain .raw run whose stem ends in ".d". It therefore only contradicts Sciex.
# `.d.rar.raw` names the archived .d folder explicitly, so only Bruker writes it.
# `.raw.zip` is an archive that the submitter named, so it can hold a Bruker .d folder too.
VENDOR_EXT = {
    "thermo": (".raw", ".raw.zip", ".d.raw"),
    "bruker": (".d", ".d.raw", ".d.rar.raw", ".raw.zip", ".d.zip", ".d.7z", ".d.tar",
               ".baf", ".yep", ".tdf", ".fid"),
    "sciex": (".wiff", ".wiff.zip"),
    # Waters .raw is a directory, usually deposited as an archive
    "waters": (".raw", ".raw.zip", ".d.raw"),
}
# Deposits whose files were opened and hold another vendor's container under a misleading
# extension. The deposited name stays in comment[data file], so the extension alone would
# contradict the instrument. List a dataset here only after reading its files.
VERIFIED_CONTAINERS = {
    # All 43 .raw files are POSIX tar archives of one Bruker .d folder each.
    "PXD079851": {"bruker": (".raw",)},
}
# Converted formats are vendor-neutral and never contradict an instrument.
NEUTRAL_EXT = (".mzml", ".mzxml", ".mgf")
ALL_VENDOR_EXT = tuple(sorted({e for exts in VENDOR_EXT.values() for e in exts} | set(NEUTRAL_EXT),
                              key=len, reverse=True))


def _vendor_of(instrument):
    """Manufacturer implied by an instrument model, or None if not recognised."""
    for pattern, vendor in VENDOR_PATTERNS:
        if pattern.search(instrument):
            return vendor
    return None


def instrument_vendor_check(instruments, data_files, accession=None):
    """Count files whose format the declared instrument's vendor cannot write.

    Silent whenever it cannot judge: an unrecognised model, no data files, or a file
    extension outside the known set. Several declared instruments means a row may
    legitimately match any of them, so a file only counts when NO declared instrument
    could have written it. `accession` applies the dataset's VERIFIED_CONTAINERS entry.
    """
    vendors = {_vendor_of(i) for i in instruments}
    # A model that is not recognised could have written any of the files.
    if not vendors or None in vendors or not data_files:
        return 0
    allowed = set(NEUTRAL_EXT)
    for v in vendors:
        allowed |= set(VENDOR_EXT[v])
        allowed |= set(VERIFIED_CONTAINERS.get(accession, {}).get(v, ()))
    bad = 0
    for f in data_files:
        low = f.lower()
        ext = next((e for e in ALL_VENDOR_EXT if low.endswith(e)), None)
        if ext and ext not in allowed:
            bad += 1
    return bad


def _baseline_path(baseline, f):
    """Map a reviewed file to its copy under <baseline>.

    Path(baseline) / "/abs/path" returns "/abs/path" -- an absolute argument would
    silently make the baseline the file itself and disable every check, so strip the
    anchor first and always resolve inside the baseline tree.
    """
    p = Path(f)
    rel = p.relative_to(p.anchor) if p.is_absolute() else p
    return Path(baseline) / rel


# A change that drops most of a dataset's runs replaces a curated annotation instead of
# improving it. Measured over main's history: of 8 merges that shrank a dataset (still
# annotated), 3 deliberate corrections removed 50-84% of runs; the only one above 90%
# (PXD001305, 110 -> 4 runs) was itself a regression. So >= 90% blocks, >= 25% is advisory.
DROPPED_RUNS_BLOCK = 0.9
DROPPED_RUNS_ADVISE = 0.25
ARCHIVES = (".zip", ".tar", ".tar.gz", ".tgz", ".gz", ".7z", ".rar")
# Search-engine output and companion files are not runs: re-pointing a row from one of
# these to the run's spectrum file must not count as losing a run.
NOT_RUNS = re.compile(r"\.(pep\.?xml|prot\.xml|mzid|tsv|txt|csv|out|dat|msf|md5|rawidx)(\.gz)?$", re.I)
RUN_SUFFIX = re.compile(r"(\.(scan|raw|wiff2?|d|mzml|mzxml|mgf|mzdata|xml|gz|bz2|tar)|_(dta|out))$", re.I)


def run_stem(name):
    """`X.wiff.scan`, `interact-X.pep.xml` and `X.mzXML_dta.tar.bz2` all map to `x`."""
    s = re.sub(r"^interact-", "", name.lower())
    while True:
        t = RUN_SUFFIX.sub("", s)
        if t == s:
            return s
        s = t


def run_stems(folder):
    """Runs referenced by every SDRF in a dataset folder, as lower-cased file stems.

    The stem drops the extension so re-pointing a run (.mzML -> .raw) is not a lost run,
    and the whole folder counts so splitting one SDRF into several (per instrument) is not.
    An archive (.zip, .tar.gz, ...) holds runs rather than being one, so replacing it with
    the runs inside it is not a lost run either.
    """
    stems = set()
    for f in sorted(Path(folder).glob("*.sdrf*")):
        if not f.name.endswith((".sdrf.tsv", ".sdrf")):
            continue
        lines = f.read_text(encoding="utf-8", errors="ignore").splitlines()
        if not lines:
            continue
        H = [c.strip().lower() for c in lines[0].split("\t")]
        idx = [i for i, c in enumerate(H) if c == "comment[data file]"]
        for ln in lines[1:]:
            r = ln.split("\t")
            for i in idx:
                v = r[i].strip() if i < len(r) else ""
                if (v and v.lower() not in SENTINELS and not v.lower().endswith(ARCHIVES)
                        and not NOT_RUNS.search(v)):
                    stems.add(run_stem(v))
    return stems


def dropped_runs(path, baseline):
    """(runs lost, runs on the base branch) for the dataset folder holding <path>."""
    base = run_stems(_baseline_path(baseline, path).parent)
    if not base:
        return 0, 0
    return len(base - run_stems(Path(path).parent)), len(base)


def content_check(path):
    """Defects parse_sdrf does not catch. Returns {defect_name: count}."""
    lines = Path(path).read_text(encoding="utf-8", errors="ignore").splitlines()
    if not lines:
        return {}
    hdr = lines[0].split("\t")
    H = [c.strip().lower() for c in hdr]
    rows = [ln.split("\t") for ln in lines[1:] if ln.strip()]
    d = Counter()

    # header mangled by pandas: comment[x].1 is NOT the same column as comment[x]
    d["artifact_headers"] = sum(1 for c in hdr if re.search(r"\]\.\d+$", c.strip()))

    if not rows:
        return {k: v for k, v in d.items() if v}

    def cell(r, i):
        return r[i].strip() if i < len(r) else ""

    for i, name in enumerate(H):
        for r in rows:
            v = cell(r, i)
            if not v:
                continue
            # reserved words MUST be lowercase (spec); parse_sdrf does not check this
            if v.lower() in RESERVED and v != v.lower():
                d["reserved_word_case"] += 1
            # characteristics take the bare ontology label, not NT=;AC=
            elif name.startswith("characteristics[") and "=" in v:
                parts = [p for p in v.split(";") if p.strip()]
                keys = set()
                pure = True
                for p in parts:
                    if "=" not in p:
                        pure = False
                        break
                    keys.add(p.split("=", 1)[0].strip().upper())
                if pure and keys == {"NT", "AC"}:
                    d["characteristics_not_bare_label"] += 1
        # vendor RAW, not peak lists
        if name == "comment[data file]":
            d["peak_list_data_file"] += sum(
                1 for r in rows if cell(r, i).lower().endswith(PEAK_LIST))

    # an instrument that cannot have written the deposited files
    ii = [i for i, c in enumerate(H) if c == "comment[instrument]"]
    fi_data = [i for i, c in enumerate(H) if c == "comment[data file]"]
    if ii and fi_data:
        instruments = {re.sub(r"^NT=|;.*$", "", cell(r, i)).strip()
                       for i in ii for r in rows if cell(r, i)}
        files = [cell(r, i) for i in fi_data for r in rows if cell(r, i)]
        bad = instrument_vendor_check(instruments, files, Path(path).parent.name)
        if bad:
            d["instrument_cannot_write_data_file"] = bad

    mi = [i for i, c in enumerate(H) if c == "comment[modification parameters]"]
    li = [i for i, c in enumerate(H) if c == "comment[label]"]
    if mi and li:
        mods = label_classes(" ".join(cell(r, i) for i in mi for r in rows))
        cells = [cell(r, i) for i in li for r in rows]
        labelled = label_classes(" ".join(cells))
        if all(is_label_free(c) for c in cells) and mods:
            # Targeted proteomics records isotope labels on spiked standards as
            # modifications, while comment[label] describes the sample itself.
            # The named standard separates this from a mislabelled SILAC sample.
            ti = [i for i, c in enumerate(H) if c == "comment[sdrf template]"]
            si = [i for i, c in enumerate(H) if c == "characteristics[spiked compound]"]
            targeted_standards = mods == {"silac"} and all(
                any(_template_name(cell(r, i)) == "targeted-proteomics" for i in ti)
                and any(cell(r, i) and cell(r, i).lower() not in SENTINELS for i in si)
                for r in rows if label_classes(" ".join(cell(r, i) for i in mi))
            )
            if not targeted_standards:
                d["label_free_with_label_modification"] = 1
        elif labelled - mods:
            d["labelled_without_label_modification"] = 1

    # factor value: must exist and must encode an actual contrast
    fi = [i for i, c in enumerate(H) if c.startswith("factor value[")]
    if not fi:
        d["no_factor_value"] = 1
    elif all(cell(r, i).lower() in SENTINELS or not cell(r, i)
             for i in fi for r in rows):
        d["hollow_factor_value"] = 1

    return {k: v for k, v in d.items() if v}


def _template_name(value):
    """Extract a template name from either supported declaration syntax."""
    value = value.strip()
    if not value or value.lower() in SENTINELS:
        return ""
    if "NT=" in value.upper():
        for part in value.split(";"):
            if part.strip().upper().startswith("NT="):
                return part.split("=", 1)[1].strip()
        return value
    return value.split(" v")[0].strip()


def declared_templates(path):
    """Template names the file declares in comment[sdrf template].

    Accepts both spellings the spec allows, `NT=<name>;VV=<version>` and `<name> v<version>`.
    Returns [] when the file declares none.
    """
    lines = Path(path).read_text(encoding="utf-8", errors="ignore").splitlines()
    if not lines:
        return []
    header = [c.strip().lower() for c in lines[0].split("\t")]
    idx = [i for i, c in enumerate(header) if c == "comment[sdrf template]"]
    if not idx:
        return []
    names = []
    for line in lines[1:]:
        if not line.strip():
            continue
        cells = line.split("\t")
        for i in idx:
            if i >= len(cells):
                continue
            v = _template_name(cells[i])
            if v and v not in names:
                names.append(v)
    return names


def parse_sdrf_ok(path):
    """Validate declared technology and sample templates together in one invocation."""
    templates = declared_templates(path) or ["ms-proteomics"]
    cmd = ["parse_sdrf", "validate-sdrf", "--sdrf_file", str(path), "--use_ols_cache_only"]
    for template in templates:
        cmd.extend(["-t", template])
    out = subprocess.run(cmd, capture_output=True, text=True)
    lines = (out.stdout + out.stderr).strip().splitlines()
    last = lines[-1] if lines else ""
    if out.returncode != 0:
        return False, f"[{', '.join(templates)}] {last[:180]}"
    return True, last[:200]


def main(argv):
    baseline = None
    strict = "--strict-record-labels" in argv
    check_record = strict or "--record-labels" in argv
    argv = [a for a in argv if a not in ("--record-labels", "--strict-record-labels")]
    records = {}
    if "--baseline" in argv:
        i = argv.index("--baseline")
        baseline = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    files = [a for a in argv if a.endswith((".sdrf.tsv", ".sdrf"))]
    if not files:
        print("no SDRF files to review")
        return 0
    failures = []
    for f in files:
        ragged, collisions = structural_check(f)
        # Baseline: subtract defects that already existed on the base branch so a change
        # that does not touch the coordinate columns is not blocked by a pre-existing defect.
        base_ragged = base_collisions = 0
        if baseline:
            bpath = _baseline_path(baseline, f)
            if bpath.exists() and bpath.stat().st_size > 0:
                base_ragged, base_collisions = structural_check(bpath)
        new_collisions = max(0, collisions - base_collisions)
        new_ragged = max(0, ragged - base_ragged)
        cont = content_check(f)
        base_cont = {}
        if baseline:
            bp = _baseline_path(baseline, f)
            if bp.exists() and bp.stat().st_size > 0:
                base_cont = content_check(bp)
        if check_record:
            acc = Path(f).parent.name
            if re.fullmatch(r"PXD\d+", acc):
                if acc not in records:
                    records[acc] = record_label_classes(fetch_record(acc))
                cont.update(record_label_defect(f, records[acc]))
                if baseline and bp.exists() and bp.stat().st_size > 0:
                    base_cont.update(record_label_defect(str(bp), records[acc]))
        new_cont = {k: v - base_cont.get(k, 0) for k, v in cont.items()
                    if v - base_cont.get(k, 0) > 0}
        ok, last = parse_sdrf_ok(f)
        problems = []
        if new_collisions:
            pre = f" (base had {base_collisions})" if base_collisions else ""
            problems.append(f"{new_collisions} new coordinate collisions{pre}")
        if new_ragged:
            problems.append(f"{new_ragged} new ragged rows")
        advisories = []
        for k, v in sorted(new_cont.items()):
            soft = k in ADVISORY and not (strict and k == "label_contradicts_record")
            (advisories if soft else problems).append(f"{v} {k}")
        if baseline:
            lost, base_runs = dropped_runs(f, baseline)
            if base_runs and lost / base_runs >= DROPPED_RUNS_ADVISE:
                msg = (f"{lost}/{base_runs} runs on the base branch are gone from "
                       f"{Path(f).parent.name} -- the current annotation may be better")
                (problems if lost / base_runs >= DROPPED_RUNS_BLOCK else advisories).append(msg)
        if not ok:
            problems.append(f"parse_sdrf: {last}")
        status = "OK" if not problems else "FAIL"
        note = ""
        if advisories:
            note = " — advisory: " + "; ".join(advisories)
        elif not problems and (collisions or ragged):
            note = f" — pre-existing {collisions} collisions/{ragged} ragged (not introduced here)"
        detail = "; ".join(problems)
        if problems and advisories:
            detail += " (advisory: " + "; ".join(advisories) + ")"
        print(f"[{status}] {f}" + (" — " + detail if problems else note))
        if problems:
            failures.append(f)
    print(f"\n{len(files) - len(failures)}/{len(files)} clean, {len(failures)} with defects")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

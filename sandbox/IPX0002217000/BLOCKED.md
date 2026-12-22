# BLOCKED: IPX0002217000 — sandbox draft, do not promote yet

This folder holds work-in-progress SDRFs for PXD019379 (PulseDIA method paper, iProX
IPX0002217000). They pass `parse_sdrf validate-sdrf`, `sdrf-tools structure`, `sdrf-tools check`,
`convert-openms` and (for two of three) `score` 100/100, but the independent review found
representation issues that need a decision before they can go to `datasets/`.

## Files

| file | content | shape |
|---|---|---|
| `IPX0002217000-mouse-liver.sdrf.tsv` | mouse liver benchmark: DIA 30-150 min, GPF/PulseDIA 2-5 injections, repA/B | 66 rows x 39 columns |
| `IPX0002217000-ecoli-ratio.sdrf.tsv` | mouse liver + E. coli 2:1/4:1/8:1; GPF 30 min vs DIA 60 min | 36 rows x 37 columns |
| `IPX0002217000-cca.sdrf.tsv` | human CCA tissue, 9 patients, tumor/normal, PulseDIA vs DIA | 62 rows x 41 columns |

164 raw files in total. The 5 non-raw deposit entries (Spectronaut/library/CSV/TSV) are not runs
and are not annotated.

## Verified from the accessible record / preprint

- Q Exactive HF (MS:1002523); all runs are DIA (conventional DIA, GPF and PulseDIA).
- PCT lysis (6 M urea / 2 M thiourea) and digestion with **Lys-C (1:40) + trypsin (1:50)**
  (bioRxiv 10.1101/787705 Methods).
- DIA m/z range 400-1200; OpenSWATH extraction MS1 20 ppm / MS2 30 ppm.
- Mouse liver benchmark: 5 gradients x 2 reps + GPF/PulseDIA 2-5 injections x 2 reps (66 files).
- Mouse liver + E. coli ratios 2:1/4:1/8:1, 4 samples each, 30 min GPF (2 injections) and
  60 min DIA (36 files).
- Human CCA: 9 patients, tumor/normal, PulseDIA (2 injections) and DIA (62 files).
- Every `comment[data file]` matches a deposited raw name verbatim.

## Independent review verdicts

Three fresh, isolated contexts reviewed one artifact each:

- `IPX0002217000-mouse-liver.sdrf.tsv` — **FAIL**: 1 important. `comment[fractionation method] =
  gas-phase fractionation` is bare free text in a PRIDE-controlled column and has no PRIDE term;
  use `not applicable` (the method is already in `factor value[method]` / `characteristics[method]`)
  or a genuine PRIDE:0000550 child.
- `IPX0002217000-ecoli-ratio.sdrf.tsv` — **FAIL**: 2 blockers + 2 important. The E. coli half of the
  mouse liver + E. coli mixture is not represented (only `Mus musculus`/`liver`/`tissue`);
  `characteristics[method]` and `characteristics[mix ratio]` are ad-hoc names not registered in
  TERMS.tsv; `gas-phase fractionation` free text; replicate/source semantics unsupported.
- `IPX0002217000-cca.sdrf.tsv` — **FAIL**: 3 important. The method split produces 36 `source name`
  values for 18 biological samples (PulseDIA + DIA of the same tissue); `characteristics[tissue
  type]` is not a valid ontology term (tumor/normal is better carried by `characteristics[disease]`
  / `factor value[disease]`); `characteristics[method]` holds technical acquisition metadata that
  belongs in a comment column (e.g. `comment[dia method]`).

All three passed spec structure, ontology checks, file mapping, deterministic validation and
`convert-openms`.

## What would unblock

1. A decision on how to represent the mouse liver + E. coli mixture (e.g. a separate spike-in row
   per SAMPLE-GUIDELINES, or a documented multi-organism convention).
2. A controlled-vocabulary solution for GPF/PulseDIA fractionation/method (no PRIDE term exists;
   `comment[dia method]` / `factor value[method]` with a documented free-text value).
3. The published Methods (J Proteome Res 2021, PMID 32975123, paywalled) for replicate semantics
   and the CCA sampling site.
4. A remodelling of the CCA source names so biological sample identity does not change with the
   acquisition method.

Once resolved: rebuild, re-validate, dispatch fresh independent reviews, then promote the folder
to `datasets/` with `git mv`.

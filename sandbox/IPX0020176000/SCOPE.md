# IPX0020176000 (PXD085822) — scope and evidence

Tranche 2, annotated 2026-12-17. `datasets/IPX0020176000/IPX0020176000.sdrf.tsv`,
23 rows x 38 columns, lf-normalised sha256
`f325e880ebba19c680bd61caa361d24b949ec2a298785c6c93faa78b01cf0c11`.

## Desk

- IPX0020176000 = one subproject IPX0020176001 "Proteomics of H1299-sm6A cells
  under ICD induction": 23 Bruker-free Thermo `2836-N.raw` vendor files,
  one search archive `txt.zip` and the PROXI XML. PXD085822, Homo sapiens,
  Q Exactive HF.
- No publication (PROXI `MS:1002858`, publication pending); Europe PMC returned
  no matching article for the deposit topic.
- `sampleProcessingProtocol` and `dataProcessingProtocol` in the iProX record are
  both empty. The deposit's own MaxQuant `summary.txt` is therefore the only
  per-file record: it supplies the arm map, the enzyme, the mod set and the label
  state.

## Per-file arm map (deposited, not inferred)

`summary.txt` (`Raw file` -> `Experiment`):

| raw | Experiment | raw | Experiment |
|---|---|---|---|
| 2836-1 | con-1 | 2836-16 | drug5-1 |
| 2836-2 | con-2 | 2836-17 | drug5-2 |
| 2836-3 | con-3 | 2836-18 | drug5-3 |
| 2836-4 | drug1-1 | 2836-19 | drug6-1 |
| 2836-5 | drug1-2 | 2836-20 | drug6-2 |
| 2836-6 | drug1-3 | 2836-21 | drug6-3 |
| 2836-7 | drug2-1 | 2836-22 | drug7-1 |
| 2836-8 | drug2-2 | 2836-23 | drug7-2 |
| 2836-9 | drug2-3 | 2836-24 | drug7-3 |
| 2836-11 | drug3-2 | 2836-12 | drug3-3 |

`2836-10.raw` (drug3-1) is in the search output but not deposited.

## Values and their source

| column | value | source |
|---|---|---|
| comment[data file] | `2836-N.raw`, 23 names | iProX file list / PROXI XML |
| source name, biological replicate | Experiment code and its `-N` | `txt/summary.txt` |
| characteristics[treatment] / factor value[treatment] | con, drug1..drug7 | `txt/summary.txt` `Experiment` |
| organism / organism part | Homo sapiens / lung | PROXI SpeciesList; Cellosaurus CVCL_0060 |
| cell line, cellosaurus accession, name | NCI-H1299, CVCL_0060 | title + Cellosaurus |
| disease | lung large cell carcinoma | Cellosaurus CVCL_0060 (NCIt C4450 = MONDO:0003050) |
| age, sex | 43Y, male | Cellosaurus CVCL_0060 donor |
| instrument | Q Exactive HF MS:1002523 | raw headers 2836-1/13/24 (`Q Exactive HF - Orbitrap MS`), PROXI |
| acquisition / label | DDA PRIDE:0000627 / label free MS:1002038 | raw ScanEvents (TopN, 40 s exclusion); summary Multiplicity 1 |
| cleavage agent | Trypsin/P MS:1001313 | `summary.txt` Enzyme=Trypsin/P, mode Specific |
| mods | CAM C fixed; Ox M variable; Acetyl protein N-term variable | `summary.txt` Fixed/Variable modifications columns |
| dissociation / CE | MS:1000422 / 28 NCE | raw `<Fragmentation_HCD EnergyType="normalized">28`, no stepped element |
| fragment tolerance | 20 ppm | `parameters.txt` `MS/MS tol. (FTMS)` |
| ms2 analyzer | orbitrap MS:1000484 | raw ScanEvent 2, resolution 30000 |

## Judgement calls a reviewer should attack

1. **Arm codes kept opaque.** `con`/`drug1..drug7` are deposited per file, so they
   are legal factor levels, but nothing deposited maps `drug1..drug7` to RSL3,
   erastin, MG132, LY294002, PPVI, rapamycin or elesclomol-CuCl2. Expanding them
   would invent the assignment.
2. **Cell line is the parental NCI-H1299.** The material is H1299-sm6A
   (METTL3 OE + ALKBH5 KO); Cellosaurus has no accession for the derivative.
   Cell-line-level disease/age/sex are the donor's, taken from Cellosaurus.
3. **Mods against `MS:1002864`.** The PROXI `ModificationList` says no PTMs; the
   deposited search output names Carbamidomethyl (C) fixed and
   Oxidation (M)/Acetyl (Protein N-term) variable, and search output outranks the
   repository field.
4. **`not available` where the deposit is silent**: precursor mass tolerance,
   passage number, culture medium, cell type.

## Validation

`parse_sdrf validate-sdrf` exit 0 (8 ontology warnings on the opaque treatment
labels), local spec 1.1.0 registry 0 errors, `sdrf-tools structure` OK,
`check --offline` CLEAN, repo CI `sdrf_review.py` OK, `score` 98/100.
`parse_sdrf convert-openms` stops on `precursor mass tolerance: not available`.

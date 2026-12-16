# IPX0011103000 / PXD060910 — scope

**Status: ANNOTATED (review pending).** One SDRF, 6 data rows x 35 columns.
SHA256 (LF-normalised) `d2ed68da31b4cdbfa6cf6d1d4f8d74ef6e45c2aa923c365b28455d06b34a2dd4`.

## What this deposit is

iProX IPX0011103000, subproject **IPX0011103001**, ProteomeXchange **PXD060910**
(PRIDE 404 — iProX-only deposit; PROXI resolves it with hostingRepository iProX).

* Title: *Proteomic Analysis of Soybean Leaves under Low - Nitrogen and High - Nitrogen Conditions*
* Organism: *Glycine max* (NCBI TaxID 3847)
* Publication: none — PROXI says "Dataset with its publication pending"; Europe PMC
  title search returned 0 hits
* Deposited: 6 Thermo `.raw` (LN-1/-2/-3, HN-1/-2/-3; 18.00 GB total), DIA-NN 1.8.1
  reports (`report.tsv`, `report-first-pass.tsv`, matrices, `prosit.csv`, `report.log.txt`),
  iProX XML
* Acquisition: Orbitrap Astral, DIA, 300-window m/z ladder, single FAIMS CV −40,
  HCD 26 NCE

## Rows

| source | file | condition | biological replicate |
|---|---|---|---|
| LN-1 | LN-1.raw | low nitrogen | 1 |
| LN-2 | LN-2.raw | low nitrogen | 2 |
| LN-3 | LN-3.raw | low nitrogen | 3 |
| HN-1 | HN-1.raw | high nitrogen | 1 |
| HN-2 | HN-2.raw | high nitrogen | 2 |
| HN-3 | HN-3.raw | high nitrogen | 3 |

## Templates (pinned)

`ms-proteomics@1.1.0`, `plants@1.1.0`, `dia-acquisition@1.1.0` — exactly one organism layer.

## Headline values and where they came from

| column | value | source |
|---|---|---|
| comment[instrument] | Orbitrap Astral (MS:1003378) | all six raw method summaries + iProX XML InstrumentList + PROXI |
| comment[proteomics data acquisition method] | PRIDE:0000450 | raw method "Experiment Name = DIA", 300-window table, DIA-NN library-free search |
| comment[scan window lower limit] | 380.422805 | raw UTF-16 "Mass List Table" first range 380.422805-382.4237145 |
| comment[scan window upper limit] | 980.695655 | same table, last range 978.6947455-980.695655 |
| comment[isolation window width] | 2.0009095 | constant end−start over all 300 contiguous windows |
| comment[dissociation method] | MS:1000422 | raw DIA scan event "Collision Energy Type = Normalized", "HCD Collision Energies (%) = 26" |
| comment[collision energy] | 26 NCE | same field, all six raws |
| comment[cleavage agent details] | Trypsin (MS:1001251) | deposited DIA-NN log `--cut K*,R*` |
| comment[modification parameters] | CAM fixed; Ox variable; Acetyl variable (protein N-term) | DIA-NN log `--unimod4`, `--var-mod UniMod:35`, `--var-mod UniMod:1;*n` |
| characteristics[organism part] | leaf | deposit description "Leaf samples were collected" |
| factor value[growth condition] | low nitrogen / high nitrogen | deposit title/description + run names LN-/HN- |

## Evidence notes

* The iProX XML `ModificationList` is `MS:1002864` ("No PTMs are included"). It is stale:
  the deposited DIA-NN parameter log names `--unimod4` and prints "Cysteine
  carbamidomethylation enabled as a fixed modification". Search output outranks the
  repository field, so carbamidomethyl is declared.
* All six raw 0–2 MiB blocks were read (method summary at byte 969650 in every file);
  the parsed 300-window tables are identical (SHA `6d8aadd67d779e73`), so the ladder is
  measured in each deposited file, not borrowed.
* `Number Of Scan Events = 299` in the method summary vs 300 contiguous table rows —
  the table's edges are used; the count field is disclosed as an inconsistency.

## Validation

* `parse_sdrf validate-sdrf` (unversioned) and a pinned 1.1.0 SchemaRegistry run: exit 0,
  0 errors, 2 cache-related warnings.
* `sdrf-tools structure` OK; `sdrf-tools check --offline` CLEAN; repo CI `sdrf_review.py`
  exit 0; `schema-check` and `manifest-coverage` exit 0.
* `parse_sdrf convert-openms -t2` exits 1 on `not available` precursor tolerance (converter
  requires numeric) — documented limitation.
* `sdrf-tools reconcile`: one MINOR `cleavage_agent_unsupported` because the deposit prose
  never describes digestion; the DIA-NN log is the source.

## Open items a reviewer should attack

1. `characteristics[developmental stage]` = "seedling development stage" is inferred from
   the germination protocol (6 d + 5 d), not individually staged.
2. Biological replicate numbers come from run-name suffixes; no sample sheet maps runs to plants.
3. `comment[precursor mass tolerance]` / `[fragment mass tolerance]` are `not available`
   because DIA-NN auto-optimised mass accuracy per run.
4. FAIMS CV −40 is a real acquisition parameter with no column in ms-proteomics 1.1.0.
5. `characteristics[sample type]` "study sample" triggers a stale-cache PRIDE warning
   (PRIDE:0001013 is the term).

# PXD048942 (iProX IPX0008053000): BLOCKED — mixed acquisition methods, no deposited protocol

Reviewed 2026-12-01 from the [iProX project](https://www.iprox.cn/page/project.html?id=IPX0008053000), the PX file list, run names, and the paper abstract (JACS 2024, DOI 10.1021/jacs.4c03922, PMID 39001877; paywalled).

## What the study is
Structural mass spectrometry of a G protein-coupled receptor (A2A; ligands CGS21680, NECA, ZM241385, Fg754, HMA) using **limited proteolysis MS (LiP-MS)** and **HDX-MS**. Instrument Q Exactive HF.

## What is resolvable (annotated here)
- 134 raw files; condition/ligand and method are encoded in the run names.
- Acquisition per file from the suffix: `_DDA` (32), `_DIA` (48), `_PRM` (36), and `HDXMS_*` (18).
- Organism *Homo sapiens*; label-free; condition factor (apo_highsalt/lowsalt, ligands, complexes, pk_1min, HDX time points).

## BLOCKED: why this is in `sandbox/`, not `datasets/`
- **Mixed acquisition methods in one deposit:** `sdrf-tools structure` reports `mixed-acquisition-methods` (DDA + DIA + PRM + HDX) and recommends annotating each acquisition method in its own SDRF. The community convention is separate suffixed SDRFs (e.g., `-dda`, `-dia`, `-prm`, `-hdx`).
- **No experiment/search protocol** deposited (iProX subProjectInfo is null), and the JACS paper is paywalled (ACS 403): the digestion enzyme (LiP trypsin vs HDX pepsin) and modifications cannot be confirmed. The single recorded amino-acid state is a best-effort.
- Consequently the file records the recoverable structure (condition, method, per-row acquisition, instrument, organism) but is not a finished `datasets/` annotation.

## What would unblock
Split by acquisition method into four SDRFs (DDA / DIA / PRM / HDX), each with its own enzyme/modifications/tolerances from the paper or a deposited search output; then contribute to `datasets/IPX0008053000/` with suffixed filenames.

## Validation
- parse_sdrf validate-sdrf (ms-proteomics): exit 0
- sdrf-tools check: CLEAN; reconcile: 1 MINOR (enzyme not in record, expected without a protocol); convert-openms SUCCESS
- sdrf-tools structure: `mixed-acquisition-methods` advisory (the reason this is sandbox/BLOCKED)

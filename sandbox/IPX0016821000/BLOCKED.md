# BLOCKED: IPX0016821000 (PXD077570) — no protocol, digestion enzyme unstated

No SDRF is provided. The deposit has raw files and DIA-NN reports but no protocol, so the required digestion enzyme cannot be sourced.

## What the deposit contains

- Subproject 1 (liver): SCIEX `.wiff`/`.wiff.scan`/`.wiff.quant` runs `40min-WT-SHAM1..5` and `40min-WT-pIONL1..5`, plus DIA-NN `report.pg_matrix.tsv` / `report.pr_matrix.tsv`.
- Subproject 2 (infraorbital nerve, trigeminal ganglion, spinal trigeminal nucleus caudalis): `40min-{ION,TG,STN}-WT-SHAM1..5` and `...-pIONL1..5` `.wiff` triples.
- PX XML: Mus musculus, TripleTOF 6600; no PubMed id; subproject protocol/summary fields are empty.

## Why no SDRF

`comment[cleavage agent details]` is required and permits only `not applicable` as a reserved word, so it cannot be `not available`. Nothing in the deposit states the protease: the protocols are empty, the DIA-NN reports carry no search settings, and the `.wiff` headers expose acquisition parameters but no enzyme. The two-group design (WT-SHAM vs WT-pIONL, 5 replicates) and the tissues are clear, but the SDRF cannot be validated honestly without the enzyme.

## Unblock

The digestion protocol (enzyme, missed cleavages, alkylation/reduction reagents) and confirmation that the pIONL and SHAM runs are the same 5 animals per tissue.

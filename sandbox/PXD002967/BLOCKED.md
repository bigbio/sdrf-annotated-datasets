# PXD002967 - BLOCKED

**Project:** Proteogenomic reanalysis of public human tissue proteomes against GENCODE (Wright et al. 2016, PMID 27250503, PMC4895710).
**Type:** reanalysis. The deposit holds no new acquisitions.

## What the deposit contains
Checked in the PRIDE file list (573 entries) and in the directory https://ftp.pride.ebi.ac.uk/pride/data/archive/2016/05/PXD002967/

- 189 `.mzML` files in the PRIDE list, classified RAW there (195 `.mzML` files in the directory)
- 189 `.mzTab`, 189 `.mzid`, 5 `.mgf`, one FASTA database (`Gencode20isoV2_TD_Jul14.fasta`)
- no `.raw`, `.d`, `.wiff` or other vendor file, and no archive that could hold one

The paper says where the spectra come from: PXD000561 (2,212 raw files) and two ProteomicsDB sets, PRDB000042 (1,087 raw files) and PRDB000012 (1,618 raw files). The deposited mzML files are centroided and were merged from many fractions per file (up to 2 GB each).

## Why no SDRF is proposed
- `comment[data file]` takes vendor raw files only, and the deposit has none.
- One mzML file stands for several raw runs. The deposit has no list that assigns the original raw names to the merged files, so a row per run cannot be written either.
- The samples belong to the original studies. An SDRF here would describe the same acquisitions a second time.

## What would unblock it
- Annotate the original deposits (PXD000561 and the two ProteomicsDB sets) from their own raw files, or
- a table from the submitters that lists the raw files (accession and file name) merged into each mzML file.

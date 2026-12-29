# PXD062155 / IPX0011452000 - BLOCKED

**Project:** Si-pgc-1alpha LNP prevents bladder cancer metastasis by inhibiting mitochondrial biogenesis and energy metabolism.
**Subproject IPX0011452001:** "Metabolic Reprogramming in Bladder Cancer", Mus musculus, LTQ.

## What the deposit contains
- Eight RAW runs: `LNP_T24_1..4` and `siPGC_1a_LNP_T24_1..4`.
- `Groups.xls`, which is a Proteome Discoverer peptide table (Annotated Sequence, Modifications, Qvality, Master Protein Accessions).
- A protocol that describes **metabolite extraction** and UPLC-Q/TOF metabolomics (MassLynx/MarkerLynx), while the instrument field says LTQ and the result table is a peptide search.

## Why no SDRF is proposed
The deposit is internally contradictory: the sample text is a metabolomics method, the result table is a proteomics peptide table, and the organism is declared as *Mus musculus* although the treated cells are the human T24 bladder-cancer line. It is not possible to decide from the deposit whether these eight runs are proteomics or metabolomics, nor whether the biological source is mouse tissue or human T24 cells.

An SDRF would have to choose one of these identities; both choices would contradict part of the deposit. The 4-vs-4 treatment structure is visible from the file names, but the assay type and organism are not resolvable.

## What would unblock it
Confirmation of the assay (proteomics vs metabolomics), the biological source (human T24 cells vs mouse model), and the search/acquisition metadata for the eight runs.

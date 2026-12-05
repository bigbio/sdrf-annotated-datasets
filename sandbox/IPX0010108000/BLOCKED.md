# IPX0010108000 (PXD057414)

BLOCKED: the deposit gives no specimen type and no protocol or search-parameter file, so the required
SDRF cells (organism part, material type, enzyme, acquisition) cannot be supported. No SDRF is
provided.

- iProX: IPX0010108000 — https://www.iprox.cn/page/project.html?id=IPX0010108000
- ProteomeXchange: PXD057414 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD057414
- Organism: Homo sapiens. Instrument: Orbitrap Fusion.
- Publication: Cancer Research 2025, PMID 41570327 (not open access).

## What is known

- Eight `.raw` runs `NR1-…`–`NR4-…` and `R1-…`–`R4-…_Proteomic_Profiling.raw` and a deposited
  `MS_identified_information.xlsx` whose Protein Quant sheet has `NR_1..NR_4` and `R_1..R_4`
  columns: four non-responders and four responders to gemcitabine plus cisplatin.
- Subproject IPX0010108001 carries only the organism and instrument; the project description is
  the paper abstract.

## Why blocked

1. **Specimen type absent.** Neither record nor abstract says whether these are tumour biopsies,
   serum or plasma, so `characteristics[organism part]` and `material type` cannot be filled.
2. **No protocol.** The enzyme (required, only 'not applicable' reserved), the acquisition mode and
   the labelling are not stated; the deposited workbook has per-sample intensities only. The
   independent review rejected documenting Trypsin/DDA/label-free as assumptions for required cells.
3. **The full text is closed**, so no supplementary methods could be consulted.

## What would unblock

- A sample table naming the specimen and the proteomics protocol (enzyme, labelling, acquisition),
  or the paper's Methods/supplementary.

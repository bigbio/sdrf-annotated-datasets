# PXD089312 - BLOCKED (too little information to map samples)

Dataset: "HLA-A02 presented peptides in different PDX and cell lines" (PRIDE, Orbitrap Fusion Lumos, DDA, PEAKS; human). 6 raw files: MSB69879A, MSB72893A, MSB73421A, MSB73422A, MSB74484A, MSB74485A.

## What is established
- Organism in PRIDE: Homo sapiens. Instrument: Orbitrap Fusion Lumos (raw headers agree, Waters nanoAcquity, 120 min method).
- Enzyme none (immunopeptidome); search: PEAKS, Swissprot human + ILIDWLVQV, variable Oxidation (M), Acetyl (protein N-term), Carbamidomethyl (C); 10 ppm precursor, 0.02 Da fragment; CID and EThcD.
- Raw-header sample labels only: MSB69879A "100fmol of AQUAs + 50% of Panc..." (label truncated); MSB72893A "50% of MDA-MB-231"; MSB73421A "50% of 155"; MSB73422A "50% of 360"; MSB74484A "50% of #1"; MSB74485A "50% of #2". Peptide-table column of MSB72893A is named "73IP".

## Why blocked
- No publication is linked in PRIDE, and Europe PMC and web searches found no paper, preprint or supplement describing the study.
- The labels 155, 360, #1, #2 are not resolved: which are PDX tumours and which are cell lines, tissue/disease, and the cell line behind "Panc..." are not stated anywhere. Guessing would invent sample metadata.
- Which runs are whole HLA-A02 immunoprecipitations and which are TCRm-antibody IPs (and which antibody) is not stated; only one peptide table hints at "73IP". Peptide-length/motif patterns are not proof.
- No information on biological replicates, PDX passage/host, or HLA typing.
- The deposit also holds only 6 runs with unequal designs (spiked AQUA peptides in one run), so no safe factor-value design can be built.

## Needed to unblock
The sample sheet or paper from the submitter (run to sample/PDX/cell line and IP antibody mapping).

No SDRF, manifest or provenance record was produced. Public evidence: https://www.ebi.ac.uk/pride/archive/projects/PXD089312 (DOI 10.6019/PXD089312).

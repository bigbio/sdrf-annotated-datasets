# PXD016428 - deglycopeptides-18O

Status: BLOCKED (one unresolved check; annotation complete, external review pending).

- Rows: 6; columns: 42; runs: 6 of the 54 deposited raw files (the four SDRF files together cover all 54).
- Organism: Homo sapiens. Material: blood plasma, one pool of healthy controls and one of papillary thyroid carcinoma patients; three technical replicates of each pool.
- Templates: ms-proteomics, human, clinical-metadata, oncology-metadata (human cancer patient plasma).
- Evidence: PRIDE record and protocols; supplement (figshare 10.1021/acs.jproteome.9b00557.s001 and .s002); deposited Results.rar; instrument method in the raw files. PMID 31860302; doi 10.1021/acs.jproteome.9b00557 (abstract only, full text closed).

## Blocker

`sdrf-tools rules` reports a label blocker because the PRIDE field quantificationMethods says iTRAQ. The protocols have no labelling step, the deposited search output has no iTRAQ modification, and the MS2 first mass (120) lies above the iTRAQ 114-117 reporters. The annotation is kept label free. A curator has to accept this, or the PRIDE record has to be corrected.

## Limitations

- Publication full text not read.
- Donor number, age, sex and ancestry not available.
- Replicate level (preparation or injection) not stated.
- Raw file names say serum; the protocol says plasma (plasma used).
- enrichment process is free text.
- Proteome and deglycopeptide tolerances are MaxQuant defaults inferred from the protocol statement.
- The glycan compositions searched by pGlyco are not expressed as modification parameters.
- Existing-annotation lookup on GitHub failed; only a local checkout was checked.

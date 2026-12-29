# PXD061642: blocked (no SDRF built)


## Findings
- raw.zip holds two nested timsTOF Pro 2 runs, 7388.d and 7389.d; their SampleInfo.xml name them 2_MWY-23-3701-a2_DIA_mouse_052a / 054a (21 Dec 2023) without any condition.
- identification.zip Proteins_Summary/Peptides_Summary have sample columns con, vsv, igG (three). One sample has no deposited raw file and no source says which of 052a/054a is con or vsv (or igG).
- Also a mismatch to note: the paper methods (PMID:40195307) describe NCM460 (human) lysates for the pull-down while the deposit and search are mouse (UP000000589); the Fig. 7 scheme uses mouse epithelium for RNA-seq. PRIDE states biotin-Lactobacillus pull-down of mouse rectal membrane protein.

## Tried
PRIDE record, full text, both result tables, range reads of both inner zips (SampleInfo.xml). No parameter or design file is deposited.

## To unblock
The submitters or provider (Metware, project MWY-23-3701-a2) statement of which run is con, vsv and igG.

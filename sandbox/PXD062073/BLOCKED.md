# PXD062073

**Reason:** The paper (doi:10.1038/s41556-026-01890-3, PMID 41748941) could not be read, and the PRIDE record alone does not state what SB_2_106_Mito_DDA_mix.raw holds, whether the four runs SB_2_106_Mito_R1 to R4 are biological replicates, whether any of them is a SILAC label swap, or which yeast strain and Ayr1 overexpression construct were used.

**Unblock:** The article's Methods, figure legends and supplementary tables (institutional access, or a retry of the publisher site), or a statement from the submitters, giving: the content of the DDA_mix run, the replicate design and label orientation of R1 to R4, and the strains.

## What the record does establish

- Organism Saccharomyces cerevisiae; isolated mitochondria; instrument Orbitrap Fusion Lumos; data-independent acquisition with a DDA run used for the library.
- SILAC: wild-type cells light (Lys0, Arg0), Ayr1-overexpressing cells heavy (Lys8, Arg10); 100 ug of each channel mixed. The protocol states this without mentioning a label swap.
- Trypsin; fixed propionamide (Cys); variable oxidation (Met) and protein N-terminal acetylation; Spectronaut 15.6. The protocol also lists Arg8 and Lys4 as library labels.
- The Spectronaut experiment file stores run labels Mitoprep_SILAC_R1 to R4 for the four raw files. These labels do not say that the runs are independent biological replicates.

## What was checked

- PRIDE project, file list and checksum file: https://www.ebi.ac.uk/pride/archive/projects/PXD062073 and https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/01/PXD062073/
- Deposited SILAC_analysis.sne: searched as a stream for run labels and a few condition and gene-name strings (not parsed). The hybrid library .kit was not searched.
- Europe PMC: abstract only, no full text or supplementary files. https://europepmc.org/article/MED/41748941
- Publisher article page and Supplementary Information file 1: HTTP 503 (service unavailable) on repeated attempts; supplementary files 2 to 6 (.pdf and .xlsx names) gave the same on one attempt. https://www.nature.com/articles/s41556-026-01890-3
- OpenAlex: closed access. FreiDok record without a full text: https://freidok.uni-freiburg.de/data/279014
- Europe PMC preprint search, Crossref posted-content search, figshare and web search: no preprint or open copy found.

No SDRF draft was written.

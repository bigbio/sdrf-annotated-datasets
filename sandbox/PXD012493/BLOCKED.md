# PXD012493 (Trincr1 RNA pull-down MS in mouse ESCs)

**Reason:** Four of the six raw files (16-375_LYP1202 case-1, case-2, control-1, control-2) have no public description. The only MS experiment in the record and the paper is an RNA pull-down on adipic acid dihydrazide beads (bait Trincr1 T3, control T5), but all four deposited Mascot exports are dominated by mouse IgG1 heavy and kappa light chains (an antibody-based capture), with strong TRIM71 signal in both case runs (345 and 315 significant matches) and little or none in the controls (0 and 2). They also lack SART3, RANBP1, KPNB1, LSG1, PSME4 and L1TD1, which Fig. 5d lists as identified in both reported pull-down experiments, so this batch cannot be the second experiment as published. What case and control mean for these runs, and whether -1 and -2 are biological or technical replicates, is not stated anywhere.

**Unblock:** The submitters state for each 16-375_LYP1202 raw file the capture method (bait RNA or antibody), the input cells, what case and control are, and the biological and technical replicate; and whether the second Fig. 5d experiment was deposited.

## What is usable

PXD012493.sdrf.tsv is a partial annotation of the two 16-093_LYP0329 runs only (case = T3 pull-down, control = T5). The case run identifies all nine proteins of Fig. 5d (SART3, EIF2S1, TRIM71, RANBP1, KPNB1, L1TD1, LSG1, SLC25A5, PSME4) and has no antibody chains. The case-to-T3 assignment is inferred from this and the paper; no source names the bait per file. It must not be published as the complete dataset.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD012493 (submission type PARTIAL; 6 raw, 12 CSV).
- All 12 Mascot CSV exports: https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/02/PXD012493/
- First 200 kB of each raw file (sample name, method, run time stamps). No full raw file was read.
- Paper: https://doi.org/10.1038/s41467-019-08911-w (PMC6433952), full text and Fig. 5.
- Supplementary Information PDF (MOESM1) and peer review file (MOESM2), from the Europe PMC supplementaryFiles archive (download truncated after these members). The two spreadsheets are RIP-seq and RNA-seq tables by their sheet names.
- The accession is in neither datasets/ nor sandbox/ of the local checkout.

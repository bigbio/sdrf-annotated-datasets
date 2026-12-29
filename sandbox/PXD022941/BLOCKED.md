# PXD022941: blocked

Reason: 6 of the 30 deposited raw files are direct-infusion runs of purified standards (bovine ubiquitin, horse cytochrome c, horse myoglobin), and no source states the tissue they were purified from. The curation rules reject both `not available` and `not applicable` as organism part for these organisms, so these runs cannot be annotated. The independent review failed the yeast-only SDRF as incomplete.

Unblock: The submitter gives the source tissue or the Sigma catalogue numbers of the three standards, or a maintainer accepts a yeast-only scope or a way to express purified protein standards.

## Established
- PXD022941.sdrf.tsv covers the 24 yeast (Saccharomyces cerevisiae Y1788) top-down runs: GELFrEE fractions 3 and 4, four fragmentation schemes, three technical replicates. The review found these rows in agreement with the raw scan events, the paper, the supplement and the search parameters. It passes validation with warnings only.
- Not in the SDRF: ub_hcds.RAW, ubi_schemes.RAW, cyto_hcds.RAW, cyto_schemes.RAW, myo_hcds.RAW, myo_schemes.RAW. myo_hcds.RAW holds 57 MS1 scans and no MS2.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD022941
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8783543/ (PMID 33754701)
- https://ndownloader.figshare.com/files/27057761 (supplement)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/06/PXD022941/pTop_parameters.docx

# PXD046533 - blocked

**Reason:** Not MS proteomics. The deposit is the metabolomics half of a metabolomics/proteomics study; its runs measure metabolites, so no proteomics SDRF applies. The proteomics half is deposited separately as PXD046554, which already has an SDRF in datasets/.

**Unblock:** None for a proteomics SDRF. Annotate the proteomics runs under PXD046554. Only submitter or curator evidence that PXD046533 holds protein-level acquisitions would reopen this.

## What was checked

- PRIDE record: title ends "(Metabolomics Section)"; the data processing protocol sends metabolomics wiff files to DaDIA and proteomics wiff files to DIA-NN; otherOmicsLinks names PXD046554.
  https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD046533
- File list (85 files): SWATH runs for cell, serum and tissue and runs for CN_1-6 and MD_1-6, each in positive (POS) and negative (NEG) ion mode, plus Result.xlsx.
  https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD046533/files/all
- Result.xlsx (sheets cell, serum, tissue, CN&MD): the rows examined are metabolite annotations with m/z and retention time (for example 16-Hydroxyhexadecanoic acid, 2-Furoic acid, 12(13)-EpOME).
  https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/12/PXD046533/Result.xlsx
- Companion record PXD046554: title ends "(Proteomics Section)"; its files are a separate set of wiff runs.
  https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD046554
- Publication: doi 10.1021/acs.analchem.3c03785 (PMID 38095040). Europe PMC reports it as not open access with no supplementary files there; only the abstract was read.
  https://europepmc.org/article/MED/38095040

Raw file headers were not read.

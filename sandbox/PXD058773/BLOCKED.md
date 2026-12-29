# PXD058773: BLOCKED

**Reason:** No public source states which TMT11 channel holds which temperature, ZnCl2 concentration or reference sample in the TMT-DDA runs (TPCA soluble and insoluble, I-PISA ten-concentration, I-PISA five-concentration soluble and insoluble).

**Unblock:** The submitters provide the channel-to-sample table for each TMT plex (channel, temperature or concentration, soluble or insoluble, replicate, reference channel), and which deposited raw files belong to which plex, including the five-concentration I-PISA runs named 5_PISA_Insol.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD058773
- Article Methods, Results and Data Availability: https://europepmc.org/article/PMC/PMC12829148 (TMT 11-plex, one plex per replicate and condition; no channel assignment).
- Supplementary figures (mmc9.pdf, Fig. S1) and Table S1 (mmc1.xlsx): values are labelled by condition, temperature or concentration and replicate, not by channel. Supplementary files: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12829148/supplementaryFiles
- Deposited search output 20230614_TR_TPCA_IPISA_Insol_Rep1_Rep2_Rep3.mzid.gz: no sample annotation per channel was seen in the fields searched.
- Figshare peptide report TMT_TPCA_IPISA_Insol_Full_PD_Report.xlsx (https://doi.org/10.6084/m9.figshare.29089946): abundance columns are named by file number and channel with sample type "Sample" and no temperature or concentration.

Matching Table S1 abundances against the channel abundances of the report would be inference from the data, not a statement by a source, and was not done. The 36 GB PD .msf file was not downloaded.

## Draft kept

PXD058773-dia.sdrf.tsv covers the label-free diaPASEF runs (171 runs), whose sample assignment is stated in supplementary Tables S3 and S7. It can be used on its own if a maintainer accepts a partial annotation of the dataset.

`sdrf-tools rules` reports one label blocker on this draft because the PRIDE record lists TMT modifications. The TMT labelling belongs to the DDA runs; the Methods describe the DIA experiments as label-free.

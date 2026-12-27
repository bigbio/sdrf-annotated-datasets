# PXD015458: BLOCKED (TMT channel-to-sample map not established)

## Reason
All 119 runs are TMT10-labelled. Which temperature (TPP-TR) or temperature x panobinostat
concentration (2D-TPP) each of the ten channels carries, and which temperature pair each of the
six 2D-TPP sample sets carries, is not stated in any source that could be read. No SDRF was built:
every row would need an assumed channel assignment, and the channel assignment is the sample identity.

## What is established
- Mouse (Mus musculus) liver crude extract, livers from Charles River (paper Methods). Strain, sex and age are not stated.
- Two experiments (deposited sample_mapping_TSA_in_tissues.xlsx; set numbers match the file names):
  - 2D-TPP, panobinostat: sets P0171258, 268, 278, 288, 298, 308 (13, 13, 13, 13, 11, 8 fractions; 71 files).
    Vehicle plus 5, 1, 0.14, 0.02 uM, 15 min at 25 C; 12 temperatures from 42 to 64 C; two consecutive temperatures per TMT10 set.
  - TPP-TR, vehicle: sets P0171358, 368 (24 fractions each; 48 files). Ten temperatures from 37 to 66.3 C.
- The mapping sheet writes the set names with other suffix letters (D or C) than the files (B). Numbers agree.
- Not stated: the individual temperatures, their channel order, the concentration order across channels, and the set-to-temperature-pair assignment.
  The usual order (rising temperature or concentration with rising reporter mass) is a convention, not evidence for this study.

## Sources checked
- PRIDE record and file list: no channel information.
- sample_mapping_TSA_in_tissues.xlsx (both sheets): experiment, set and instrument names only.
- Mascot .dat headers (all 238; two database searches per run): search settings only, no quantitation or sample block.
  Only the first 12 kB of each was read.
- Paper main text and Methods (author-hosted PDF, huber.embl.de): design as above, no channel table.
  Methods point to Supplementary Data 22 as the overview of all LC-MS/MS experiments.
- Publisher supplementary files and article page: the server answered HTTP 503. Not read; no workaround attempted.
- Europe PMC: no PMCID, no supplementary files for the article or the preprint (10.1101/500306).
- bioRxiv preprint pages: HTTP 429 on two attempts. Not read.
- figshare (search by DOI): nothing. Zenodo (keyword search): no matching record. GitHub repository search: nothing found.
  The paper says analysis code is available on request.
- Other deposits of the study: file lists only (PXD015397, PXD015427, PXD016277) show no channel layout for these runs.
- The deposited .raw.rar files were not opened. Raw headers would not be expected to name the TMT samples.

## What would unblock
Supplementary Data 22 of the paper (if it lists the layout), or from the submitters: for each of the eight
sample sets, the temperature and panobinostat concentration (or vehicle) in each TMT10 channel.

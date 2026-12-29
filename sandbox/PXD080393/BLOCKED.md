# PXD080393 blocked

**Reason:** No source that could be read states which sample 506 of the 1412 deposited .lcd runs hold (no-sample-map). Table S1 of the paper (doi:10.1016/j.xcrm.2026.103048) lists 906 samples and matches 906 files. The remaining 506 are 500 PRT_<participant>-<sample>.lcd files absent from Table S1 (452 from participants whom Table S1 lists with one sample, 48 from participants it does not list) and 6 files ending in -NC (PRT_G066H-NC, PRT_G098F-NC, PRT_G430G-NC, PRT_G457G-NC, PRT_G463B-NC, PRT_G602J-NC). Their collection day and hour, and for 48 runs the sex, are not stated; "NC" is not explained.

**Unblock:** A run-level table giving sample type, day of life, hour of life and sex for the 506 runs, and the meaning of "NC". The deposited GAMMAIN_SINGLEOMICS_PRT_META.csv may hold it: its download returned HTTP 403 on 2026-12-29. Otherwise the submitters can provide it.

## Draft

PXD080393.sdrf.tsv is a partial draft covering only the 906 runs that Table S1 describes. The other deposited runs are the files in the PRIDE file list that the draft does not name.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD080393 (the description states 906 samples; the deposit holds 1412 .lcd files).
- GAMMAIN_SINGLEOMICS_PRT.csv (protein matrix, 1369 rows named PlateN_ <participant>-<sample>): gives no sample metadata.
- GAMMAIN_SINGLEOMICS_PRT_META.csv: HTTP 403, not read. https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/08/PXD080393/GAMMAIN_SINGLEOMICS_PRT_META.csv
- Paper full text and supplementary files: https://europepmc.org/articles/PMC13710135
- Analysis code: https://doi.org/10.5281/zenodo.21610625 (reads metadata tables that are not deposited there).
- ImmPort SDY1538, named by the paper: not accessed.
- Header of one raw file, PRT_G001D-7F74.lcd (instrument configuration).

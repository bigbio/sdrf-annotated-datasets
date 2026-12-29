# PXD053173: blocked

**Reason:** No source states which 2D-DIGE gel, and so which biological samples, any of the 146 excised spots came from. Each deposited run is one gel spot, and each analytical gel held a different pair of samples plus a Cy2 internal standard.

**Unblock:** Submitters state, for each spot, the gel it was excised from (or that all spots came from a preparative gel, and what was loaded on it). A maintainer could instead decide that spot runs may be written as one pooled sample with the cryopreservation stage not available.

## What was checked

- PRIDE record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD053173 (Gel-based experiment, 2D-DIGE, MALDI TOF/TOF, Meleagris gallopavo spermatozoa). It says spots of interest were excised, not from which gel.
- PRIDE file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD053173/files/all . 438 files: 146 spots, each with .zip, .mgf and .dat.
- Publisher supplementary tables of doi:10.1016/j.theriogenology.2025.117473 (article is subscription only; full text not read):
  - https://ars.els-cdn.com/content/image/1-s2.0-S0093691X25001992-mmc1.zip (Table 1): 9 gels, each with Cy2 internal standard plus two of Fresh 1-6, Equilibrated 1-6, Cry 1-6 in Cy3/Cy5.
  - https://ars.els-cdn.com/content/image/1-s2.0-S0093691X25001992-mmc2.zip (Table 2): the same arrangement for the other sample type.
  - https://ars.els-cdn.com/content/image/1-s2.0-S0093691X25001992-mmc3.zip (Table 3): 146 spot numbers, identical to the 146 deposited spot numbers. No gel column.
  - https://ars.els-cdn.com/content/image/1-s2.0-S0093691X25001992-mmc4.zip (Table 4): 27 extracellular fluid spots (the companion deposit PXD051615). No gel column.
- DataCite record of the authors' RepOD deposit doi:10.18150/2mrybx: https://api.datacite.org/dois/10.18150/2mrybx . It assigns Table 1 to spermatozoa and Table 2 to extracellular fluid, and lists gel images, two annotated spot maps (Supplementary Fig. 1A, 1B), tables and western blots. It lists no spot picking record.
- One spot archive (spot_642.zip) and one search result (spot_1468.dat): MALDI target position and acquisition folder names only. These names were not decoded.
- The RepOD files themselves were not opened: the repository's search API answered with a bot check, which was not bypassed.

## Other notes

- The DataCite description says the internal standard combined 12 samples, while Table 1 lists 18 spermatozoa samples.
- The search output of spot_1468 records: trypsin, 1 missed cleavage (PFA=1; PRIDE text says max 2), carbamidomethyl (C) fixed, oxidation (M) variable, 100 ppm, 0.7 Da, MALDI-TOF-TOF.
- No draft SDRF was written.

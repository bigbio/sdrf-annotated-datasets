# PXD017848: blocked, no instrument raw files

Collett et al. 2020, Molecules 25:3477 (PMID 32751696, doi:10.3390/molecules25153477): recombinant
*Fasciola hepatica* calreticulin and triose phosphate isomerase, 1-DE and 2-DE gel pieces, LC-MS/MS on an
Agilent 6550 iFunnel Q-TOF.

## What was tried

- PRIDE project record and full file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD017848/files/all,
  82 files): no vendor raw data (no Agilent `.d`, archived or otherwise).
- The 17 files PRIDE files under category RAW are `.dat` files. The one opened (180124-Sample27.dat) is a
  Mascot search result, not acquisition data.
- The rest are peak lists (`.mgf`), `mzid` and `mzTab` results.

`comment[data file]` takes instrument raw files only, so no SDRF was built. Peak lists or Mascot results
were not substituted.

## What would unblock it

The submitters depositing the Agilent `.d` folders for the 17 runs. The sample of each run looks
recoverable from the PRIDE result file names (FhTPI 1-DE bands and 2-DE spots, FhCRT 1-DE and 2-DE,
blank gel negative controls) and the paper's Table S1; this was not checked further.

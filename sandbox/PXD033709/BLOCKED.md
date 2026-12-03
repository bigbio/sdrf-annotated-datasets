# PXD033709 annotation blocked

PXD033709 (ccRCC tumor vs adjacent normal kidney tissue, targeted PRM with SIL peptides, Orbitrap Fusion Lumos, Bartha et al., Int J Mol Sci 2023, PMC10003397, PMID 36901940) deposits roughly 190 raw files named `L_201207_*`, `L_210201_*` and `L_210203_*` (three acquisition batches), plus `proteinLevelData.txt` and `peptideLevelData.csv`. The paper describes 162 malignant and normal kidney tissue samples.

The run -> sample key is not available:
- **Paper (PMC10003397):** Methods 4.3-4.5 describe collection, S-trap trypsin digestion (DTT/IAA), SIL spike-in and PRM on a Lumos, but give no table mapping raw file names to patient, tissue type (tumor vs normal) or pairing. The Data Availability statement points to a GitHub repository (404 when opened) and PXD033709.
- **PRIDE record:** PROXI fields give only the title, species and instrument; no sample metadata, no SDRF.
- **Deposited result tables:** `peptideLevelData.csv` / `proteinLevelData.txt` probably carry the run names and condition, but the FTP folder listing timed out three times in the cloud browser and the csv only triggered a download that could not be read.

Without the key, tumor vs normal (the factor of the study) cannot be assigned to any run, and the batch files may also include QC/blank runs.

**Evidence checked:** ProteomeCentral PROXI full record; Europe PMC search and full text XML of PMC10003397; GitHub repo link from Data Availability (404); PRIDE FTP directory (timeout).

**To unblock:** read the header and run/condition columns of `peptideLevelData.csv` (or `proteinLevelData.txt`) from the PRIDE FTP once it is reachable, or obtain the sample sheet from the authors.

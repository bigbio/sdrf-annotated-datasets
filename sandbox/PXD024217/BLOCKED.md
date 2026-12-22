# PXD024217 annotation blocked

PXD024217 (plasma extracellular vesicles in steroid-sensitive nephrotic syndrome, Eroglu et al., Am J Physiol Renal Physiol 2021, PMID 34569252, PMC8616600, DOI 10.1152/ajprenal.00097.2021) is a label-free DDA study on a Q Exactive Plus with Proteome Discoverer 2.2. It deposits 12 RAW files (`1.raw` to `12.raw`) and 12 PD `.msf` files (`1.msf` to `12.msf`), all label-free, one run per sample.

The run -> sample key is not available:
- **File names:** the RAW files are bare integers 1-12. The PRIDE FTP `README.txt` lists only ID/NAME/URI/TYPE/MAPPINGS (RAW<->SEARCH pairing); no sample sheet is deposited.
- **PX record:** says "8 patients and 4 healthy controls" in the description, which contradicts the paper (see below). Nothing maps files to samples.
- **Paper (PMC8616600):** Results say 4 relapse NS, 4 remission NS (same patients) and 4 healthy control EV samples were analysed by MS (12 runs). The Methods and results give no file numbering, so which of 1-12 is relapse, remission or control (and which remission pairs with which relapse patient) is unknown. Assigning 1-4/5-8/9-12 would be a guess.
- **Methods gaps (secondary):** sequence database and search modifications are not stated in the paper; DTT/IAA reduction-alkylation and trypsin 1:100 are stated; HCD NCE 29, 260 min gradient, run once.

**Evidence checked:** ProteomeCentral PROXI record; PRIDE FTP listing and README.txt; PubMed and PMC8616600 full text. Not read: the `.msf` files (SQLite, 243-386 MB each; could not be range-read from here, and PD usually holds only the generic file name, not a group).

**To unblock:** the file number -> sample/group (and donor) key from the authors (Hacettepe University, B. Salih / U. Guler), or a `.msf` StudyDefinition/raw header that carries sample names; ideally also the search modifications from the `.msf` workflow XML.

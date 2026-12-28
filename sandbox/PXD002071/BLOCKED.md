# PXD002071: BLOCKED (no SDRF written)

Reason: the sample behind each MS run cannot be established. The deposit holds MALDI spectra of two 2D gel spots (269 and 500, both ficolin-1 as top Mascot hit), and no source read says which gel, and so which mice, genotype or condition, either spot was cut from.

Unblock: a statement or table from the authors (or the paper's supplement, read by a person) giving, for spots 269 and 500, the gel(s) they were cut from and the samples loaded on them (genotype, condition, animal or pool).

## Details
- The study compares CD38-/- and wild-type mouse serum (ProteoMiner-equalized) across CIA+, CIA- and CFA-treated (and, per the data article, steady state) groups by 2D-DiGE with a pooled internal standard. A spot therefore does not identify an animal, genotype or condition.
- 500MS.mzXML is 45 bytes (XML declaration only), so spot 500 has no raw spectrum in the deposit; only 500_MS.dat and derived files.
- 269_MSMS_mzXML.zip also holds a copy of 269MS.mzXML (same SHA-1).
- The PRIDE record lists instrument "ultraflex"; the 269MS.mzXML header reports Bruker ultraFlex TOF/TOF.
- A community SDRF is deposited on PRIDE; it was not used as evidence.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD002071
- Deposited files: https://ftp.pride.ebi.ac.uk/pride/data/archive/2015/07/PXD002071/ (the four Mascot .dat headers, the mzXML headers, the zip member list; no gel or animal identifier found in the lines inspected).
- Publication https://doi.org/10.1002/pmic.201400536 (PMID 26175002): abstract only. Unpaywall lists no open copy, the publisher page returned HTTP 403, figshare returned no record. Full text and supplement were not read.
- Data article https://europepmc.org/article/PMC/PMC4731419 : full-text XML read; gives the DiGE design, and no mention of the gel of origin of spots 269 or 500 was found. Its supplementary files could not be downloaded (HTTP 500).
- Related records PXD001799 and PXD001788 (same study). PXD001788 is held in the repository sandbox for the same reason. PXD001799 is curated but holds different (PMF) spectra.

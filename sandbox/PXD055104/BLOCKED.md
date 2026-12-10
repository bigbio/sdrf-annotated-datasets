# PXD055104 annotation blocked

PXD055104 (cardiac troponin I quantification by ID-LC-MS/MS with peptide- vs protein-based calibration, Asicioglu et al., Clin Chem Lab Med 2025, DOI 10.1515/cclm-2024-0999, PMID 39745055) deposits 80 Thermo `.raw` files (Q Exactive HF per PX) plus `Manuscript_ESM_V10.docx` and `checksum.txt`. Species is human (serum, immunoaffinity-enriched cTnI, PRM of two signature peptides). The abstract states the data are in PXD055104, so the paper/PXD link is confirmed.

No defensible run to sample key could be built:
- **Paper:** closed access (Europe PMC `isOpenAccess=N`, `inPMC=N`, no supplementary). Only the abstract was readable, so digestion/enzyme, LC, PRM settings, instrument and the sample design are unverified.
- **File names only:** `Calibrant1-6`, `QC1-3` (with -1/-2 and `1tekrar`/`2tekrar` = Turkish "repeat 1/2"), `Patient2-5` (_1 to _4), and `D2_`/`D3_` prefixes. What the D2/D3 prefixes (digestion day or condition?), calibrant levels, QC levels and the peptide vs protein calibration arm mean is not stated anywhere readable, and which runs are peptide-calibrated vs protein-calibrated cannot be told. Assigning samples, concentrations or dilutions would be fabrication.
- **Deposited metadata:** the only candidate, `Manuscript_ESM_V10.docx` (electronic supplement, deposited as a "search engine output" file), could not be opened: the PRIDE FTP directory timed out twice in the cloud browser ("connection timeout") and WebFetch was rate-limited/blocked.
- No deposited search output (no mqpar/msf/Skyline) to give modifications.

**Evidence checked:** ProteomeCentral PROXI full record (file list re-derived: 80 raw), Europe PMC core record for PMID 39745055, PRIDE FTP directory (unreachable).

**To unblock:** read `Manuscript_ESM_V10.docx` (and ideally the paper Methods) for the meaning of Calibrant/QC/Patient/D2/D3/tekrar, enzyme, instrument and PRM settings; then annotate as human serum samples, label free, PRM, with a mapping per file.

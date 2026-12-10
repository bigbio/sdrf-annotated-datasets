# PXD009253 annotation blocked

PXD009253 (Sproles et al., ISME J 2019, PMID 31118473, PMC6775970, DOI 10.1038/s41396-019-0437-5; Europe PMC text-mines a PXD accession, and the Methods state PXD009253) is a label-free shotgun study of the host proteome of the sea anemone Exaiptasia pallida (strain NZ1, whole body, NCBITaxon:1720309). It compares 3 groups (aposymbiotic, Breviolum minutum-colonised, Durusdinium trenchii-colonised) with 6 biological replicates each (18 pools of 20 anemones), each pool run as 2 technical replicates. LTQ Orbitrap XL, 300 min gradient, trypsin, DTT/IAA, Sequest + X! Tandem (PD 2.1, Scaffold 4.4.8).

The run -> treatment key is not available:
- **Deposited raw files:** 36 RAW named `AipInf_<id>_<ddmmyy>[_<timestamp>].raw`, with 18 distinct ids (150-1,150-2,150-3,150-4,150-6, 151-1,151-3,151-4, 152-1,152-2,152-3,152-6, 153-2,153-3,153-4,153-6, 154-2,154-5). The ids are not self-explanatory: the prefix (150-154) does not split into 3 groups of 6, so group membership cannot be inferred from names, and the PX/PRIDE record gives no sample-metadata file.
- **Paper (PMC6775970) Methods and PRIDE protocols:** describe the design and 6 replicates per treatment but never name which `AipInf_*` id is which treatment. The id-to-treatment mapping would be in the supplementary tables/DOCX (MOESM1-6), which could not be read (Springer static host disallows automated fetch; PMC bin download failed).
- **Deposited search outputs:** mzid (200-430 MB each) and MGF are deposited; not opened. They normally carry no treatment label.
- **PRIDE FTP folder listing:** timed out in the cloud browser (2 tries).

Without the key a per-run treatment (and the aposymbiotic / symbiont factor) would be guessed, so no SDRF is emitted. Other values are recoverable (organism, whole body, LTQ Orbitrap XL, trypsin, 10 ppm / 0.6 Da, carbamidomethyl fixed, oxidation variable, label-free DDA; note PRIDE lists MS:1000449 "LTQ Orbitrap" while the text says XL).

**Evidence checked:** PX proxi record; PRIDE v3 project JSON and `files/all`; Europe PMC search by DOI; PMC6775970 Methods (via summary fetch).

**To unblock:** supplementary tables/Supplementary Information of the ISME paper (or the authors) giving the AipInf id -> treatment/replicate map; a readable PRIDE FTP folder may also hold a sample sheet.

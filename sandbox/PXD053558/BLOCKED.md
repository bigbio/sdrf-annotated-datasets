# PXD053558 annotation blocked

PXD053558 (Candida albicans SC5314 and fluconazole-resistant isolate 256 treated with peptide R-1-R and/or Bidens pilosa extract; Int J Mol Sci 2024, DOI 10.3390/ijms25168938, PMID 39201622, PMC11354716; the paper cites PXD053558) is a label-free DDA study on a Q Exactive HF. It has 20 deposited RAW files (`23-74_1.raw` to `23-74_20.raw`), plus `23-74_LF_SC` and `23-74_LF_256` .mgf / .mzML / .mzid.gz search outputs.

The run -> sample key is not available:
- **Design (stated):** SC5314 (R-1-R 100 ug/mL; R-1-R 25 ug/mL + extract 250 ug/mL; basal control) and strain 256 (R-1-R 100 ug/mL; basal control), 6 h in RPMI 1640, "four biological replicates". That fits 5 groups x 4 = 20 files, but this is a count match, not a mapping.
- **File names:** `23-74_N.raw` are generic sequential instrument names. Nothing in the names, PX record, PRIDE protocols or paper states which number is which group or replicate.
- **FTP folder:** no sample sheet, README or metadata file; only RAW and search-output bundles.
- **Search outputs:** `23-74_LF_SC.mzid.gz` (19 MB) and `23-74_LF_256.mzid.gz` (25 MB) probably list the member RAW files and hence the SC5314 vs 256 split. They could not be decompressed here (no network in the shell, browser cannot gunzip). Even if read, they would give strain only, not treatment or replicate.
- Assigning treatments to file numbers by order would be a guess, so no SDRF is emitted.

Other details (stated): Q Exactive HF, DDA, PreOmics iST digestion, EASY-nLC1000 220 min gradient, Proteome Discoverer against CGD, organism Candida albicans (NCBITaxon:5476). PRIDE lists "No PTMs", but the search modifications were not checked.

**Evidence checked:** ProteomeCentral PROXI record; PRIDE v3 project record (sample and data processing protocols); PRIDE FTP directory listing; Europe PMC record; MDPI full-text summary (Methods 4.1-4.6). Full paper text and the PMC HTML could not be read verbatim (rate limits and bot check).

**To unblock:** the file -> condition/replicate table from the authors (or a deposited sample sheet), or the .mzid.gz run lists plus the PD study definition.

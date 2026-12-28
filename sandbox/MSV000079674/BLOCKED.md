# MSV000079674 — BLOCKED

`MSV000079674` ([archive record](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000079674)) is held in `sandbox/MSV000079674/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

MSV000079674 (PXD004030) has no raw or acquisition files. The deposit holds only three .mgf peak lists and three OMSSA .mzid result files, so there is no vendor RAW file to put in comment[data file]. The source run names can be recovered from the deposited files, but the .raw files themselves are not deposited. In addition, the trophozoite peak list is a 291-byte FTP client configuration file with no spectra.

## Public Sources Checked

- MassIVE PROXI record: https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000079674
- MassIVE FTP (TLS): ftp://massive-ftp.ucsd.edu/v01/MSV000079674/ contains only peak/ and result/
- GNPS dataset cache for MSV000079674: the same six files, no raw files
- ProteomeXchange record: https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD004030&outputMode=XML (no raw files found by sdrf-probe data list)
- PRIDE API for PXD004030: project not in the PRIDE database (MassIVE-hosted)
- Publication: https://doi.org/10.1371/journal.pone.0156018 (PMC4882050), full text
- Supplements S1 Table and S2 Table of the publication: protein and functional category tables
- All three deposited .mzid files and the .mgf spectrum titles

## What Would Unblock This Dataset

The depositors (Carrero group, UNAM) or the analysis provider named in the Methods (Bioproximity) would need to add the three .raw files above to the MassIVE deposit.

## Files

- `sandbox/MSV000079674/BLOCKED.md` — this note
- No SDRF was built (see reason above).

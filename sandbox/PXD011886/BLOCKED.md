# PXD011886: BLOCKED

Reason: files-missing - the deposit has no raw acquisition file and no exported peak list. It holds one Mascot result file (FTmTrxSwe.dat, a peptide mass fingerprint search) and one truncated PRIDE XML; PRIDE lists the .dat under the RAW category, but it is search output.
Unblock: the submitter deposits the raw mass spectra of the Trachyspermum ammi SOD gel band(s), states which instrument acquired them and which plant part was extracted, and says which file belongs to which band.

## What was checked

- PRIDE project record and full file list (2 files; SHA-1 of both matches the PRIDE checksums). No publication is linked (`references` is empty).
- FTmTrxSwe.dat: Mascot 2.6.2.1 peptide mass fingerprint (SEARCH=PMF), 79 singly charged peaks, NCBIprot 20180429 restricted to Viridiplantae, trypsin, 1 missed cleavage, peptide tolerance 1.2 Da, fixed Carbamidomethyl (C), variable Oxidation (M). The instrument field is empty, there is no sample title, and the word "superoxide" does not occur in the file.
- L_spectrum.mgf-pride.xml.gz: ends right after the opening spectrumList tag, so it holds no spectrum. It names a source file L_spectrum.mgf, which is not deposited.
- Europe PMC searches (accession; species plus enzyme; submitter and lab head names) and a Crossref bibliographic search: no publication of this experiment found. A 2026 article on cloning a Cu/Zn-SOD from T. ammi (doi:10.1007/s12033-026-01584-z) was seen; its abstract describes no mass spectrometry and it is not linked to the deposit.
- The dataset is not in datasets/ or sandbox/ of the local repository copy. The corpus lookup `sdrf-tools curated` failed (truncated GitHub listing).

## Other open problems

- Instrument conflict: the PRIDE record gives "ultraflex" (MALDI-TOF); the PRIDE XML gives "IonTrap XCT Ultra" with electrospray. The singly charged fingerprint in the .dat fits the former, but no file header confirms it.
- The sample processing protocol speaks of MS/MS analysis; the only deposited search is MS1 peptide mass fingerprinting.
- The number of bands or spots analysed is not stated.
- Organism part: the depositor selected "whole body" and "plant cell"; no text says which part of the plant was extracted.

No SDRF was written.

# PXD016243 annotation blocked

PXD016243 (Ozdemir and Soyer, ACS Omega 2020, DOI 10.1021/acsomega.0c00703, PMID 32832748, PMC7439270) compares *Pseudomonas aeruginosa* ATCC 27853 grown in Mueller Hinton broth with 1.9 mg/mL 3-hydroxyphenylacetic acid (3-HPAA) against untreated control, with 4-hydroxybenzoic acid (4-HBA) as a third arm. It is label-free shotgun proteomics: high-pH RP fractionation, then LC-MS/MS, trypsin digest, Mascot 2.3. Two biological repeats ("1st", "2nd") per condition.

The run list cannot be built:
- **Raw files are only deposited as six ZIP bundles** (`P.aeruginosa_{3HPAA,4HBA,Cont}_RawData_{1st,2nd}.zip`, 1.6-1.8 GB each). Each bundle presumably holds one raw file per high-pH fraction, but the member names and count are not visible in the PX record, the PRIDE FTP index or the README. The shell has no network and the cloud browser only downloads the zip, so the central directory could not be read. File names must not be invented.
- The deposited search outputs (`PA_*1/2.dat/.mgf/.csv`) are merged per condition-replicate, not per fraction, and the CSV could not be displayed (the browser downloads it).
- **Instrument conflict**: PX record says LTQ Orbitrap Elite (MS:1001910); the paper says Dionex Ultimate 3000 + LTQ XL ion trap with ESI, and Mascot instrument "ESI-TRAP". Raw headers (the decider) are inside the zips.
- PX species field says Escherichia coli (wrong; study organism is P. aeruginosa).
- Paper does not state collision energy, gradient length or number of raw files.

Sample-level facts are otherwise recoverable (organism NCBITaxon:287, strain ATCC 27853, treatment 3-HPAA 1.9 mg/mL or 4-HBA vs control, 18 h at 37 C, DTT/iodoacetamide, trypsin, carbamidomethyl fixed, oxidation variable, 1.2 Da / 0.6 Da), and fractions would map 1:1 to raw files within a bundle.

**Evidence checked:** ProteomeCentral PROXI record; PRIDE FTP index and README.txt; Europe PMC record; PMC7439270 methods (summary). PRIDE v3 API not tried successfully.

**To unblock:** the member listing of the six ZIPs (HTTP range read of the central directory, from a networked host) plus a raw-file header for the instrument; then the SDRF is straightforward (3 conditions x 2 biological replicates x N fractions).

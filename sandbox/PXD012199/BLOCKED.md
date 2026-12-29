# PXD012199 annotation blocked (duplicate of PXD012159)

PXD012199 ("Heat shock of camel oocytes .", Sameh Magdeldin, CCHE-57357 Cairo; announced 2024-10-07; FTP 2022/03) is a re-deposit of the data in **PXD012159** ("thermotolerance of camel cells", same submitter, announced 2020-01-13; FTP 2020/01).

Both PX records link the same paper: Saadeldin et al., J Adv Res 2020;22:105-118, doi 10.1016/j.jare.2019.11.009, PMID 31969994, PMC6965514. The paper cites **only PXD012159**, in both the abstract and the Results; PXD012199 is not mentioned. The study covers camel (Camelus dromedarius) **granulosa** cells, not oocytes as the PXD012199 title says. It has 5 groups (C2H, HS2H, C20H, HS20H, AR), 1 WIFF run per group, and the run is TripleTOF 5600+ DDA.

**Byte-level comparison (PRIDE v3 `files/all`, SHA-1 checksums and byte sizes):**
- PXD012159 has 20 files: 5 `.wiff`, 5 `.wiff.scan`, 5 `.mzid` and 5 `.mgf`. All 20 checksums appear in PXD012199 with identical file names and sizes (20/20 shared).
- PXD012199 has 25 files. The only additions are 5 `.ms2` peak lists (`180426-Islam-AR-01.ms2` and `180516-Islam-{C2H,HS2H,C20H,HS20H}-01.ms2`). These are derived spectra, not new acquisitions.
- So all 10 raw files (5 runs) are byte-identical between the two accessions.

**Evidence checked:**
- PROXI records of both accessions.
- PRIDE FTP listings and the README.txt of PXD012199.
- PRIDE v3 `files/all` of both accessions, with checksums saved in `/home/claude/iranegypt1/scratch/PXD012199/`.
- PubMed 31969994 and the PMC6965514 full text (Methods and Results).

**To unblock / action:** annotate the data under **PXD012159**, the accession the paper cites. Its 5 runs map 1:1 from the file-name group codes to the conditions defined in Fig. 3. Methods give TCEP/IAA, trypsin, TripleTOF 5600+ DDA, MS1 400-1250 and MS2 170-1500 m/z, X!Tandem/PeptideShaker 20 ppm / 10 ppm, Carbamidomethyl C fixed, and Oxidation M, Acetyl protein N-term/K and Pyro-carbamidomethyl C variable. If the campaign still wants PXD012199 covered, it can use a copy of the PXD012159 SDRF; the data files are the same.

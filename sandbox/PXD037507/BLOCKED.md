# PXD037507 annotation blocked

PXD037507 (Acar et al., "A subtractive proteomics approach for the identification of immunodominant Acinetobacter baumannii vaccine candidate proteins", Front Immunol 2022;13:1001633, doi 10.3389/fimmu.2022.1001633; the article states dataset identifier PXD037507) is label-free DDA on a TripleTOF 5600+ (310 min gradient). Patient or control human IgG was used to immunoprecipitate A. baumannii proteins from three fractions (outer membrane proteins, naive secretome, phenol-extracted secretome) of two strains, drug-resistant BAA-1710 and susceptible ATCC 17978. Digestion was FASP with iodoacetamide, then Trypsin/Lys-C and Trypsin-Gold. The search used ProteinPilot 4.5 Beta.

Deposited: about 62 `.wiff` runs, each with a `.wiff.scan` companion, plus ProteinPilot `.group` outputs. The listing seen contained no sample sheet.

The run to sample key is not available. Run names encode a strain letter (R/S), a fraction word (OMP, SRTOM, PHEN-SEC, PHENOL, GMP_Ser), a sample number (Smp1B..Smp24B, Smp7A..12A, SmpDK-7B..11B, PES1B..6B), a set code (AGMSET11-16, AGM1SET, AGM2SET, SOZSET3/11-15) and serum codes (AbYb3, 4, 8, 15, 18, 19, 20, 27, 29, 31, GMP-Ser, DK). Nothing found says which codes are infected-patient pools, non-infected ICU control pools or healthy-control pools, or what blood-type pool each code is.

- **Paper:** it gives 29 infected patients, 13 non-infected ICU controls and 3 healthy controls. Sera of the same blood type were pooled before IP, but the number and membership of pools is not stated. It does not mention the AbYb, DK, GMP, Smp, PES, SOZSET or AGMSET codes. Replicate counts and run counts are not stated. Patient demographics are in a supplementary table that was not read.
- **PX / PRIDE records:** no per-run sample metadata. PRIDE v3 has no protocol text that names serum groups. The PX record lists no publication, but the PRIDE reference is the paper above and it cites the PXD.
- **Inference not made:** guessing that AbYb means patient, DK means control or GMP means healthy would be a fabricated sample mapping.

**Evidence checked:** ProteomeCentral PROXI record (accession verified); PRIDE v3 `projects/PXD037507` (protocols, reference); PRIDE v3 `files/all` (first page only, 44 kB of 241 kB read); `ftp.pride.ebi.ac.uk/.../2022/11/PXD037507/` directory (first third of the listing only; `.wiff`, `.wiff.scan` and `.group` files, no sample sheet seen); Frontiers full text (first 100,000 of 119,656 characters; a request for the remainder failed on a usage limit).

**Not checked:** the last third of the FTP listing; the paper's Supplementary Table 1 and the final ~20 kB of the article; opening a `.group` or `.wiff` header for sample names; Europe PMC supplementary files.

**To unblock:** the submitter's key for the serum codes and set codes (which pool is infected, non-infected ICU or healthy, and the blood group of each), or the paper's Supplementary Table 1 if it carries them. Then a label-free SDRF could be written with one row per `.wiff` run (the `.scan` companions are not separate runs).

## Review status
Pending. Written by an annotator that ran out of budget before finishing the remaining checks listed above.

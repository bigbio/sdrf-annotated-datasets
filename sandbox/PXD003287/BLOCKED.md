# PXD003287 annotation blocked

PXD003287 (Beauveria bassiana P1 vs hyper-proteolytic mutant P2 secretomes, Tunisia; Borgi et al., Agron Sustain Dev 36:60, 2016, DOI 10.1007/s13593-016-0394-6, which cites PXD003287 in Methods 2.6) is a label-free 2-DE gel-spot study. It deposits 18 RAW files (`ib101206_01` to `_18`, 12-14 MB each), 18 matching PD `.msf` files and the UniProt B. bassiana FASTA. Instrument per paper: LCQ Deca XP ion trap (PX record says LCQ Classic; CID, DDA, trypsin, PD 1.4).

The run -> sample map is not available:
- **Run names** (`ib101206_NN`) carry no strain or spot information, and the PRIDE project title is just "ib101206 - proteome data analysis".
- **Paper:** 15 differential spots were identified from the P1 and P2 2-DE gels (Fig. 3; spots 1-8 upregulated in P1, 9-15 in P2, SBP3 equal), but 18 RAW files cannot be mapped to 15 spots without a key. Replicate gels (3x) and possible duplicate or blank runs are not described.
- **The key** is the "Spot number PRIDE" column of the supplementary `13593_2016_394_MOESM1_ESM.xlsx` (Data 1). It could not be read here: WebFetch is robots-blocked, the Office viewer failed, and downloading was not done. The deposited README.txt only lists file names.
- Assigning strain (P1/P2) per run by guessing would fabricate the sample mapping.

Search parameters are recoverable from the paper (trypsin, 2 missed cleavages, 2 Da / 1 Da, Carbamidomethyl C fixed; Oxidation M, Deamidation N/Q, Acetyl K and protein N-term variable) but the `.msf` files were not read.

**Evidence checked:** ProteomeCentral PROXI record (rev 3), PRIDE FTP 2018/03/PXD003287 listing and README.txt, Springer full text incl. Fig. 3 caption and supplementary description. Europe PMC search for the accession returned 0 hits.

**To unblock:** read MOESM1 xlsx (Spot number figure label vs Spot number PRIDE label, plus the `.msf` file names per spot), then annotate 18 rows (organism Beauveria bassiana NCBITaxon:176275, strain P1/P2, spot, DDA, LCQ Deca XP, trypsin). A reviewer with the xlsx could turn this into an annotated or sandbox file quickly.

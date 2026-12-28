# PXD025631: blocked

Reason: the .wiff files are 2D-gel spots that cannot be assigned to biological samples (no file-to-gel or file-to-culture map; duplicate cultures reported for the related 2D-PAGE work), and the growth substrate is contradicted between sources.
Unblock: the authors supply, for each .wiff file, the gel and culture it came from and that culture's growth substrate, and say how the files shared with PXD011100 relate.

## Checked
- PRIDE record and file list (56 .wiff, 56 .mgf, 69 Mascot .dat): https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD025631
- Paper (PMID 35189333, PMC8942843) full text and supplement. Table S1 (mmc4.xlsx) maps spot number and gel size (11 cm / 17 cm) to file for 55 of 56 .wiff; 20050128syntroph11cmA7.wiff is not listed. It gives no culture.
- Paper Results and Fig. 1: lysate from pure culture on benzoate supplemented with crotonate.
- James et al. 2019 (PMID 30895699, PMC6488403), cited for the 2D-PAGE method: duplicate pure cultures on 20 mM crotonate used for 2D-PAGE. Supplemental information not readable.
- jPOST PXD011100 (https://repository.jpostdb.org/entry/JPST000497): crotonate-grown, QSTAR; 20 .wiff, 16 with the same names as PRIDE files. File list: https://www.omicsdi.org/ws/dataset/jpost/PXD011100
- Neither PXD011100 nor PXD025631 is in the repository's datasets/ or sandbox/.

Shared names: 050120syntroph11cmA2.wiff, 050120syntroph11cmA3.wiff, 050120syntroph11cmA5.wiff, 050120syntroph11cmB2.wiff, 050120syntroph11cmB3.wiff, 050120syntroph11cmB4.wiff, 050120syntroph11cmB5.wiff, 050120syntroph11cmC2.wiff, 050120syntroph11cmC3.wiff, 050120syntroph11cmC4.wiff, 050120syntroph11cmC5.wiff, 050120syntroph11cmD2.wiff, 050120syntroph11cmD3.wiff, 050120syntroph11cmD4.wiff, 050120syntroph11cmD5.wiff, 050120syntroph11cmE1.wiff

## Partial technical findings (from 41 Mascot .dat files)
- Organism: Syntrophus aciditrophicus SB (NCBITaxon:56780). Instrument: QSTAR XL (paper).
- Enzyme: trypsin (39 files; 2 files searched with no enzyme). Missed cleavages 1 (32) or 2 (9).
- Precursor and fragment tolerance: 0.4 Da (38) or 0.3 Da (3).
- Variable modifications in most searches: carbamidomethyl (C), oxidation (M), pyro-cmC, pyro-Glu; other searches add acetyl (K, protein N-term), formyl, propionamide (C), phospho.

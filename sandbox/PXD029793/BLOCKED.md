# PXD029793 - BLOCKED

**Project:** Serum proteomic profile of asthmatic patients after 6 months of Benralizumab and Mepolizumab treatment
**Publication:** PMID 35453511, PMC9027545, https://doi.org/10.3390/biomedicines10040761
**Reason:** no source states which serum sample was loaded on the MS-preparative 2D gels from which the deposited spots were cut, so no run can be assigned a subject, group (healthy control, T0, T1, T6), treatment or disease state.
**Unblock:** the submitters state, for each spot number, the preparative gel it was excised from and the serum loaded on that gel (subject or pool members, group, time point and treatment).

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD029793): 58 Mascot result XMLs (category RAW) and 58 flexAnalysis peak lists (category SEARCH); no raw spectra, design file or sample sheet.
- All 116 deposited files: the number at the end of each file name runs over the same 58 values in both sets and, for the files compared with Supplementary Tables S2 and Figure S1, is the spot number. The search headers carry no sample, gel or group information.
- Article full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9027545/fullTextXML): section 2.3 says the preparatory run used 10 uL of serum sample, without saying whose; section 2.7 says spots were exported from MS preparative gels. The group comparison was made on separate analytical silver-stained gels.
- Supplement (https://www.mdpi.com/article/10.3390/biomedicines10040761/s1): Figure S1 (representative gel with numbered spots) and Tables S1-S3 (per-group spot abundance, identifications, pathway analysis). None names the source of a preparative gel.

Mean spot abundance per group (Table S1) was not used to guess where a spot was cut.

## What the deposit does support

- Homo sapiens serum; 2D gel spots, in-gel trypsin digestion, MALDI-TOF peptide mass fingerprinting (Autoflex speed), one file per spot.
- Every Mascot search: Trypsin, 1 missed cleavage, Carbamidomethyl (C) fixed, Oxidation (M) variable. Precursor tolerance is 50 ppm in 49 searches, 100 ppm in 8 and 15 ppm in 1; the article and record state 50 ppm only.
- The PRIDE record names the instrument "ultraflex"; the article and record protocol name an Autoflex speed.

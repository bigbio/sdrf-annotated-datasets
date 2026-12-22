# PXD009579 annotation blocked

PXD009579 (Proteome profiles of oil palm fruit mesocarp; Hassan et al., Electrophoresis 2019, PMID 30370930, DOI 10.1002/elps.201800232) is a 2DE gel / MALDI-TOF/TOF study of Elaeis guineensis mesocarp at 10, 12, 14, 15, 16, 18 and 20 weeks after anthesis (WAA). Each deposited "run" is one excised gel spot, not a sample or a fraction.

The run -> sample (developmental stage) key is not available:
- **Deposit (PRIDE FTP 2018/11/PXD009579):** only per-spot `.mzXML` peak lists (names such as `627_H18`, `G12882`, `I15`), `F0065xx/F0066xx` `.mgf` and Mascot `.dat` files. No vendor raw files, sample sheet or README. The `.dat` header (`F006543.dat`: `FILE=I4.mgf`, MALDI-TOF-TOF, trypsin, carbamidomethyl fixed, oxidation variable, MPOB transcripts DB) has empty `COM`/`USER` fields, so it names no stage.
- **Paper:** closed (Europe PMC `isOpenAccess` N, not in PMC); only the abstract was readable, and it gives no spot or gel naming scheme.
- **Name decoding:** the letter (G/H/I) and numeric parts of the file names are not defined anywhere, so mapping them to a stage, gel or replicate would be a guess. The leading numbers (2-20) do not match the stage list (10-20 WAA).
- **Formats:** the only data files are mzXML and mgf peak lists, which are not vendor RAW, so `comment[data file]` could not hold a valid RAW name anyway.

**Evidence checked:** PX PROXI record (dataset files, species Elaeis guineensis var. tenera, NCBITaxon 51953, instrument ultraflex); full PRIDE FTP listing; header of `F006543.dat`; Europe PMC record for PMID 30370930. The PRIDE API was not used.

**To unblock:** the paper's supplementary spot table or the authors' key mapping each spot/gel code (letter + number) to WAA stage and biological replicate, plus an open full text for the Methods.

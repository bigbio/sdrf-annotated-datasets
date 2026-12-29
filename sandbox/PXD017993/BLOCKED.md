# PXD017993: blocked

**Reason:** No public source that could be read states which of the deposited runs are Direct-PRM (no enrichment) and which are Fe-NTA-PRM (phosphopeptide enrichment), the main comparison of the study. File names carry the codes "-I", "-I-L", "-I-R1..R3" and "C18-", which no readable source defines. The article's Methods are behind a subscription.

**Unblock:** The submitters provide a raw file to enrichment (Direct-PRM or Fe-NTA-PRM) table that also explains "-I" against "-I-L", or a curator with access to the article (doi:10.1021/acs.jproteome.0c00354) confirms that its Methods define these codes.

## Run groups (66 raw files)

| File name pattern | Runs | Tissue named by the source | Enrichment |
|---|---|---|---|
| 190327 LZ-1819 {FF,FFPE}-CTRL-n-m-I | 18 | FF/FFPE-Ctrl-n-m | not stated |
| 190403 LZ-1819 {FF,FFPE}-CTRL-n-m-I-L | 18 | FF/FFPE-Ctrl-n-m | not stated |
| 190409 LZ-1819 {FF,FFPE}-CTRL-3-m-I-R1..R3 | 18 | FF/FFPE-Ctrl-3-m, repeat R1..R3 | likely Fe-NTA (Table S6 is headed "PRM-IMAC" and lists FF-Ctrl-3-1-R1 etc.) |
| 190510 LZ-1917 {FF,FFPE}-G11/G17/G21-I | 6 | FF/FFPE-GBM-11/17/21 | not stated |
| 190510 LZ-1917 C18-{FF,FFPE}-G11/G17/G21 | 6 | FF/FFPE-GBM-11/17/21 | not stated |

Reading "I" as IMAC and "C18" as Direct-PRM is plausible but is a decoding of name codes. It would also leave both CTRL sets "-I" and "-I-L" carrying "I", so it cannot say which CTRL runs are Direct-PRM.

## What is established

- Human; fresh-frozen and FFPE normal brain (Ctrl 1-3) and glioblastoma (GBM-11, -17, -21): PRIDE record; supplementary Tables S1, S2, S5, S8.
- Q Exactive HF, PRM, 40 min method: PRIDE record; method text in the headers of the five raw files read.
- Deposited search output (mzTab of one run): Mascot; Carbamidomethyl C fixed; Label 13C(6)15N(2) K, Label 13C(6)15N(4) R, Oxidation M, Phospho S/T variable; tolerance values 5.0 and 0.01 (units not shown in the mzTab).
- Not established: whether the three "n-m" preparations per control are biological or technical replicates.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD017993
- Article abstract (Europe PMC, PMID 32811146); no open full text there, and OpenAlex lists none. Repository page https://repub.eur.nl/pub/131445 offers no full text.
- All supplementary files (s001 to s009) from https://acs.figshare.com (collection for doi:10.1021/acs.jproteome.0c00354). Table S4 names "IMAC" in calibration runs of another series (LZ-1978) that is not deposited. No table defines "-I", "-I-L" or "C18".
- Both deposited Scaffold files (.sf3): sample names repeat the file names; the category "1819-CTRL" and "REPRO" say nothing about enrichment. https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/04/PXD017993/
- Headers of five raw files (one each of -I, -I-L, -I-R1, GBM -I, GBM C18): the same PRM method name in all five; no sample comment on enrichment seen.

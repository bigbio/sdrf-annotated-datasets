# PXD053864 SDRF annotation report

## Study
Amyloids as protein traps in bladder cancer (PRIDE title). Linked paper: Alem D et al., "Amyloids in bladder cancer hijack cancer-related proteins and are positive correlated to tumor stage", Sci Rep 2025;15:4393, DOI 10.1038/s41598-025-88307-7, PMID 39910105 (PX record says "publication pending", but the PRIDE v3 record carries this reference; Methods text matches the PRIDE protocol fields, so the link is accepted; the Data Availability sentence with the PXD was not reached in the fetched text).

## Scope, evidence and decisions
sandbox: 12 rows x 44 columns (12 RAW x label-free). Templates ms-proteomics, human, cell-lines (all v1.1.0).

Deposited vs annotated: PRIDE v3 `files/all` (all entries carry projectAccessions = PXD053864) lists 12 RAW files: HT1197-PKH2O1-3, HT1197-PKAF1-3, RT4-PKH2O1-3, RT4-PKAF1-3; plus 6 MaxQuant outputs (RT4/HT1197 _PK_allPeptides/peptides/proteinGroups.txt) and 2 FASTA. All 12 RAW are annotated; none excluded. PX proxi file list agrees. No mqpar/parameters.txt, no summary.txt, no sample-metadata file deposited (PRIDE FTP directory could not be opened: upstream timeout).

Design (STATED in PRIDE protocol + paper): RT4 (non-invasive) and HT1197 (invasive) bladder cancer cells, lysed, RNase-treated, proteinase K digested, ultracentrifuged through a 30% sucrose cushion; pellets resuspended in water or 100% formic acid; 3 independent biological replicates; tricine SDS-PAGE, 1 cm gel slice, in-gel DTT/IAA/trypsin, Q Exactive + EASY-nLC 1000, DDA (top 12, HCD), MS1 400-2000 m/z. MaxQuant 1.6.12.0, LFQ + match between runs, Perseus.

Run to sample key: file token PKH2O = proteinase K, water; PKAF = proteinase K, formic acid; final digit = replicate. One gel slice per file so fraction = 1, technical replicate = 1; source name = cell line + treatment + replicate. Factor values: cell line and treatment.

Cell lines (Cellosaurus pages read live): RT-4 CVCL_0036 (male, 63Y, bladder carcinoma, derived from urinary bladder UBERON:0001255); HT-1197 CVCL_1291 (male, 44Y, recurrent bladder carcinoma). ECACC as source per paper (not verified as the cell stock actually used beyond the paper text). Disease written as MONDO "urinary bladder carcinoma" (MONDO:0004986, verified in OLS); organ part "urinary bladder" (UBERON:0001255, verified). Cell line values use Cellosaurus names (RT-4, HT-1197); BTO/CLO/EFO names differ slightly (BTO:0002870 RT-4 cell, BTO:0004124 HT-1197 cell, CLO:0004267) and may give ontology warnings. Age and sex are the Cellosaurus donor values (not stated in the paper). Culture medium from paper: RT4 McCoy's 5A + 10% FBS, HT1197 EMEM + 10% FBS.

Modifications (from the PRIDE data processing protocol, since no search parameters file is deposited): Carbamidomethyl C fixed (UNIMOD:4), Acetyl Protein N-term variable (UNIMOD:1), Oxidation M variable (UNIMOD:35); trypsin/P, up to 2 missed cleavages.

## Values left not available / not applicable
- precursor/fragment mass tolerance, collision energy: not stated, mqpar not deposited (not available).
- cell type, ancestry category, passage number, sample storage temperature: not stated (Cellosaurus lists Caucasian population but no ancestry ontology term was mapped).
- No not applicable values used.

## Stated vs INFERRED
- INFERRED: "AF" in the file names means formic acid ("ácido fórmico", Spanish-speaking authors); the paper contrasts water vs formic acid and the PRIDE protocol says pellets were in water or 100% formic acid, but the token AF is not defined anywhere. If AF meant something else the treatment column is wrong for 6 rows.
- INFERRED: the trailing digit 1-3 as biological replicate number (paper says three independent biological replicates; the mapping of digit to replicate is by file name only).
- Instrument: Q Exactive per PRIDE and paper; the RAW header was not read (the browser cannot range-read binaries), so Plus/HF variants are not excluded.
- Modifications taken from prose, not a deposited parameter file.

## Conflicts
- PX record lists publication as pending, whereas PRIDE v3 gives the Sci Rep paper (accepted). PRIDE `diseases` is empty and organism part "cell culture"; not used. PX/PRIDE "Modifications" (acetylated residue, iodoacetamide derivatized residue) agree with the protocol.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` clean (also once per template: ms-proteomics, human, cell-lines); BigBio `sdrf_review.py` prints [OK]. OLS ontology checks were not run by parse_sdrf (OLS dependencies absent), so accessions were verified by hand via OLS web API and Cellosaurus.

## Review status
pending

# PXD036116 SDRF annotation report

## Study
Diabetic microenvironment deteriorates the regenerative capacities of adipose mesenchymal stromal cells (Ahmed et al., Diabetol Metab Syndr 2024;16:131; PMID 38880916, PMC11181634, DOI 10.1186/s13098-024-01365-1). Submitter: Magdeldin, CCHE-57357, Cairo. The paper's Data availability statement cites PXD036116, so the PX-linked paper is the right one.

## Scope, evidence and decisions
sandbox, 12 rows x 38 cols (12 raw runs x 1 label-free channel). Templates: ms-proteomics v1.1.0 + human v1.1.0 (primary human cells, no cell-lines template).

Deposited vs annotated (file list derived from the PROXI record, page URL and accession checked; the PRIDE v3 `files/all` call was tried and returned RATE_LIMIT_EXCEEDED, and the PRIDE FTP folder timed out): 36 files = 12 `.wiff` + 12 `.wiff.scan` + 12 ProteinPilot `.group`, for four groups DS1, DS6, NS1, NS6 x suffix -1/-2/-3 (`220516-CP0026-<group>-<n>`). All 12 `.wiff` runs are annotated; `.wiff.scan` companions and `.group` search outputs are not listed in `comment[data file]`. No sample sheet, no study design file and no instrument-method files in the record. Raw `.wiff` headers and `.group` files were not read (not reachable from here).

Design (STATED): human adipose-derived stromal cells (ASCs; gift from Mansoura Urology and Nephrology Center; passages 3-5) cultured in DMEM + 10% diabetic serum (DS) or 10% normal non-diabetic serum (NS) for short-term (6 days) or long-term (one month) culture. Paper uses group names DS1, DS6, NS1, NS6 and says "Each sample was run in triplicate".
Mapping (INFERRED in part): "6" = 6-day culture is the natural reading, and "1" = one-month culture is inferred by elimination; the paper does not decode the digits explicitly in the text I read. The -1/-2/-3 suffix is read as technical replicate injections of one sample per group (from "run in triplicate"); biological replicate = 1 for every row. If the triplicates are in fact independent cultures, biological replicate should be 1/2/3 and technical replicate 1.

Methods (STATED): lysis 8 M urea / 500 mM Tris pH 8.5; 30 ug protein; reduction DTT; alkylation iodoacetamide; trypsin overnight 37 C; stage-tip clean-up; no fractionation described (fraction identifier 1). TripleTOF 5600+ with Eksigent nanoLC 400/425, 120 min gradient, DDA top 40, charge 2-5, MS 400-1250 m/z, MS/MS 170-1500 m/z. Search: ProteinPilot 5.0.1.0 / Paragon, UniProt Homo sapiens, protein FDR 1%, iodoacetamide as Cys alkylation (-> Carbamidomethyl C fixed, the only modification written).

Terms verified live in OLS: CL:0002570 (mesenchymal stem cell of adipose tissue; description names adipose-derived stem cells), UBERON:0001013 (adipose tissue), MS:1002584 (TripleTOF 5600+), MS:1000932 exists for plain 5600, PRIDE:0000627, PRIDE:0000599, PRIDE:0000608, MS:1001251, UNIMOD:4. Homo sapiens is a bare label. `label free sample` copied from prior files.

SDS-PAGE fractionation (PRIDE:0000568) was NOT used: the Methods describe an in-solution digest with no gel fractionation, so `fractionation method` = not applicable.

## Values left not available / not applicable
- disease, age, sex, developmental stage, individual: donor of the ASCs is not described (diabetes applies to the serum donors, not the cells) -> not available.
- dissociation method, precursor and fragment mass tolerance, collision energy: not stated in the paper (ProteinPilot settings only in undeposited-readable `.group`) -> not available. CID is likely for TripleTOF but not stated, so not written.
- fractionation method: not applicable (see above).
- Variable modifications of the Paragon search are unknown (PRIDE says "No PTMs"); only the stated fixed Carbamidomethyl is written.

## Conflicts
- Instrument: PRIDE/PROXI says TripleTOF 5600 (MS:1000932); paper says TripleTOF 5600+ (MS:1002584). Paper used because raw `.wiff` header could not be read; unresolved.
- Serum conditions are in `characteristics[treatment]` and `[sampling time]` (culture time before harvest, 1 month written as "1 month"); both are also factor values. Sampling time is a loose fit for culture duration.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` run once per template (ms-proteomics, human): "Everything seems to be fine", but OLS ontology validation was not installed in this environment, so only structure was checked (accessions verified manually above). `sdrf_review.py` prints [OK].

## Review status
pending

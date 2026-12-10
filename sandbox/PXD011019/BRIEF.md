# PXD011019 SDRF annotation report

## Study
Wfs1-deficient mouse muscle LC-MSMS (PRIDE title). Heart, m. soleus and white part of m. rectus femoris of 9-12-month-old male Wfs1 KO and wild-type littermate mice (129S6/SvEvTac background), label-free DDA, Tartu (Estonia). Papers: Eimre et al., Data Brief 2018 (PMID 30377649, PMC6202784, doi 10.1016/j.dib.2018.10.015; names PXD011019) and Eimre et al., Oxid Med Cell Longev 2018 (PMID 30584460, PMC6280240, doi 10.1155/2018/3175313; full Methods; PX-linked, same lab/animals/MaxQuant version/database).

## Scope, evidence and decisions
sandbox: 26 rows x 36 columns (26 RAW x 1 label-free channel); templates ms-proteomics v1.1.0, vertebrates v1.1.0, clinical-metadata v1.0.0 (clinical-metadata licenses genotype / genetic modification).

Deposited-vs-annotated: PX record (proteomecentral PROXI JSON) lists 26 .raw (P1-P26) plus mqpar.xml and mq_data.zip; all 26 raw are annotated. The PRIDE FTP/file viewer timed out, so the listing comes from the PX record only and mqpar.xml / mq_data.zip were NOT read.

Run -> sample map (STATED): Data Brief section 1 lists the file code per group: m. rectus femoris WT P3,P5,P6,P8,P17,P21,P23,P25; rectus femoris KO P1,P19,P22,P24,P26; m. soleus WT P4,P7,P18; soleus KO P2,P20; heart WT P9,P11,P12,P14; heart KO P10,P13,P15,P16 (26 of 26 covered, no overlaps). File names end in _P<n>.raw.
Stated from Methods: male, 9-12 months (adult), 129S6/SvEvTac, WT littermates; trypsin after Lys-C predigest; reduction 2.5 mM DTT, alkylation 5 mM chloroacetamide; Q Exactive Plus, HCD NCE 26, MS 350-1400 m/z; MaxQuant 1.5.3.17 with Ox(M) and protein N-term acetyl variable, carbamidomethyl-C fixed, Trypsin/P.
Instrument: PRIDE/PX says Q Exactive (MS:1001911); both papers say Q Exactive Plus, which is used (MS:1002634). Raw headers not read.

## Values left not available / not applicable and why
- precursor/fragment mass tolerance: not available (only in mqpar.xml, unreadable; paper silent).
- genetic modification for WT rows: not applicable.
- fractionation method, ms2 range etc. omitted (single-shot 180 min gradient, no fractionation stated; fraction identifier 1).

## Stated vs INFERRED, conflicts
- INFERRED: source name = mouse_P<n> treats each P-number as one distinct animal/sample. The OMCL paper reports n = 5 per genotype, but 8 rectus femoris WT files exist (and 5/4/3/2/4/4 elsewhere); whether some P-numbers are technical replicates or additional animals is not stated. biological replicate is an index within each tissue x genotype group; technical replicate = 1 everywhere.
- INFERRED: disease = Wolfram syndrome (MONDO:0018105) for KO rows (paper calls the Wfs1 KO a model of Wolfram syndrome), "normal" for WT; a reviewer may prefer not available / not applicable for the KO disease.
- INFERRED/unverified: modification list and Trypsin cleavage come from paper Methods, not the deposited mqpar.xml (PRIDE says "No PTMs"; unverified). Lys-C predigest is not represented as a second cleavage agent.
- developmental stage "adult" derived from 9-12 months.
- Factor values: genotype and organism part (both vary).
- Validation: sdrf_review.py prints [OK]; parse_sdrf (structural only, OLS dependencies missing locally) passes for each of the three templates.

## Review status
pending

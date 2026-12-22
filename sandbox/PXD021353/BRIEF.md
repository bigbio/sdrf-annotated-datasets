# PXD021353 SDRF annotation report

## Study
Proteomic comparison between two Salmonella serovars with differential pathogenicity in humans (S. Enteritidis SEn8/02 vs S. Dublin SDu3, gut-mimicking conditions, UDELAR Montevideo). Paper: Martinez-Sanguine et al., Infect Immun 2021, doi 10.1128/IAI.00606-20, PMID 33361201, PMC8097271 (Data availability cites PXD021353, so the PX link is correct).

## Scope, evidence and decisions
Status: sandbox. 12 rows (12 deposited RAW x 1 label-free channel), 30 columns, template ms-proteomics v1.1.0 only (bacteria; no organism template applies; strain or breed is not licensed by it, so the isolate is carried in source name).

Deposited vs annotated: PX record lists 12 RAW, 6 search outputs ("20200812 biological replicate 1..6 SEN/SDU.txt"), "database submission.T-R", checksum.txt. All 12 RAW annotated. The PRIDE FTP listing timed out; the file list comes from the PX PROXI record (saved in scratch).
- Samples (stated): 3 independent biological replicates per serovar, each analysed as 2 technical replicates (Methods) = 12 runs. Search output names give replicates 1-3 SEN, 4-6 SDU, matching raw names S-enteritidis_1-3 and S-Dublin_4-6. Biological replicate is numbered 1-3 within each serovar (Dublin 4,5,6 -> 1,2,3).
- Prep (stated): 20 ug protein on 1 cm SDS gel, in-gel 10 mM DTT 56 C then 55 mM IAA, trypsin (Promega), C18 OMIX. Single band, so fraction identifier 1, no fractionation column.
- LC-MS (stated): UltiMate 3000 + Q-Exactive Plus, 220 min gradient, DDA top 12, MS 200-2000 at 70,000, MS2 17,500, stepped collision energy 25/30/35 (written as NCE; the paper does not say NCE, INFERRED unit), HCD (INFERRED from Q Exactive stepped collision energy).
- Search (Methods only, no deposited search parameters read): PatternLab 4 / Comet 2015.2, 40 ppm precursor, trypsin fully specific, 1 missed cleavage, fixed carbamidomethyl C, variable Met oxidation.
- Growth (stated): LB + 25 mM sodium acetate, 3 uM sodium deoxycholate, 0.37 M NaCl, pH 7, 37 C, non-agitated, low oxygen, mid-exponential (OD600 ~0.35 Dublin, ~0.5 Enteritidis); put in characteristics[treatment].
- Taxa verified in OLS: NCBITaxon:149539 (Enteritidis), NCBITaxon:98360 (Dublin); MS:1002634 Q Exactive Plus; PRIDE:0000608 DTT; PRIDE:0000599 IAA; MS:1000422 beam-type CID.
- Factor value: organism (serovar), the only comparison.

Values left reserved: organism part, cell type, disease = not applicable (bacterial culture); fragment mass tolerance = not available (not stated). Collision energy and ms1 scan range from Methods.

## Conflicts and INFERRED items (why sandbox)
1. Instrument: PX record says Q Exactive (MS:1001911); paper says Q-Exactive Plus. Paper used (MS:1002634). Raw headers could not be range-read (FTP unreachable); unresolved.
2. Technical replicate order: each sample has two RAW, one plain name and one with a trailing timestamp (e.g. _181229044133). Pairing by number is clear; assigning plain = technical replicate 1 and timestamped = 2 is INFERRED from the later timestamp.
3. No deposited search parameters (Comet params / PatternLab files) inspected; modifications taken from Methods.
4. Biological replicate numbering restarts at 1 per serovar (INFERRED from 4-6 SDU = 1-3).

## Validation
parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only: OK (ontology checks skipped, OLS deps missing; accessions checked by hand in OLS). sdrf_review.py: [OK].

## Review status
Pending.

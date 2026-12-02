# PXD021076 SDRF annotation report

## Study
Proteomics profiling of pediatric choroid plexus tumors (Children's Cancer Hospital Egypt 57357, Cairo).
Paper: Amer N et al., "Aggresomes predict poor outcomes and implicate proteostasis in the pathogenesis of pediatric choroid plexus tumors", J Neurooncol 2021;152:67-78, doi:10.1007/s11060-020-03694-3, PMC7910251, PMID 33501605. The paper's LC-MS/MS section and data statement cite PXD021076 (verified on the Springer OA page). The PX record still says "publication pending".

## Scope, evidence and decisions
- Deposited vs annotated: the PROXI record (fetched 2026-11-27) lists 84 .wiff (+ .wiff.scan, .mgf) = Frozen_1..21 x B1..B4 (190109-* except Frozen_15 = 190207-*). Annotated 84/84, one row per wiff (label-free). Also deposited but not rows: 21 mzid.gz, PeptideShaker zips. PRIDE FTP and the EBI APIs were unreachable during this run, so the PROXI list was not cross-checked against the FTP.
- Samples: paper states that 21 frozen tumour samples were analysed. Source name CPT_frozen_N comes from file names. One patient per sample is INFERRED: the cohort text gives 2 FF-only + 17 matched FFPE/FF = 19 FF patients, which conflicts with the 21 frozen samples analysed. This is unresolved.
- B1-B4 = 4 gel bands/slices per lane of the 12% SDS-PAGE (in-gel digestion stated). The fraction identifier is taken from the B suffix (INFERRED meaning). Fractionation method is NT=SDS PAGE;AC=PRIDE:0000568.
- Disease: all are pediatric CPT, so childhood choroid plexus neoplasm MONDO:0024744 is used. The per-sample pathology subgroup (CPP/ACPP/CPC), aggresome status and methylation cluster are NOT mapped. That map is likely in Supplementary Tables 1/2 (Springer ESM xlsx), but the xlsx could not be read (robots-blocked; shell has no network). This is the main reason for sandbox status.
- Organism part: choroid plexus UBERON:0001886. Developmental stage: juvenile stage UBERON:0034919 ("pediatric" is stated). Material type: tissue (fresh frozen).
- Instrument: TripleTOF 5600+ (MS:1002584) per paper and PX description. The PX instruments field says TripleTOF 5600, and the wiff headers were not read. DDA and CID are INFERRED from TripleTOF IDA. MS1 range 400-1250 m/z and MS2 range 170-1500 m/z are stated.
- Prep: urea lysis; DTT 10 mM, IAA 55 mM, trypsin (stated).
- Modifications: the paper gives none. The PX record lists acetylated, monohydroxylated, iodoacetamide-derivatized and deamidated residues. These were mapped to Carbamidomethyl C fixed and Oxidation M / Acetyl protein N-term / Deamidated N,Q variable. Sites and fixed/variable status are INFERRED (PeptideShaker defaults), because the search parameters inside the PeptideShaker zips/mzid were not read.
- Search: X!Tandem via PeptideShaker 1.16.38, Swiss-Prot human 2018. Tolerances are unstated and their columns are omitted.

## Values left not available / not applicable
- age, sex: per-patient values are in the unread Supplementary Table 1 -> not available.

## Validation
parse_sdrf validate-sdrf (ms-proteomics, human, --use_ols_cache_only): no errors (structural only: OLS deps missing). sdrf_review.py: [OK]. Accessions were checked live in OLS: MONDO:0024744, UBERON:0001886, UBERON:0034919. The others were reused from validated campaign files.

## Review status
pending

# PXD049049 SDRF annotation report

## Study
Chk1 phosphorylation sites in recombinant mouse MCM2-7 (CMG helicase subunits) mapped in vitro with [18O]ATP. Koit S, Tamberg N, Reinapae A, Peil L, Kristjuhan A, Ilves I. J Biol Chem 2025;301(4):108408, DOI 10.1016/j.jbc.2025.108408, PMID 40090586, PMC12018195 (Data Availability cites PXD049048 and PXD049049, so the PX link is correct). Related deposit PXD049048 (not annotated here).

## Scope, evidence and decisions
sandbox, 2 rows x 34 columns (2 raw files x 1 label-free channel). Templates ms-proteomics v1.1.0 + vertebrates v1.1.0 (mouse source of the proteins; vertebrates licenses developmental stage, strain, sex).

Deposited vs annotated (PRIDE v3 files/all, every entry has projectAccessions PXD049049): 2 RAW (Mm1.raw 429 MB, Mm2.raw 993 MB), mqpar.xml, FASTA, 13 .apl peak lists, mzTab.mzTab.gz, checksum.txt. Both RAW annotated; peak lists and result files are not data files.

Evidence (STATED): PRIDE v3 sampleProcessingProtocol: kinase reactions with 1 mM [18O]ATP, LysC + trypsin digestion, "two experiments": Mm1 on LTQ Orbitrap XL (MS 300-1800 m/z, res 60000, top 5, 120 min gradient) and Mm2 on Q Exactive Plus (MS 350-1400, res 70000, top 10, 90 min gradient). PX/PRIDE structured instrument field ("LTQ Orbitrap", "Q Exactive") is less specific; the protocol text names XL and Plus per file, which is used (conflict resolved in favour of the protocol). mqpar.xml (MaxQuant 2.2.0.0) experiments Mm1 and Mm2: fixed Carbamidomethyl (C); variable Oxidation (M), Acetyl (Protein N-term), Phospho (STY), Phospho O18 (STY); Trypsin/P; main search tolerance 4.5 ppm; multiplicity 1. The search values win over PRIDE's data processing text (which lists only the two phospho variants).

Sample: recombinant mouse MCM2-7 (baculovirus expressed, FLAG-MCM3) phosphorylated by Chk1 in vitro (PMC12018195 Methods). It is not a tissue or cell sample, so organism part, cell type, disease, developmental stage, strain, sex are `not applicable`; organism = Mus musculus (protein origin; NCBITaxon 10090 per PX).

## Values left not available / not applicable
- dissociation method, fragment mass tolerance: not stated anywhere read (mqpar fragment tolerances not extracted; .apl names suggest HCD/FTMS for Mm2 only) -> not available.
- reduction/alkylation reagent: protocol lists DTT in the kinase buffer only; the search has fixed Carbamidomethyl, so alkylation was in the search space but the reagent is unstated -> not available (not "not applicable").
- fraction identifier 1 (no fractionation stated; mqpar fraction tags 1/3 are MaxQuant bookkeeping, ignored).

## INFERRED / conflicts / caveats
- INFERRED: Mm1 and Mm2 are treated as two separate source samples (source name = run name, biological replicate 1 each). The paper says "two experiments" on two different instruments but does not say whether they are the same kinase reaction re-injected or independent reactions, or which MCM subunits were in each. If they are the same digest, source name should be shared with technical replicate 1/2.
- `Phospho O18 (STY)` (MaxQuant custom modification, 18O-phosphate transfer) has no UNIMOD term (OLS UNIMOD search for 18O returned only Label/Deamidated/Delta 18O entries, none a phospho), so it is written as `NT=Phospho O18;TA=S,T,Y;MT=Variable` WITHOUT an accession; no accession was invented.
- Lys-C is added as a second cleavage agent from the protocol text; mqpar searches Trypsin/P only.
- Treatment is stated but no factor value column is declared (the two runs differ only by instrument); the CI gate gives the advisory no_factor_value.
- Acquisition DDA from PRIDE experimentTypes + protocol (top-N). Raw-file headers were not read (files not fetched); instrument per protocol text.

## Validation
parse_sdrf validate-sdrf --use_ols_cache_only passes for ms-proteomics and vertebrates (OLS ontology validation unavailable in the shell, structural only); sdrf_review.py prints [OK] (advisory: no_factor_value). Accessions MS:1001309 (Lys-C) verified live in OLS; UNIMOD:1/4/21/35, MS:1000556, MS:1002634, MS:1001251, MS:1000422 reused from accepted campaign files and not re-verified live.

## Review status
pending

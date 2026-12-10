# PXD032272 SDRF annotation report

## Study
An integrative transcriptomic and proteomic analysis of an industrial clavulanic acid-overproducing Streptomyces clavuligerus (PRIDE title). Paper: Kurt-Kizildogan et al., Appl Microbiol Biotechnol 2022;106:6139-6156, PMID 35945361, DOI 10.1007/s00253-022-12098-4. The paper is paywalled (not in PMC); its Data availability statement cites PXD032272 (verified on the Springer page), so the link is correct. Methods text was NOT readable.

## Scope, evidence and decisions
sandbox: 4 rows x 26 cols, template ms-proteomics v1.1.0 only (bacterium: no organism template applies).

Deposited vs annotated: PRIDE FTP (2022/11/PXD032272) holds 4 acquisitions (.wiff + .wiff.scan pairs): 160308_W1SA_..._SOZSET11, 160308_W3SA_..._SOZSET12, 160309_DEPA-1_..._AGMSET11, 160309_DEPA-2_..._AGMSET12. Per-run MGF, PeptideSummary and ProteinSummary files are search outputs, not raw. All 4 raw runs annotated, one row each (label free, no fractionation). comment[data file] lists the .wiff only.

Evidence: PX/PRIDE record (title, description: DEPA overproducer vs wild-type NRRL3585; sample and data protocols), FTP listing, ProteinSummary header (ProteinPilot/Paragon output; contaminant keratins, pig trypsin P00761). Species NCBITaxon:1901 verified in OLS. Instrument: PRIDE protocol text says TripleTOF 5600+ while the structured field says TripleTOF 5600; the protocol text was followed (MS:1002584, verified in OLS). Not checked against the .wiff header.

Modifications: dataProcessingProtocol says Paragon with the standard iodoacetamide Cys alkylation set, tolerances 0.05 Da precursor / 0.1 Da fragment. Written as Carbamidomethyl UNIMOD:4 C Fixed (consistent with the PX modification MOD:00397). No search file with the full parameter list was deposited.

Values left not available / not applicable:
- reduction reagent: not available (alkylation stated, reductant not stated in readable sources).
- dissociation method: not available (TripleTOF, not stated in readable sources).
- organism part, disease: not applicable (whole bacterial culture).
- growth condition, medium, harvest time: omitted (not in readable sources; likely in the paywalled Methods).

STATED vs INFERRED:
- STATED: organism, the two strains (DEPA and wild-type NRRL3585), instrument, search engine, tolerances, alkylation, label free.
- INFERRED: file-name to strain mapping (W1SA, W3SA = NRRL3585 wild type; DEPA-1, DEPA-2 = DEPA). "W" = wild type is inferred from the name and the study design. The biological replicate numbers 1, 2 per strain are inferred from file order (the W1 and W3 labels suggest W2 was not deposited or W1/W3 may be numbered differently). Trypsin is inferred (not stated in the readable protocol; pig trypsin contaminant present in results). Data-dependent acquisition is inferred (shotgun nanoLC-MS/MS, Paragon).

Conflicts: PRIDE instrument field (5600) vs protocol text (5600+).

SDRF file(s): PXD032272.sdrf.tsv. Validated with parse_sdrf validate-sdrf (--use_ols_cache_only; ontology checks unavailable offline, accessions verified manually in OLS) and sdrf_review.py [OK].

## Review status
pending

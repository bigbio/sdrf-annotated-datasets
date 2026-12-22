# PXD062027 SDRF annotation report

## Study
Reverse-engineered gas-fermenting acetogen strains recover enhanced phenotypes from autotrophic adaptive laboratory evolution (Clostridium autoethanogenum, NCBITaxon:84023; Valgepea lab, Univ. Tartu, Estonia). Paper: Ingelman H, Shaikh KM, Valgepea K. Microb Biotechnol 2025;18(8):e70208, DOI 10.1111/1751-7915.70208, PMID 40785032, PMC12335938 (CC-BY). The paper's Data Availability names PXD062027 (this study) and PXD047330 (JA1-1 data, RE3 vs JA1-1 comparison), so the PX-linked paper is the right one.

## Scope, evidence and decisions
Status: sandbox. 14 rows x 33 columns (14 RAW, label-free, 1 row per file). Templates: ms-proteomics v1.1.0, dia-acquisition v1.1.0, clinical-metadata v1.0.0 (declared only to license `characteristics[genotype]`; no bacterial/organism template exists).

Deposited vs annotated (PX PROXI record, `datasetFiles`, 2025/08 folder; PRIDE v3 project JSON also read): 14 `.raw` (RE3_batch_1-3, RE3_chemostat_1-3, RE1_chemostat_1-4, LAbrini_chemostat_1-4) plus chemostat_lib.predicted.speclib, CP110420_LAbrini.fasta, checksum.txt (not runs). All 14 annotated, none excluded. Counts match the stated bioreplicates exactly: RE3 batch 3, RE3 chemostat 3, RE1 chemostat 4, LAbrini chemostat 4. PRIDE `submissionType` is PARTIAL; RE2 and JA1-1 are not in this deposit (JA1-1 is in PXD047330). I did not list the FTP folder or open the raw headers.

Sample design (STATED, PRIDE sampleProcessingProtocol + paper): RE3 vs JA1-1 from 3 bioreplicate autotrophic batch bottle cultures on syngas with yeast extract (OD ~0.4); RE1 (4), RE3 (3) and LAbrini (4) from steady-state syngas chemostats without yeast extract at D ~1 per day. Culture and strain per file come from the file names.

Technical (STATED): Q Exactive HF (PX/PRIDE field and protocol text agree); DIA 400-1100 m/z, NCE 27; trypsin; 20 ug lysate alkylated with chloroacetamide, lysis buffer with 50 mM DTT, SP3 digestion; DIA-NN 1.8 default, fixed carbamidomethyl Cys + Met N-terminal excision, 1 missed cleavage. Only carbamidomethyl (UNIMOD:4, TA=C, Fixed) is written; chloroacetamide gives the same +57.021 adduct, and N-terminal Met excision has no UNIMOD modification. Accessions checked live in OLS: NCBITaxon:84023, PRIDE:0000600, MS:1002523; other terms (PRIDE:0000450, PRIDE:0000608, MS:1001251) are as in already validated files and the parse_sdrf OLS cache.

Values left `not available` / `not applicable`:
- dissociation method `not available`: not stated (HCD is likely on this instrument but INFERRED, so not written).
- precursor/fragment mass tolerance `not available`: DIA-NN default/automatic, no value stated.
- isolation window width `not available`: variable windows (15-136 m/z, 25 windows; the protocol lists only 8 of them), so no single scalar.
- organism part, cell type, disease `not applicable`: bacterial culture, no tissue or disease; CL has no bacterial cell term.
- material type `cell` (as in PXD007533).

Stated vs INFERRED: biological replicate = the number in the file name (index only; INFERRED that it is the culture replicate number, counts agree). Genotype text is paraphrased from the paper (RE3 CLAU_0471 deletion, RE1 CLAU_3129/spo0A deletion, LAbrini ALE isolate with five mutations, all from JA1-1). Raw-file headers were not inspected.

## Conflicts and open points a reviewer should attack
- Cultivation mode (batch bottle +1.5 g/L yeast extract vs chemostat YE-free, D ~1/day, PETC-MES medium, 37 C, pH 5 in chemostat) is STATED but has no licensed column in the declared templates (`culture medium` is cell-lines only, `temperature` metaproteomics only, `growth condition` plants only). It is encoded only by the file/source names. Adding a free-text `treatment` or the cell-lines template would be the alternative; this is why the status is sandbox.
- Declaring clinical-metadata for a bacterial culture only to license `genotype` is a stretch; the CI gate accepts it.
- `factor value[genotype]` mixes strain and (implicitly) cultivation mode; RE3 appears in both batch and chemostat rows with the same genotype text.
- No mass-spec search outputs are deposited except the predicted spectral library, so modifications come from the PRIDE data-processing text (DIA-NN settings), not a log.

Validation: parse_sdrf validate-sdrf --use_ols_cache_only passes for ms-proteomics, dia-acquisition and clinical-metadata (OLS dependencies not installed locally, so structural checks only); sdrf_review.py prints [OK].

## Review status
Pending (not yet reviewed).

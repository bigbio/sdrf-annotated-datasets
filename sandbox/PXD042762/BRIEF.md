# PXD042762 SDRF annotation report

## Study
Proteomic analysis of MNT-1 cells deficient in NPC1 protein (Rus et al., J Biol Chem 2023, "NPC1 plays a role in the trafficking of specific cargo to melanosomes"; PMID 37423302, PMC10407747, DOI 10.1016/j.jbc.2023.105024). Europe PMC text mining lists a PXD accession for the paper and the PX record links it, so the pairing is accepted.

## Scope, evidence and decisions
sandbox, 30 rows x 39 columns (30 raw x 1 label-free channel). Templates: ms-proteomics v1.1.0, human v1.1.0, cell-lines v1.1.0, clinical-metadata v1.0.0 (declared only to license `genotype` for the KO-vs-WT factor). Validates with parse_sdrf per template (structural only, OLS cache unavailable in this shell) and `sdrf_review.py` [OK].

Deposited vs annotated: PX record (proxi, resultType=full) lists 30 .raw files = 2 genotypes (WT, NPC1-KO) x 3 replicates (I, II, III) x 5 fractions (fr1-5), all 30 combinations present, plus `Ro1_inj_calcul_proteinGroups_MS.csv` and `checksum.txt`. All 30 raw annotated. File list re-derived from the PX record, not a cached count; PRIDE FTP folder not opened (the PX record is the file list of record).

Stated: human MNT-1 melanoma line (ECACC) in DMEM + 10% heat-inactivated FBS; NPC1-KO by CRISPR/Cas9, MNT-WT as control; n = 3 biological replicates; lysis, SDS-PAGE, Coomassie, gel slices, DTT reduction, iodoacetamide alkylation, in-gel trypsin; nanoLC on LTQ-Orbitrap Velos Pro; MaxQuant/Andromeda, Trypsin/P, 10 ppm precursor, Cys carbamidomethyl fixed, Met oxidation and N-terminal acetylation variable, label-free (LFQ).
Cell line: Cellosaurus MNT-1 = CVCL_5624 (melanoma, derived from metastatic lymph node, sex/age unspecified), verified live via the Cellosaurus API. Organism part `lymph node` (UBERON:0000029 per Cellosaurus) comes from Cellosaurus, not the paper. Disease `melanoma` (MONDO:0005105, verified in OLS). Instrument Orbitrap Velos Pro MS:1003096, verified in OLS. Fractionation `SDS PAGE` PRIDE:0000568, verified in OLS.

## Conflicts
- Instrument: PX record says LTQ Orbitrap Velos; paper Methods say LTQ-Orbitrap Velos Pro (twice). Paper used (precedence over PX fields); raw-file header was NOT read (no network from shell), so unconfirmed.

## INFERRED (why this is sandbox, not annotated)
- Fraction identifier 1-5 = `frN` in the file name, interpreted as the SDS-PAGE gel slice number. The paper never states the number of slices or that `fr` means slice; fractionation method set accordingly.
- WTI/II/III and NPC1I/II/III are taken as biological replicates 1-3 of each genotype (paper says n = 3 biological replicates; the file-name codes are not defined). The pairing of replicate I of WT with replicate I of KO has no meaning and is not claimed.
- Acquisition method DDA: not stated; assumed from MaxQuant LFQ and Velos Pro workflow.
- N-terminal acetylation written as Protein N-term (MaxQuant default meaning), paper says only "N-terminus acetylation". No mqpar.xml/parameters.txt deposited to confirm modifications.
- The KO clone used for MS is not named (4 of 30 clones were selected). KO row genotype is the generic `NPC1 knockout`.

## Values left not available / not applicable
- age, sex: not available (Cellosaurus unspecified; paper silent).
- cell type: not available (melanoma line; no CL term asserted).
- dissociation method, fragment mass tolerance: not available (not stated; no deposited search parameters).
- Not applicable is not used.
- Collision energy, MS1 range, passage number, authentication: omitted (optional, not stated).

## Reviewer attack points
1. Fraction = gel slice and replicate numbering are inferred from file names.
2. Velos vs Velos Pro conflict resolved by Methods text only.
3. clinical-metadata declared only to license `genotype`; `disease` = melanoma (cell line origin) on all rows including KO.
4. Organism part `lymph node` is from Cellosaurus site of origin, not the paper.

## Review status
pending.

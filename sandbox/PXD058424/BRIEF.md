# PXD058424 SDRF annotation report

## Study
Proteomics and phosphoproteomics analyses in obesity and type 2 diabetes (Bertalan et al., Proteomes 2025;13(4):67, DOI 10.3390/proteomes13040067, PMID 41441338, PMC12736859; the paper's Data Availability names PXD058424). University of Debrecen. Human serum, 90 individuals (30 control / 30 obese / 30 T2D) in ten TMTpro 10-plex series (9 individuals + 1 "supermix" pool each; ten tags of the 16plex set), 8 high-pH RP fractions per series, Orbitrap Fusion Lumos (CID MS2 ion trap 35%, SPS-MS3 HCD 55%). The deposit is the global (5% aliquot) proteome; the phospho-enriched rest is in the sibling PXDs named by the paper (PXD058428, PXD058421), not annotated here.

## Scope, evidence and decisions
Status: sandbox. 800 rows x 40 columns = 80 raw files x 10 channels. Templates: ms-proteomics + human (v1.1.0). Validates with `parse_sdrf validate-sdrf` for each template (structural only: OLS ontology deps not installed in this shell) and `sdrf_review.py` prints [OK].

Deposited vs annotated: 80 raw files re-derived from the PX proxi file list (10 series x 8 fractions, pattern L_U_<date>_{10xS1|S2..S10}_HpH<1-8>_<n>.raw; every series has exactly 8). All 80 annotated, no exclusions. Non-raw files: DDA_SDRF.sdrf.tsv (submitter SDRF), O2TD_TMT_GP_2024_S23467810.msf, human fasta.

Channel map (STATED): the TMT tag to individual map is taken verbatim from the submitter's deposited DDA_SDRF.sdrf.tsv (800 rows, lesSDRF v0.1.0), read through the PRIDE file viewer (browser; the raw URL forces a download). Tag order was NOT inferred. In every series: 126 = Supermix pool; 127C, 127N, 128N = control ("normal"); 128C, 129C, 129N = obesity; 130C, 130N, 131N = type 2 diabetes mellitus. Individuals per series (126, then 127C 127N 128N 128C 129C 129N 130C 130N 131N) are in scratch/PXD058424/sdrf_map_from_viewer.tsv; control IDs are numeric (e.g. 173), obese/T2D IDs are AK<n>. Fraction-1 rows of all 10 series were read, plus all 8 fractions of the S5 pool and all rows of AK49 and Supermix as spot checks (each individual = 8 consecutive rows, i.e. same channel across fractions); the other fractions were not individually read.
File numbering suffix differs per series (S1: HpH1..8 = 05,06,07,08,04,09,10,11) and is taken from the PX file list.

Fixed values: label TMT126..TMT131N; assay name = raw file stem + channel (one assay name per file x channel); biological replicate 1 (each individual measured once); technical replicate 1; fraction 1-8; DDA; Orbitrap Fusion Lumos (PX record, paper and submitter SDRF agree; raw headers not read, no shell network); trypsin; HpHRP fractionation; DTT / iodoacetamide (paper: DTT 55 C, IAA, S-Trap); dissociation CID (MS2) + HCD (MS3) with 35% / 55% NCE (paper); ms2 analyzer ion trap (paper: ion-trap CID MS2); 5 ppm / 0.6 Da (submitter SDRF values; not seen in paper text).

Modifications (paper, PD 3.1): fixed carbamidomethyl C, TMTpro K and peptide N-term; variable N-terminal acetyl, Met oxidation, phospho STY.

## Values left not available / not applicable
- age, sex: not available for individuals (paper gives group means only; clinical data in the supplement, not retrieved; submitter SDRF also "Not available"). Supermix: age/sex/individual = pooled.
- disease for Supermix: not available (composition of the pool is not stated; submitter wrote "not applicable").
- ancestry category: "European" for individuals as written in the submitter SDRF only (not seen in the paper text); not available for the pool.
- No cell type / cell line columns (serum).

## Stated vs INFERRED, conflicts
- INFERRED / open (reason for sandbox): the search modifications. The deposited PD .msf (the authoritative source) could not be read (no shell network). The submitter SDRF lists only TMTpro K/N-term fixed, carbamidomethyl fixed and oxidation (with PP=Protein N-term, TA=M, which looks wrong); the paper adds N-terminal acetyl and phospho STY. I followed the paper; the acetyl position (Protein N-term) is my reading of "N-terminal acetylation". Verify against the .msf Workflow XML.
- INFERRED: Supermix is given one source name per series (Supermix_S1..S10) to keep (source, replicate, fraction) unique; the pool may be one shared material.
- INFERRED: material type "organism part" for serum (fixed list has no biofluid value).
- Submitter SDRF itself is not clean (see mods; ancestry; per-channel tag strings like "TMT127C" are as given). The submitter's tag order within a series (126, 127C, 127N, 128N, 128C, 129C, 129N, 130C, 130N, 131N) was copied, not checked against the paper's Suppl Table S1 (not retrieved).
- Cohort size conflict: paper text reports 134 individuals (46/43/46) for the study overall, 90 (30/30/30) in the TMT part; the SDRF has 90 individuals + 10 pools.
- OLS live verification of organism part (serum), disease labels and UNIMOD accessions was not possible (OLS rate-limited, ontology deps absent); labels/accessions match values already used in validated campaign files (blood serum, obesity, type 2 diabetes mellitus, UNIMOD 4/2016/35); UNIMOD:1 and :21 per the brief.

## Review status
pending

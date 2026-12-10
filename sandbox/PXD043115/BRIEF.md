# PXD043115 SDRF annotation report

## Study
RpS19a depletion alters the haematopoietic translatome to directly drive tissue overgrowth (Drosophila melanogaster). Mitchell et al., "RpS19a depletion alters the hematopoietic translatome to drive tissue overgrowth", iScience 2026;29(10):117515, PMID 42774852, PMC13594744, doi 10.1016/j.isci.2026.117515 (CC BY). The paper's Data Availability cites PXD043115, and PRIDE lists this reference. Q Exactive Plus, MaxQuant label-free. Submitter Schittenhelm (Monash), lab head Zaytseva (ANU).

## Scope, evidence and decisions
Status: sandbox. 18 rows (18 RAW x 1 label-free channel), split into two files because lymph glands (tissue) and S2 (cell line) cannot share a file declaring `cell-lines`:
- `PXD043115-lymphgland.sdrf.tsv`: 6 rows, templates ms-proteomics + invertebrates (all v1.1.0).
- `PXD043115-S2.sdrf.tsv`: 12 rows, templates ms-proteomics + invertebrates + cell-lines (all v1.1.0).

Deposited vs annotated: PRIDE FTP (2026/08/PXD043115) holds 18 RAW, `Decoder.xlsx` (8.6 KB), and `txt_I/II/III.zip` (MaxQuant outputs). All 18 RAW are annotated; none excluded. The ProteomeCentral PROXI file list agrees (18 RAW).

Evidence for run to sample:
- Lymph gland (dataset 1): `P1CHH_20160708_Arjun_{W118,S19a}-r{1,2,3}`. Paper: 3 replicates per condition, control vs RpS19a KD, 3rd instar larvae. W118 = control (w1118 stock, BL39831, in the paper's key resources) and S19a = RpS19a KD are read from the file names (INFERRED from names).
- S2 (datasets 2 and 3): 12 files in two acquisition batches by file-name date, `P2CH20180125_{C1-3,Rps19_1-3}` and `P2CH20180720_{Control_1-3,Rps19_1-3}`. Control vs RpS19a dsRNA KD per file name (INFERRED from names).

Paper vs PRIDE: PRIDE organism part is "blood" (BTO:0000089); not used. For lymph gland the paper says "lymph gland", so I used UBERON:6001668 insect embryonic/larval lymph gland (checked in OLS). For S2 the organism part is `not available`.

Modifications (STATED in paper Methods, lymph gland MaxQuant: fixed Carbamidomethylation, variable Oxidation M, Acetylation protein N-term). The deposited `txt_*.zip` / mqpar were NOT opened, so the same three are applied to all 18 rows (S2 paper text says "as for" lymph glands). PRIDE's modification list (acetylated, monohydroxylated, iodoacetamide-derivatized residue) is consistent apart from the reagent wording; paper says chloroacetamide, used for the reagent columns.

Other values: instrument Q Exactive Plus MS:1002634 (PRIDE + paper; raw header not read). Trypsin MS:1001251. Reduction TCEP (PRIDE:0000609), alkylation chloroacetamide (PRIDE:0000600), 10 mM / 40 mM, stated for both lymph gland and S2/polysome prep. Label free; fraction 1; technical replicate 1. S2 line: Cellosaurus "Schneider 2" CVCL_Z232 (ThermoFisher R69007), medium "Gibco Schneider's S2 cell medium with 10% FBS", 28 C. Developmental stage for lymph glands: third instar larval stage (FBdv:00005339).

## Values left not available / not applicable
- Acquisition method DDA (PRIDE:0000627): INFERRED (shotgun + MaxQuant LFQ; not stated).
- dissociation method, collision energy (omitted), precursor/fragment tolerances: `not available`, nothing stated and search outputs not opened.
- strain or breed: `not available` (w1118 background of the KD driver line not stated).
- cell type (lymph gland: mixed haematopoietic compartment; S2): `not available`.
- sex: omitted (not stated). Disease: `not applicable` (genetic model, no disease).
- S2 organism part, developmental stage, `sample type`: `not available`. KEY OPEN POINT below.

## Open point (why sandbox)
The paper says S2 proteomics comprised whole-cell lysate "inputs" (10% of lysate, dataset 2) and pooled polysome fractions 7-12 (dataset 3), each control vs RpS19a KD. The deposit has two batches of 6 S2 runs, but which batch (20180125 or 20180720) is input and which is polysome is NOT stated in the PRIDE record or the paper text I read. The key is almost certainly `Decoder.xlsx`, which I could not read (binary, browser-only access, not downloaded) and which was not checked. The txt zips were also not opened. So the S2 sample material is left `not available` and the batch appears only in the source name. Fix: read Decoder.xlsx, then set `characteristics[sample type]`/organism part and, if wanted, enrichment process for polysomes.
Also: the KD driver / exact lymph-gland control genotype and dsRNA control identity are not stated; control is described as "control" only. Also not separated: the 25-gland vs 275/200 pooling numbers (paper and PRIDE agree-ish: PRIDE says 25 per condition run in triplicate, paper says 275/200 pooled per replicate; kept neither as a column).

## Conflicts
PRIDE sample protocol says "25 larval lymph glands ... approximately 275 pairs for control, 200 for KD" vs paper "approximately 275 lymph glands were pooled for each control replicate while 200 were pooled for the RpS19a KD". Not annotated (no tissue mass column used). PRIDE search software versions differ per dataset (v1.5.3.30 vs 1.6.016; UniProt Jul 2016 vs Jan 2018), consistent with two acquisition eras 2016 vs 2018.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` run once per declared template on each file: clean (OLS dependencies not installed here, so only structural validation ran). `sdrf_review.py`: [OK] for both files. Ontology accessions were looked up live in OLS (UBERON:6001668, FBdv:00005339, PRIDE:0000609, PRIDE:0000600) and Cellosaurus (CVCL_Z232).

## Review status
Pending. Not self-approved; a separate fresh-context reviewer is needed.

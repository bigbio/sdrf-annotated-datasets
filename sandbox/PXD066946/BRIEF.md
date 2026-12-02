# PXD066946 SDRF annotation report

## Study
Proteomic sex determination vs osteological sex estimation (amelogenin AMEL-X/AMEL-Y peptides from tooth enamel of 19th-century New Zealand cemetery individuals). Submitter T. Kleffmann, lab head C. King, University of Otago. Paper: King CL et al., Am J Biol Anthropol 2025;188(3):e70170, DOI 10.1002/ajpa.70170, PMID 41251609. The PX/PRIDE record lists this DOI. The paper is subscription-only (not in PMC); only the Europe PMC abstract was read, so the PXD citation inside the paper is unverified.

## Scope, evidence and decisions
sandbox. 51 rows (51 deposited `.wiff` runs, label-free, one run = one enamel sample), 32 columns. Templates: ms-proteomics v1.1.0 + human v1.1.0 (applied to every row).

- Deposited vs annotated: PX `datasetFiles` and the FTP listing give 51 `.wiff` (each with a `.wiff.scan`), 4 `.msf` search outputs, a Skyline `.sky`/`.sky.view`, and `RawDataFile_to_SampleName_Translation.txt`. All 51 `.wiff` are annotated; `.scan`, `.msf`, `.sky` are not raw runs. The translation file lists 52 samples; SJM 11 (`B11_27`) has no deposited `.wiff` and is not annotated. Runs came from four acquisition batches (`22083_E1`..`E4`, `23038_E1/E2`); the batch is not a sample property and is not recorded.
- Run to sample map is STATED by the submitter's translation file (verbatim copy in scratch). Source names are the submitter's sample numbers with spaces removed (SJM1, LA5, LG3, D2...). One INFERRED link: translation `LA 5 = A5E_127` while the deposited file is `23038_E2_PRM_5AE_127.wiff` (transposed letters); mapped to LA5.
- SJM 3A/3B and SJM 20A/20B are kept as separate sources (two files each); whether they are two samples of one individual is not stated.
- Biological replicate = running index 1..51 in file-group order (a uniqueness counter, INFERRED; no replicate structure is stated).
- Organism Homo sapiens (PRIDE NEWT:9606); organism part `tooth enamel` (BTO:0001844, as chosen by the submitter and confirmed in OLS; UBERON `enamel` UBERON:0001752 is the alternative). Material type `tissue`.
- Instrument: the Methods text says "5600+ Triple TOF (AB Sciex)", so `TripleTOF 5600+` MS:1002584; the PRIDE structured field says TripleTOF 5600 (MS:1000932). Both terms verified in OLS. No raw header was readable (no network from the shell).
- Acquisition: targeted PRM, 1.5 s cycle, MS1 m/z 400-1300, 8 PRM scans (stated) -> `PRIDE:0000629`; MS1 range filled. PRIDE experimentType says SRM/MRM (PRIDE:0000311); the Methods say PRM, so PRM was used.
- Sex (stated only for 4 runs): the submitter's deposited search-output names give D2 = Female, G3E = Male, S2B5 = Subadult Female, S5B1 = Subadult Male. These are used for `sex` and `factor value[sex]` on those 4 rows. All other rows are `not available` because the per-individual proteomic/osteological sex table is in the closed paper.
- Modification: Oxidation (M) variable (UNIMOD:35), based on the data-processing protocol (male peptide Ser-Met(oxidized)-Ile-Arg-Pro-Pro-Tyr). INFERRED as a variable search/peptide modification: the deposited `.msf` files are SQLite and could not be read here, so the actual search modifications are unverified. PX also lists MOD:00425 monohydroxylated residue (probably hydroxyproline); not encoded.

## Values left not available / not applicable
- `age`, `developmental stage`, `disease`: not available. The paper has individual ages and the cemetery context, but it is closed; `Subadult` appears only in 2 file names, which is not a usable age or an EFO stage for all rows.
- `cell type`: not applicable (enamel peptides, not cells).
- `cleavage agent details`: not applicable. The protocol extracts native peptides with 5% HCl and a ZipTip clean-up; no protease step is described (INFERRED from the protocol's silence).
- `reduction reagent`, `alkylation reagent`: not applicable (no such step described; INFERRED). Caveat: if the deposited `.msf` declares Carbamidomethyl as fixed, these must be changed to `not available` (see ANNOTATOR_BRIEF PXD048052).
- `dissociation method`, `collision energy` (protocol says only "rolling collision energy"), mass tolerances: not available (Skyline PRM analysis; no search settings stated).

## Conflicts
- Instrument 5600 (PRIDE field) vs 5600+ (Methods): Methods used.
- PRM (Methods) vs SRM/MRM (PRIDE experiment type): PRM used.
- Paper cohort n = 57 individuals vs 52 samples in the translation file vs 51 deposited runs: only deposited runs with a sample are annotated.

## Review status
pending

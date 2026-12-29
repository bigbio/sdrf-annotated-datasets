# PXD028349 SDRF annotation report

## Study
Proteomic and biological analysis of metformin senomorphics effects on the mesenchymal stromal cells (Acar et al., Front Bioeng Biotechnol 2021, PMID 34676202, PMC8524175, doi 10.3389/fbioe.2021.730813). The paper states the PRIDE accession PXD028349 in its Methods, so the PX link is correct.

## Scope, evidence and decisions
sandbox: 40 rows (40 deposited .wiff runs, one row each, label-free) x 35 columns. Templates: ms-proteomics + human (v1.1.0). `cell-lines` deliberately NOT declared: the MSCs are primary adipose-derived cells (ATCC PCS-500-011, passage 3), not a cell line.

Deposited vs annotated: PX record and PRIDE FTP list 40 .wiff (+ matching .wiff.scan companions) and 18 .group (ProteinPilot search outputs, 0.7-5.8 GB, not opened). All 40 .wiff are annotated; .scan/.group are companions, not runs. 24 whole-cell (WC) runs = 8 sample units x SET11-13; 16 secretome (SCRTM) runs = 8 sample units x SET11-12.

STATED (paper Methods/Results/PX): human adipose MSCs treated with metformin (3, 6, 9 mM per Results) vs untreated control for 6 weeks; whole-cell lysate (guanidinium chloride, TCEP, CAA, Lys-C + trypsin, InStageTip, 3 SDB-RPS fractions) and secretome (serum-free 24 h, StrataClean beads, TCEP, IAA, Lys-C + trypsin, C18 StageTips); TripleTOF 5600+ (Eksigent nanoLC 400), DDA, ProteinPilot 4.5 vs UniProt human. Label-free.

INFERRED (no deposited sample sheet exists):
- SET11/12/13 in WC files = the 3 SDB-RPS fractions (fraction identifier 1/2/3). Inferred from the paper's "three fractions" and three SET suffixes per WC run.
- In secretome files SET11/12 = technical replicates (technical replicate 1/2), fraction 1 (not fractionated).
- Secretome "Batch2" (200222/200223 runs) vs first batch (200124/200125) = biological replicate 2 vs 1. Paper says 2 biological x 2 technical per condition per compartment (= 16 + 16 runs), which fits the secretome layout but NOT the 24 WC files.
- WC: two runs per condition ("F" vs "RPT"; for 3 mM 200108 vs 200109) assigned technical replicate 1/2 under one source (biological replicate 1) because "RPT" means repeat. They could equally be biological replicates; the paper's 2x2 design cannot be reconciled with 8 WC units, so this is the weakest mapping.
- Control labels: "Cont"/"CTRL" = untreated control.
- Day "D35" in file names vs "6 weeks" in abstract: treatment duration not written into the SDRF values.

Instrument: PRIDE field says TripleTOF 5600; paper says TripleTOF 5600+ (MS:1002584). Used the paper (wiff headers not read here; no raw access). Possible PRIDE-vs-paper conflict, low impact.

Modifications: the deposited ProteinPilot .group search files were not readable, and the paper gives no search parameters. Carbamidomethyl (C, fixed, UNIMOD:4) is written because alkylation with CAA/IAA is stated and PRIDE lists "iodoacetamide derivatized residue"; this is INFERRED, and no variable mods are asserted (PRIDE also lists acetylated and monohydroxylated residue; not asserted).

Enzyme: Lys-C then trypsin were both used; `comment[cleavage agent details]` is single-valued in the template so Trypsin is written and Lys-C is only noted here.

Reagents per compartment: WC = TCEP / chloroacetamide (PRIDE:0000600); secretome = TCEP / iodoacetamide (PRIDE:0000599). Both carbamidomethylate cysteine (UNIMOD:4).

## Values left not available / not applicable
- age, sex, ancestry category, individual, developmental stage: `not available` (ATCC donor not described in the paper).
- dissociation method, collision energy, precursor and fragment tolerance: `not available` (not stated; search outputs unreadable).
- fractionation method: WC = free text "SDB-RPS StageTip fractionation (3 fractions)" (no PRIDE term found); secretome = `not applicable`.
- material type for secretome: `not applicable` (conditioned medium; the allowed enum has no matching value). organism part / cell type give the cell origin (adipose tissue, UBERON:0001013; mesenchymal stem cell of adipose tissue, CL:0002570).
- disease `normal`: healthy-donor MSCs; paper has no disease.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` clean for default, `--template ms-proteomics` and `--template human` (OLS term validation unavailable in the shell; accessions verified live in OLS instead: MS:1002584, MS:1001309, PRIDE:0000609/0000600/0000599, UBERON:0001013, CL:0002570). `sdrf_review.py` prints [OK].

## Conflicts
PRIDE instrument (5600) vs paper (5600+); paper design (2 bio x 2 tech, 32 runs) vs 40 deposited runs; D35 vs six weeks.

## Review status
pending

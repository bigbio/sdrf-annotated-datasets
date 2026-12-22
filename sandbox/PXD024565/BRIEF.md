# PXD024565 SDRF annotation report

## Study
Proteomic analysis of curcumin analogue MS13 (1,5-bis(4-hydroxy-3-methyoxyphenyl)-1,4-pentadiene-3-one) treated human glioblastoma U-87 MG cells (Lee YQ et al., Front Mol Biosci 2021, PMID 33996900, PMCID PMC8119891, DOI 10.3389/fmolb.2021.645856). The paper's data availability statement names PXD024565 as the Glioblastoma dataset and PXD024564 as the Neuroblastoma dataset.

## Scope, evidence and decisions
sandbox: 6 rows x 36 cols (6 runs, label free, 1 fraction). Templates ms-proteomics + human + cell-lines (v1.1.0); validated per template with parse_sdrf (structural only, OLS deps not installed in this shell; ontology terms verified live in OLS by hand) and sdrf_review.py [OK].

Deposited vs annotated: PRIDE holds 6 mzML peak lists (runs 1,2,7,8,9,10), 6 search outputs 1.p-6.p, and loose Agilent AcqData files (ActualDefs.xml, MassCal/Peak/PeriodicActuals/Scan.bin) for prefixes 1C,1M,4C,4M,5C,5M. There is no vendor .d folder and no true raw file. README.txt maps each .p to one set of bins plus one mzML: 1.p = 1CMS + run 1, 2.p = 1MMS + run 2, 3.p = 4CMS + run 7, 4.p = 4MMS + run 8, 5.p = 5CMS + run 9, 6.p = 5MMS + run 10. All 6 runs are annotated. comment[data file] uses the per-run `<n><C|M>MSPeak.bin` (RAW-classed in PRIDE) because mzML must not be used there; the whole run is the set of its bins, so this is a representative, not a single raw file.

Design: U-87 MG (ElabScience) cultured in EMEM + 10% FBS + 1% pen/strep; vehicle control 0.2% DMSO vs 14 uM MS13; 3 independent experiments (BR1, BR4, BR5 per file names). Run names `n-BRx-TR1-C48|M48`: C = control, M = MS13; the C/M to condition reading is INFERRED from the letters (consistent with deposit naming CMS/MMS and with the paper's control/treated design), not stated in text. BR numbers 1/4/5 are taken from the file names. DDA (aMSMS = auto MS/MS) from file name, shotgun per paper. Trypsin 1:20, DTT reduction, IAA alkylation, fixed carbamidomethyl (+57.02), fragment tolerance 0.1 Da, MS 110-3000, MS/MS 50-3000 all stated in Methods (PEAKS X).

Verified accessions (live OLS/Cellosaurus): MS:1002783 (6550 iFunnel Q-TOF LC/MS), MONDO:0018177 (glioblastoma), UBERON:0000955 (brain, organism part INFERRED from glioblastoma origin), EFO:0005237 (U-87 MG), CVCL_0022 (U-87MG ATCC; Cellosaurus: male, age unspecified), UNIMOD:4, MS:1001251, PRIDE:0000627, PRIDE:0000608, PRIDE:0000599.

## Left not available / not applicable
age: not available (Cellosaurus "age unspecified"). sex = male is from Cellosaurus, not the paper. dissociation method, collision energy: not available (not stated; CID assumed for Q-TOF but not written). precursor mass tolerance: not available (20 ppm in the paper is the LFQ tolerance, not the search precursor tolerance). No variable modifications stated, so only carbamidomethyl is declared; the .p files are PEAKS binary outputs that could not be read, so the search was not cross-checked.

## Conflicts and open points
1. Cell type: the PX record title and description say neuroblastoma, and PXD024565 is grouped with SH-SY5Y by the PX text; the paper says PXD024565 = glioblastoma (U-87 MG) and PXD024564 = neuroblastoma. Paper followed (stated). PXD024564 also uses C48/M48 names with BR2/3/7, so file names do not discriminate.
2. "48" in the file names vs the paper: U-87 MG was treated for 24 h, SH-SY5Y for 48 h. If 48 means 48 h, the files could be neuroblastoma data. Unresolved; treatment time deliberately not written into SDRF values.
3. Instrument: PX field 6520A Q-TOF, submitter keyword Agilent 6550 iFunnel, paper "65000 iFunnel Q-TOF" (typo). 6550 iFunnel chosen (MS:1002783; not 6550A). No raw header available to confirm.
4. Cellosaurus: vendor is ElabScience, not ATCC; CVCL_0022 (ATCC-derived line) is chosen as the standard U-87 MG entry; the original Uppsala line is CVCL_GP63.
5. Paper has 3 biological replicates but numbering 1/4/5 reflects deposit naming only.

## Review status
pending

# PXD024564 SDRF annotation report

## Study
Proteomic analysis of the anti-proliferative and apoptotic effects of the curcumin analogue MS13 on human neuroblastoma (SH-SY5Y) cells. Lee YQ et al., Front Mol Biosci 2021;8:645856, DOI 10.3389/fmolb.2021.645856, PMID 33996900. The paper's Data Availability statement cites PXD024564 for the neuroblastoma data (PXD024565 is the glioblastoma/U-87 MG dataset, not annotated here).

## Scope, evidence and decisions
Status: sandbox. 6 rows x 34 columns (6 runs x 1 label-free channel), templates ms-proteomics + human + cell-lines (v1.1.0). `parse_sdrf validate-sdrf` passes (no template, and once per template; OLS ontology checks were unavailable in this environment, so accessions were verified by hand, see below). `sdrf_review.py` prints [OK] with one advisory (peak_list_data_file).

Deposited vs annotated (re-derived from the PRIDE FTP listing, README.txt and the PX record): 6 mzML files (3-BR2-TR1-C48, 4-BR2-TR1-M48, 5-BR3-TR1-C48, 6-BR3-TR1-M48, 5-BR7-TR1-C48, 6-BR7-TR1-M48, each `-aMSMS-40_63_-0_1uL.mzML`), 6 PEAKS search outputs (1.p-6.p), and Agilent MassHunter .d component files (CMS/MMS *.bin/xml/xsd) for only three acquisition pairs (2, 3, 7). All 6 runs are annotated. The README.txt mapping links each .p to one mzML and one set of raw components: 2C = 3-BR2-C48, 2M = 4-BR2-M48, 3C = 5-BR3-C48, 3M = 6-BR3-M48, 7C = 5-BR7-C48, 7M = 6-BR7-M48 (stated by the PRIDE-generated README).

Sample: SH-SY5Y (Cellosaurus CVCL_0019, checked live: female, 4 years, neuroblastoma, bone marrow metastasis). Paper (Methods): cells from ATCC, EMEM + 10% FBS + 1% pen/strep, 37 C 5% CO2; MS13 10 uM for 48 h vs 0.2% DMSO vehicle; three independent experiments; RIPA lysis, 60 ug in-solution digestion, DTT reduction, iodoacetamide alkylation, trypsin 1:20 37 C 24 h, C18 desalting; Agilent nano-ESI Q-TOF with C18 chip, 40 min gradient; PEAKS X search of UniProt human, carbamidomethyl 57.02, fragment tolerance 0.1 Da, trypsin, FDR 1%; PEAKS Q label-free quantification.

Verified accessions (OLS via browser, Cellosaurus API): MONDO:0005072 neuroblastoma; MS:1000677 (6520A) and MS:1002783 (6550 iFunnel Q-TOF LC/MS) exist; CVCL_0019 SH-SY5Y; culture medium written as `MEM` (the NCIT term could not be re-resolved live; the label has precedent in other campaign files; the paper's FBS/antibiotic supplements are not in the column). PRIDE:0000627, PRIDE:0000608, PRIDE:0000599, UNIMOD:4, MS:1001251 were reused from approved campaign files and not re-queried.

Values left `not available`: dissociation method (Q-TOF CID not stated in the paper), precursor mass tolerance (only the 20 ppm PEAKS Q quantification tolerance is stated, not the search tolerance). `not applicable`: organism part (cell line).

Stated vs INFERRED:
- Stated: cell line, medium, MS13 10 uM / 48 h vs DMSO control, trypsin, DTT, iodoacetamide, carbamidomethyl, fragment tolerance 0.1 Da, run list, run-to-.p mapping (README).
- INFERRED: that the filename tokens C48 = DMSO control at 48 h and M48 = MS13 at 48 h (the paper never explains C/M/BR/TR naming; C and M also appear in the CMS/MMS component names); that BR2/BR3/BR7 are biological-replicate indices (written as 2, 3, 7; paper says three independent experiments); TR1 = technical replicate 1; DDA from "aMSMS" naming plus "shotgun" in the PX description.
- Oxidation (variable) is NOT annotated because no source states it.

## Conflicts and open points
- Instrument: PX structured field says 6520A Q-TOF (MS:1000677), but the submitter keyword says "Agilent 6500 iFunnel QTOF" and the paper describes a chip-based nano-ESI Q-TOF. A 6520 has no iFunnel, so 6550 iFunnel Q-TOF LC/MS (MS:1002783) was used; the exact 6550 vs 6550A vs 6520 model could not be read from deposited files (ActualDefs xml carries no model string; no complete .d with a method/instrument header is deposited).
- comment[data file]: the only complete per-run files are the mzML peak lists; the Agilent raw is split into partial component files for only 3 of 6 runs. The mzML names are used (advisory peak_list_data_file). This breaks the vendor-raw-only rule and a reviewer may prefer to hold the file column.
- Sample-level search parameters are from the paper Methods only; the .p PEAKS files were not opened.

## Review status
Pending (not reviewed).

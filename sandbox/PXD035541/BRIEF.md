# PXD035541 SDRF annotation report

## Study
Early Secretory Pathway glycoprotein analysis dataset. Munteanu CVA et al., "Defining the altered glycoproteomic space of the early secretory pathway by class I mannosidase pharmacological inhibition", Front Mol Biosci 2022 (PMID 36699698, PMCID PMC9869281, DOI 10.3389/fmolb.2022.1064868). The paper's Data Availability names PXD035541, so the PX-linked paper is the right one. A375-ST Tyr melanoma cells, untreated (CTR) vs kifunensine (KIF); ConA lectin capture + Endo H HexNAc glycopeptides (trypsin, Glu-C or both) and Endo H-released glycans.

## Scope, evidence and decisions
sandbox. 42 rows x 40 columns, templates ms-proteomics + human + cell-lines (all v1.1.0), validated with parse_sdrf per template (offline: ontology checks skipped) and sdrf_review.py [OK].

Deposited vs annotated: 42 raw files re-derived from the ProteomeCentral PROXI record (PRIDE FTP listing timed out; PRIDE API not used): 39 glycopeptide LC-MS/MS runs + 3 glycan files (A375ST-KIF/CTR/unlabelled "EndoHreleasedGlycans.raw"). All 42 annotated. Also deposited (not rows): MaxQuant_1.6.0.1.zip, MaxQuant_Results.zip (not opened, no shell network).

Glycopeptide rows (STATED from file names + Methods): file name pattern `<date>_<NN>ST-<CTR|KIF><Tryp|GluC|GluCTryp>_GlycoPeps<HCD|HCDExList>_<amount>ng_oncolumn_run<NN>.raw`. Condition = CTR/KIF, enzyme = Tryp / GluC / GluCTryp. Source name = condition + enzyme + batch (NN). Label-free, 1 fraction. DDA top-10 HCD, Orbitrap 7,500 resolution; MaxQuant v1.6, Trypsin/P and/or GluC; Carbamidomethyl C fixed; Met oxidation, HexNAc (UNIMOD:43) and dHexHexNAc (HexNAc(1)dHex(1), UNIMOD:142) on Asn, protein N-term acetyl variable; 7 ppm precursor (20 ppm first search), 0.02 Da fragment (Methods 2.8, not the deposited parameters). Reduction TCEP, alkylation chloroacetamide (Methods 2.3, "5 mM TCEP and 10 mM chloroacetamide").

Instrument: Methods 2.6/2.7 state LTQ-Orbitrap Velos Pro for both glycan and glycopeptide runs, so MS:1003096 Orbitrap Velos Pro is used; the PX record lists LTQ Orbitrap Velos (MS:1001742). Raw headers not read (no network in shell). Conflict flagged.

Cell line: A375 / A-375 (CVCL_0132; skin, female, 54Y, melanoma) as in PXD042899. Cells stably express soluble human tyrosinase (A375-ST Tyr); genotype is not licensed by the declared templates, so this is described only here and in the source name.

## Values left not available / not applicable
- cell type: not available (A375 line, no cell type stated).
- collision energy, glycopeptide: not available (not stated; 40-55 collision energy only for the manual glycan MS/MS, unitless, not entered). Glycan rows: precursor/fragment tolerance not available (10-20 ppm manual matching, no search).
- Glycan rows: cleavage agent, modification parameters not applicable (released glycans, no peptide search); reduction/alkylation not available.
- Acquisition method of glycan rows: no PRIDE term fits manual precursor selection by direct nanoESI infusion; PRM (PRIDE:0000629, targeted MS/MS) is the closest of the four allowed PRIDE terms. INFERRED; DDA would be wrong.
- Unlabelled glycan file A375STEndoHreleasedGlycans.raw: treatment not available (name lacks CTR/KIF).

## Stated vs INFERRED
- STATED: organism, cell line, treatment (30 uM kifunensine overnight), enzymes, reagents, modifications, instrument model, DDA/HCD.
- INFERRED: (1) CTR/KIF/enzyme per file read from file-name tokens (paper gives no file map); (2) biological replicate = dense rank of the two-digit batch code in the name (01,02,04,05 -> 1..4); the paper only says biological triplicates; trypsin arms have batches 01/02/05, Glu-C and GluC+Trypsin only 04; (3) technical replicate = sequential order by (date, run number) within a source, injections include HCD and HCDExList methods (Methods: exclusion lists used for repeat injections) and varying on-column amounts; (4) "GluCTryp" = both enzymes (Methods: "trypsin ... or/additionally GluC"), sequence/order not stated, two cleavage columns; (5) glycan PRM acquisition term; (6) untreated glycan A375ST file left unassigned.
- 39 peptide rows vs the "ExList"/"HCD" split is not encoded (no SDRF column); it is visible in the assay names.

## Conflicts
PX instrument (Velos) vs paper (Velos Pro): paper used. PX modifications list (MOD terms) vs search: Methods used. Search parameters not checked against the deposited MaxQuant zips.

## Review status
pending

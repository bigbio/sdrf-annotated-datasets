# PXD052486 SDRF annotation report

## Study
Loss of Eml1 alters microtubule-associated protein networks in mouse brain heterotopia (Koc University, Ozlu lab). Commun Biol 2025, doi 10.1038/s42003-025-08394-0; its Data availability statement cites PXD052486 (verified on nature.com). PRIDE v2 record (title, protocols, instrument Q Exactive, MaxQuant 2.4.7.0) read directly. PRIDE did not list a PMID/PMCID; the DOI was read from the PX record.

## Scope, evidence and decisions
sandbox. 432 rows x 41 columns from 360 deposited .raw files (plus 4 non-raw files: checksum.txt, Rawfiles_info.txt and 3 *_combined.zip result bundles, not annotated).
File list: PRIDE v2 project summary plus browser file-list capture (364 entries, 360 .raw, no duplicates, saved in scratch). The PRIDE FTP and the file viewer timed out repeatedly, so Rawfiles_info.txt and the mqpar/MaxQuant outputs inside the zips could not be read.

Deposited vs annotated (all 360 raw files annotated):
- Cortex label-free proteome (216 files): WT1-3 and cKO1-3 E15.5 cortices x 12 fractions (F1-F11 + FT) x 3 injections. 216 rows.
- NPC microtubule pelleting (72 files): wt1/wt2/cko1/cko2 x 6 gel pieces x 3 injections, label-free. 72 rows.
- NPC dimethyl (72 files, BY_CP_2_4_* and BY_CP_BR2_*): 2 replicates x 12 fractions x 3 injections; each file carries light and heavy channels = 144 rows.
Total 216 + 72 + 144 = 432.

Templates: ms-proteomics v1.1.0 + vertebrates v1.1.0 + clinical-metadata v1.0.0 (the last only to license characteristics[genotype]). Declared on all rows. Validation with parse_sdrf (each template, --use_ols_cache_only) clean, but OLS ontology checks were not installed (structural only); sdrf_review.py prints [OK]. Ontology accessions verified live in OLS: UBERON:0000956, CL:0011020, DOID:0111169, PRIDE:0000848 (DIMETHYL0), PRIDE:0000852 (DIMETHYL8), PRIDE:0000608, PRIDE:0000599, PRIDE:0000564, PRIDE:0000568. Others (MS/UNIMOD/PATO/NCBITaxon) are standard terms reused from earlier campaign files and not re-queried.

Stated: organism, genotypes (Eml1 fl/fl and Eml1 fl/fl Emx1-Cre on C57BL/6J), E15.5 cortices and E14.5 Pax6+ NPCs, DDA on Q Exactive, HCD NCE 26, MS1 400-1500, trypsin, DTT/IAA (cortex), 12 hpHRP fractions, dimethyl light (CH2O) vs heavy (13CD2O), six SDS-PAGE gel pieces for pelleting, MaxQuant fixed Cam, variable N-acetyl/Met-ox, dimethyl Nter0/Lys0/Nter8/Lys8 variable.

INFERRED (reason sandbox):
1. Dimethyl light = control (WT), heavy = cKO: the Methods say controls and cKOs were labelled with light and heavy "respectively"; no label swap is mentioned. Rawfiles_info.txt (not readable) may state it.
2. Dimethyl replicate numbering: BY_CP_2_4_* = replicate 1, BY_CP_BR2_* = replicate 2. Order is a guess; only "two biological replicates" is stated.
3. FT (flow-through) = fraction 12 (11 numbered + FT = 12 fractions).
4. Technical replicate numbers: taken from the file-name suffix except 14 files where names collide or are incomplete; those were renumbered by acquisition date: cortex cko2 all 12 fractions and FT, second injection dated 20220906 labelled _1 was set to 2; cko1_MP_F1 (no suffix) = 1; cko1_MP_F3 dated 20220617 labelled _3 set to 1 (list in scratch/techrep_fixes.txt). Run order itself is stated by date; the renumbering is the inference.
5. wt_MP_F5_* (no replicate digit) assigned to wt1 (wt1 has no F5; wt2 already has F5; acquisition date matches wt1).
6. Modifications are from the PRIDE data-processing text, not mqpar.xml: Acetyl taken as Protein N-term (MaxQuant default); dimethyl heavy as UNIMOD:330 (2H(6)13C(2), +8 over light 36). Carbamidomethyl on all rows (stated fixed). Dimethyl mods listed on dimethyl-file rows only; label-free rows carry "not applicable" in the four extra modification columns.
7. DTT/IAA on NPC dimethyl rows taken from "similar to cortex" wording; for the pelleting gel-digestion rows reagent columns are "not available".
8. disease: cKO = subcortical band heterotopia (taken from the PX record DOID and paper title; the embryonic stage predates the heterotopia), WT = normal. WT genotype "wild type" follows file names/figure legends; the control genotype is not explicitly defined in the paper (likely Eml1 fl/fl without Cre).

Left not available / not applicable: sex (males and females pooled, not per sample); mass tolerances (MaxQuant defaults, not stated); cell type for cortex tissue = not applicable; reagents for gel-digestion rows (not available).
Conflicts: none between PRIDE and paper (instrument Q Exactive in both; raw header not checked).

## Review status
pending

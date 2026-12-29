# PXD030796 SDRF annotation report

## Study
Comparison of SPEED, S-Trap and In-Solution based sample preparation methods for tandem mass spectrometry (sheep kidney cortex and plasma, SWATH-MS, TripleTOF 5600+). Univ. Otago Christchurch (Cameron lab). Paper: Int J Mol Sci 2023, PMC10094439 (PMID 37047281); its Data Availability cites PXD030796 (SWATH) and PXD030797 (DDA). The PX record itself still says "publication pending", so the link is paper-to-PXD only.

## Scope, evidence and decisions
Status: sandbox. 54 rows = 18 prepared samples (PS1-PS18) x 3 SWATH injections. Deposited-vs-annotated: PRIDE FTP lists exactly 54 `20027_E1_SW_PS<n>_<k>.wiff.scan` files (no .wiff, no raw others); all 54 annotated. Other deposited files (library .txt, fasta, two search-result xlsx, submitter metadata txt) are not runs.

Evidence: submitter file `Proteome_xchange_meta_data_file_SWATH.txt` (on the PRIDE FTP) gives the file -> sample map, tissue (odd PS = plasma, even PS = kidney cortex), disease (PS1,2,7,8,13,14 = heart failure; the rest normal), sex female, stage adult, TripleTOF 5600+, TCEP. Its data-file names were checked against the FTP listing; one typo corrected (PS2 file listed as `PS2_3`, deposited name is `PS2_38`). Paper Methods: 3 sheep (2 healthy, 1 pacing-induced ADHF), paired kidney cortex + plasma, 3 prep methods x 3 animals x 2 tissues = 18 preps (matches 6 HF + 12 normal), trypsin, TCEP + chloroacetamide, each sample injected 3 times (= technical replicates 1-3, ordered by run number), SWATH 34 variable windows 400-1250, library from DDA search (SearchGUI/X!Tandem, 50 ppm / 0.2 Da). Declared templates: ms-proteomics, vertebrates, dia-acquisition (each validated against the whole file).

Modifications are from the paper's DDA library search (fixed carbamidomethyl C; variable oxidation M, protein N-term acetyl, carbamidomethyl K, Glu/Gln->pyro-Glu, pyro-carbamidomethyl); the deposited search xlsx files (24 and 36 MB) were not opened. Tolerances 50 ppm / 0.2 Da are the DDA-library values, not SWATH extraction (75 ppm in PeakView).

## Left not available / not applicable
- strain or breed: not available (not stated).
- fraction/dissociation method: dissociation `not available` (not stated; TripleTOF SWATH is presumably CID, not asserted).
- Sample-prep method (SPEED / S-Trap / in-solution) is NOT a column: no source maps PS numbers to methods, so it is unannotated and is the main gap.
- biological replicate = 1 on all rows (as in the submitter file). It is a placeholder: animal identity per PS is unknown beyond HF vs normal (two normal animals indistinguishable). Rows stay unique through source name PS1..PS18.

## Stated vs INFERRED
Stated: species, tissues, HF/normal split (submitter file, consistent with paper counts), SWATH, instrument, enzyme, reduction/alkylation reagents, injection count. Sex "female" and stage "adult" come from the submitter file only; the paper does not report them. INFERRED: technical replicate order; source names; disease column for "normal" mapped to PATO "normal"; mods taken from library-building search applied to SWATH rows.

## Conflicts
- Submitter file lists alkylation as `NT=CIAA; AC=PRIDE:0000598`; PRIDE:0000598 is the generic "Alkylation reagent" class, so used Chloroacetamide (ClAA) PRIDE:0000600 per paper.
- PRIDE `modifications` says "No PTMs"; overridden by paper search parameters.
- Submitter file `PS2_3` vs deposited `PS2_38` (corrected).
- Data files are `.wiff.scan` only (the matching .wiff files are not deposited); names used as deposited.

## Validation
parse_sdrf validate-sdrf (ms-proteomics, vertebrates, dia-acquisition; OLS cache only, ontology checking unavailable so accessions were verified live in OLS: MS:1002584, MONDO:0005252, PATO:0000461, UBERON:0001969, UBERON:0001225, PRIDE:0000450/0000600/0000609, UNIMOD 1/4/26/27/28/35) clean; sdrf_review.py prints [OK].

## Review status
pending

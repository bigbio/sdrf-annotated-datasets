# PXD045452: BLOCKED (partial annotation, sandbox only)

## Reason
1. No raw data for the specimens. None of the specimen .d folders in Archaeological_samples.zip holds analysis.baf
   (verified in the zip central directory). The 86 annotated specimen folders hold exported .mgf peak lists only.
2. E_MLK_160, E_MLK_161 and E_MLK_162 have neither analysis.baf nor a peak list. Their rows were removed, although
   the paper identifies the specimens and summary.txt shows the authors searched them.
3. 11 runs have no sample identity: E_CHA_140, E_CHA_141, E_CHA_142, E_CHA_143, E_GK_163, E_KT_164, E_KUM_84,
   E_KUM_88, E_KUM_89, Coll_CHA_140_b, Coll_CHA_141_b. None is in the paper's Table 1.
   For E_KUM_84/88/89: they have analysis.baf and summary.txt searches them as KUM_84/88/89, and the KUM prefix
   suggests Kumali. That does not give an organism: evidence.txt holds no non-contaminant peptide for KUM_84/88 and
   only contaminant rows for KUM_89, there is no morphological identification, and the paper's statement that the
   specimens are caprine or bovid covers the specimens it lists. They are therefore omitted.

The modern reference archive appears to hold mzXML peak lists only (listing incomplete), so those reference
specimens cannot be annotated as raw runs.

## What would unblock
- Deposit of the complete .d folders with analysis.baf for the specimen runs, and any spectra for MLK_160-162.
- The authors' (or supplementary table S1/S2's) identity of the CHA, GK, KT and KUM_84/88/89 runs.
- Supplementary table S2 would also allow a specific organism part (bone or tooth) per specimen.
- Vendor raw files for the modern reference specimens.

## Partial files
PXD045452.sdrf.tsv (87 rows), evidence manifest, provenance record, report, validation output.

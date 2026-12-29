# PXD000963 annotation blocked

PXD000963 (FFPE prostate cancer biopsy proteins predicting metastatic risk; Dunne et al., Clin Proteomics 2015, PMID 26388710, PMC4574128, DOI 10.1186/s12014-015-9096-3; the paper's abstract cites PXD000963) is a label-free LC-MALDI-TOF/TOF (4800 Proteomics Analyzer per PX record; paper says ABSCIEX 5800) plus 1D/2D gel-slice study of Wellington TROG 96.01 biopsies. The PX record lists only four raw ZIP bundles (`20100713_`, `20100714_`, `20100721_`, `20100722_MOBBCellLysate_LCMALDI.zip`, and `20100816MOBBSliceandDice.zip`) and about 150 PRIDE-converted outputs (`F001799`-`F001955` `.dat-pride.xml.gz`, `.mgf.gz`, `.mztab.gz`).

The run to sample key is not available:
- **Raw bundles:** their member files could not be listed (the PRIDE FTP directory timed out three times in the cloud browser; the zips are not opened). Names carry only acquisition dates and "MOBB" (an apparent lab label), not a sample, patient, tumour/control or replicate.
- **Paper:** Methods describe tumour/control regions from 16 men, LC-MALDI "in triplicate" and gel lanes sliced into 30-35 pieces, but no statement of which spots, plates or F-files belong to which patient, region or gel slice. The patient summary is in Additional file 8, and no per-run table is in the main text.
- **PX record:** no sample metadata. The record also carries a stray `datasetHistory` for PXD009253 (an unrelated anemone study), so its history fields are not trusted.
- **Deposit shape:** the submission is MALDI plate data converted to PRIDE XML, so there are no vendor RAW run files in the usual one file = one injection sense; "run" boundaries are unclear (spots versus plates versus F-files).

A defensible SDRF cannot assign a source sample to any run without guessing.

**Evidence checked:** ProteomeCentral PROXI full record for PXD000963; Europe PMC search for PMID 26388710; PMC4574128 full-text Methods (via fetch summary); PRIDE FTP listing (unreachable).

**To unblock:** the zip member listings plus a submitter key mapping each plate/spot set or F-file to patient, tumour vs control region and LC-MALDI vs gel slice (e.g. Additional file 8 or from the authors, Danyl McLauchlan / Bill Jordan, Victoria University of Wellington).

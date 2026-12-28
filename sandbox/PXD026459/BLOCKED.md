# PXD026459: BLOCKED (metadata-missing)

Reason: comment[scan pattern] is required by ms-imaging v1.0.0, permits no "not available", and no source read states it. In addition, sdrf-tools build refuses several patient samples sharing one label-free imaging file (each TMA acquisition holds many cores).
Unblock: submitter states the raster scan pattern; curators decide how to represent several cores per imaging file (builder support, or one row per core region written by a supported route).

Checked: PRIDE record and file list; publication full text (PMC9016955; no supplementary-material element in the XML, and the Europe PMC supplementaryFiles download did not complete); the linked GitHub README (links to Galaxy histories and workflows only; the Galaxy histories were not opened); deposited annotation tables, search_file.txt ("MS1 imaging only"), .hdr and .t2m files, and the start of both imzML headers.

What is established (kept in PXD026459.samples.tsv, a draft sample map and not an SDRF):
- 42 patients (20 on TMA1, 22 on TMA2), 55 patient-by-region entries, from TMA1_annotations.txt and TMA2_annotations.txt.
- Excluding the 2 PUNLMP and 1 carcinoma in situ patients, the counts equal Table 1 of the publication: 39 patients, 29 tumor and 23 stroma regions.

Notes for a later round:
- Pixel size: paper and PRIDE protocol give 150 um; both imzML headers give 100 um (the files were exported with MALDIquantForeign, so this may be an export default; not verified).
- m/z range: the protocol gives 800-2300; the TMA1 imzML reaches 2509.06 and TMA2 2308.46.
- Data files: the deposit holds Analyze7.5 (.img/.hdr/.t2m) and imzML/.ibd versions; the draft uses the imzML names.
- Age and sex are given only as cohort averages or not at all per patient.

# PXD011182: BLOCKED

Reason: No source that could be read states which pre-fractionation or sample each deposited run series holds. The series can only be told apart by file-name tokens (HCW, wce, ups, beads_A_elute, beads_L_elute, beads_flowthrou, beadsR, beadB, beadC, beadN, BNF, CRF). The paper describes whole lysate (120 IEX fractions) and bead eluates and flow-throughs (60 fractions each; beads PRO-A, -B, -C, -L, -N, -R), but does not link these to file names, does not define BNF, CRF, HCW or ups, and does not say which series repeat the same experiment.

Unblock: A table from the submitter giving, for each of the 16 co-fractionation experiments, its file-name series, sample (whole lysate, bead eluate or flow-through, bead type), and biological replicate. The supplementary files of doi:10.1038/s41592-019-0461-4 should also be checked, as they could not be downloaded here.

## Checked
- PRIDE record and file list: 1160 mzXML runs, 3480 search outputs, 1 FASTA; no design or sample sheet.
- Paper full text (PMC7995176, author manuscript, via NCBI efetch): Methods, legends, data availability.
- Supplementary files: not read. Europe PMC supplementaryFiles refused (not open access), the PMC file links returned a reCAPTCHA challenge page, the publisher links returned HTTP 503.
- GitHub BaderLab/EPIC (master): the WormMap elution profile header lists run names by series without describing them; the test_data profiles (beadsA, BeadsB, BeadsBNF, beadsALF) have only Fraction1..N columns; README and manual do not describe the worm experiments.
- figshare article search: no result.
- mzXML headers: not read (connection reset).

## Other points for a later attempt
- Instrument conflict: PRIDE says LTQ Orbitrap Elite, the paper Methods say LTQ Orbitrap Velos for the fraction runs.
- The paper states 1,380 IEX fractions; 1160 runs are deposited, and the submission type is PARTIAL.
- Organism is stated for the whole fractionation set: Caenorhabditis elegans, mixed stage cultures.

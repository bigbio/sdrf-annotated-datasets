# PXD027043 - BLOCKED

Dataset: HDX-MS of the GPCR ACKR1 (apo, +HlgA, +HlgB) on a Synapt G2-Si; paper PMID 34663701 (PNAS 2021).

## Reason
The sample design and the run-to-sample map cannot be established from public sources, and the data type does not fit the ms-proteomics SDRF.

1. **Run-to-sample map not fully establishable.** The deposit holds three zip archives of raw files (WT_ACKR1_HlgAB_1, WT_ACKR1_HlgAB_2, deglyco_ACKR1_HlgAB_1). The paper says there were three biological preparations: two with WT ACKR1 and one with the non-glycosylated N16,27,33Q mutant. It also describes PNGase F-deglycosylated receptor. The archive name "deglyco" is not tied to either by any source, so which archive is the mutant, and which is a PNGase F-treated receptor, is unknown. The paper never says that archive WT_ACKR1_HlgAB_2 or WT_ACKR1_HlgAB_1 is a given preparation, beyond the folder name. The expression host (Sf9 or HEK293 GnTI-) of each preparation is also not stated for the HDX runs.
2. **No sample table obtained.** The summary table (Dataset S1) and the SI Appendix are not in Europe PMC (article not open access) and PNAS returned 403. The HAL author manuscript has no supplement. No deposited design or sample sheet exists; the only other deposit is Ion_Output.7z (PLGS output for the 0 s undeuterated runs).
3. **Replicate structure.** File suffixes _01/_02/_03 are triplicate deuteration measurements of one preparation, not biological replicates. The paper states n=3 replicates per preparation, so the biological design rests on the archive-to-preparation map in point 1. Some timepoints are missing or have fewer files (for example 200602_ACKR1_1800sec has only _01, 200604_ACKR1_1800sec has only _01-_02, and 200805_TM_ACKR1_HlgB_1800sec exists in the deglyco archive under a different date). The mapping of these to conditions would be inferred from file names only.
4. **Data type.** HDX-MS with deuteration timepoints as the key variable and no database search is not a standard identification/quantification proteomics experiment. No template column set (labeling, modification parameters, search tolerances) is established, and the raw files are zipped inside three archives rather than listed individually in PRIDE.

## Sources checked
PRIDE project record and file list (API v3); Europe PMC record (not OA, no supplement, full text 500/not open access); PMC HTML full text (PMC8545443); HAL author manuscript hal-03426718; PNAS supplement URL (403); Ion_Output.7z file listing; remote zip central-directory listings of all three archives (143+ raw files, file names and sizes); raw _HEADER.TXT/_extern.inf for two raw files (Synapt G2-Si, MSe method, ES+); existing datasets/ and sandbox/ in this repository (no PXD027043, no duplicate). `sdrf-tools fetch` failed (Europe PMC 500), so evidence/ was not written.

## What would unblock it
- Dataset S1 (HDX summary table) or the SI Appendix, stating which preparation (WT 1, WT 2, N16,27,33Q mutant, PNGase F treated) corresponds to which deposited archive and expression host.
- A decision from the maintainers on whether HDX-MS data should be represented with the ms-proteomics template (and how deuteration timepoint is to be encoded).

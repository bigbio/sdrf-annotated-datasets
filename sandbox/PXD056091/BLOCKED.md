# PXD056091: blocked, no SDRF written

Reason: spec-limitation. The deposit is a method study of the new cross-linker DiSPASO (file names and search settings call it BOBR / BOBR915). The crosslinking template requires comment[cross-linker] with NT and an AC from XLMOD, CHEBI or UNIMOD, and no term for DiSPASO was found. Reserved words are not allowed in this column. A parent or look-alike accession (for example alkyne-A-DSBSO, a different molecule) would be wrong.

Unblock: a curator obtains an XLMOD term for DiSPASO (C24H24N2O10S2 as the NHS-ester reagent; cross-linked residue mass 334.0333 Da, Supplementary Table S2), or decides on an accepted local identifier.

## What was checked (2026-12-28)

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD056091
  116 Thermo raw files and one Bruker archive (81326000001.d.zip), probably compound characterisation (not opened).
- Paper and supplement: https://europepmc.org/articles/PMC12185727 (doi:10.1038/s42004-025-01568-1).
- XLMOD 1.5.4 (https://github.com/HUPO-PSI/xlmod-CV): no name match for DiSPASO or BOBR, and no entry with monoisotopic mass 334.0x or 351.0x.
- OLS: no match for DiSPASO in XLMOD or CHEBI.
- Template crosslinking 1.0.0: comment[cross-linker] is required, with reserved words not allowed.

## Scope of the block

Only the six 20240411 files named Cas9_QC_DSBSO (200 ng and 500 ng, TechRep1-3) are named for another cross-linker. The paper calls it Azide-DSBSO; XLMOD:02222 (azide-A-DSBSO) exists. The other 110 raw files belong to the DiSPASO study. A DSBSO-only SDRF would cover a comparison control and not the dataset, so it was not built.

## Notes for the next annotator (not yet reconciled per file)

- Experiment groups can be read from the file names together with the paper: purified Cas9-Halo (click, bead and concentration titrations), Cas9 spiked into HeLa digest, a synthetic peptide (Ac-WGGGGRKSSAAR), E. coli ribosomes with and without HEK 293 background, and in-cell cross-linked HEK 293 / HeLa.
- The paper describes the replicate injections in its quantitative figures as technical replicates.
- DiSPASO_Paper_all_files_CSM_validated_26012024.csv (deposited) lists experiment, replica, instrument and date for many runs.
- Per-run .msf / .pdResult files hold the search settings in the Workflows.WorkflowXML table. They differ between experiments (click-product modifications), so read them per run.
- Some file-name points still need checking, for example the meaning of pico_250uM to pico_5mM and of FT_TiO2.

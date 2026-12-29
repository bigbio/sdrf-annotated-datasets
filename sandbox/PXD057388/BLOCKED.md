# PXD057388 - BLOCKED (deposited raw archives are truncated)

## What is established
- HDX-MS study comparing EcoCRM (CRM197, G52E diphtheria toxin mutant, recombinant in E. coli), EcoCRM(-Met) and wild-type diphtheria toxin (DT, Sigma-Aldrich according to FileDescription.xlsx). Waters SYNAPT G2-Si, immobilized pepsin. PMID 40169064, doi 10.1016/j.ijpharm.2025.125535.
- The sample-to-run map exists: FileDescription.xlsx lists 77 runs (6 MSE peptide-mapping runs, 34 runs for EcoCRM vs DT, 37 runs for EcoCRM vs EcoCRM(-Met)) with protein, labelling time and assay number. See run-map.tsv.
- The raw data are deposited only as three zip archives (2218938368, 2024601600 and 2160039936 bytes). The server sizes equal the sizes in the PRIDE file list.
- None of the three has a zip end-of-central-directory record in its last 64 KiB. Walking the local file headers from the start of each archive shows that the last member declares more compressed data than the file holds.
- Of the 77 listed runs, 7 are complete in the archives, 3 are cut off part way and 67 are absent.
  - PepMap_DIA_rawdata.zip: 3 complete (EcoCRM PepMap High, Low, Med), DT PepMap High cut off, DT PepMap Low and Med absent.
  - EcoCRM_DTwildtype_rawdata.zip: 2 complete (DT_10MIN_01, DT_10SEC_01), DT_1MIN_01 cut off.
  - EcoCRM_EcoCRM-MinusMet_rawdata.zip: 2 complete (EcoCRM_10SEC_01, EcoCRM_CTL_01), GorMET_10SEC_01 cut off.
- The deposited PLGS peptide lists and DynamX cluster exports are intact CSV files, but they are results, not raw data.

Reason: most of the raw runs that an SDRF would have to reference are not in the deposit. An SDRF of all runs would name files that do not exist, and one restricted to the 7 complete runs would misrepresent the design. One row per zip archive cannot work because each archive mixes several samples.

Unblock: the submitter (or PRIDE) re-uploads the three raw archives complete (for example one zip per .raw folder). The run map is then ready for annotation.

## Notes for the later annotation
- FileDescription.xlsx states labelling at 20 degrees C for the EcoCRM vs EcoCRM(-Met) set; the PRIDE protocol states 23 degrees C.
- NaCl differs between the two comparisons (150 mM and 20 mM). The PRIDE protocol assigns 150 mM to EcoCRM vs EcoCRM(-Met) and 20 mM to EcoCRM vs DT.
- The DynamX export has no rows for 20240321_S_SBr_EcoCRM_1MIN_03, which FileDescription.xlsx lists.
- Modifications in the PLGS peptide lists: Oxidation (M) only.
- The publisher full text was not retrieved (it is not in Europe PMC).

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD057388
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/04/PXD057388/
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/04/PXD057388/FileDescription.xlsx
- https://doi.org/10.1016/j.ijpharm.2025.125535

# PXD079663: Proteomic profiling of drug and nutrient transporter expression by small intestinal region in neonates, pediatrics, and adults

Reason: Missing required wet-lab cleavage agent / protease evidence for 20250731_HLM141_interbatch.raw (unrelated human liver microsome inter-batch LC-MS control). No public primary source names the protease used to digest HLM141 (MucosaExperiment_runtable.xlsx lists it under batch column header 'Sample (SP3 16h 37C)' alongside solvent blanks and yeast enolase; Panorama Public identifies it only as an unrelated human liver microsome LC-MS control; manuscript and Supplemental Methods omit HLM141). Database-search enzyme specificity (-enzyme=Trypsin in quantsamplelibrary.elib) cannot establish wet digestion, and ms-proteomics@2.0.0 requires comment[cleavage agent details] with allow_not_available=false while not applicable is scientifically false for a bottom-up peptide digest. All other review findings (chromatography duration removed, 4 Skyline-only modification parameters set to not available, MS1 resolution 60000 verified and GPF MS2 Astral override documented, Panorama triplicate vs paper duplicate conflict recorded) are resolved in the draft tables and SDRF; candidate for sandbox/ pending author confirmation (Sam Arnold / Vicky Sun, University of Washington) tying HLM141 to its wet-lab protease.

Unblock: Confirm the wet-lab digestion enzyme used for 20250731_HLM141_interbatch.raw.

## Checked

- `https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD079663`
- `https://panoramaweb.org/uwtec_gi_mucosa_transporters.url`
- `https://panoramaweb.org/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/Process%20Controls/project-begin.view`
- `https://panoramaweb.org/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/Matched%20Matrix%20Calibration%20Curve/project-begin.view`
- `https://doi.org/10.1016/j.dmd.2026.100398`
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC13792198/`
- `https://panoramaweb.org/_webdav/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/%40files/MucosaExperiment_runtable.xlsx`
- `https://panoramaweb.org/_webdav/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/Process%20Controls/%40files/RawFiles/Level%200/raw/20250731_HLM141_interbatch.raw`
- `https://panoramaweb.org/_webdav/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/Process%20Controls/%40files/RawFiles/Level%200/mzML/20250731_HLM141_interbatch.mzML`
- `https://panoramaweb.org/_webdav/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/%40files/RawFiles/EncyclopeDIA%20libraries/quantsamplelibrary.elib`
- `https://panoramaweb.org/_webdav/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20drug%20and%20nutrient%20transporter%20expression%20by%20small%20intestinal%20region%20in%20neonates%2C%20pediatrics%2C%20and%20adults/Process%20Controls/%40files/ExperimentControls_filtered_2026-06-10_15-03-13/ExperimentControls_filtered.skyl`
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC13683814/`
- `https://panoramaweb.org/Panorama%20Public/2026/UW%20Arnold%20Lab%20-%20Proteomic%20profiling%20of%20xenobiotic%20and%20nutrient%20transporters%20in%20human%20placenta%20from%20different%20gestational%20ages/project-begin.view`

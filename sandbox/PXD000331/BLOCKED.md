# PXD000331

Reason: the source material of the Drosophila melanogaster sample (3 of 11 runs) is not stated in any readable public source, so characteristics[organism part] cannot be curated.
Unblock: get the methods of https://doi.org/10.1002/pmic.201300135 (closed access) or ask the submitters; then fill organism part and cell type for the Drosophila rows and confirm spiked amounts.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD000331 (protocols "Not available")
- Design sheet (run to sample map, complete): https://ftp.pride.ebi.ac.uk/pride/data/archive/2013/11/PXD000331/UPS2_raw_data_description.xlsx
- protXML search outputs and calculatePQIs.R in the same directory
- Raw-file method headers of all 11 runs
- Europe PMC (abstract only), Unpaywall and OpenAlex (no open copy), publisher page (HTTP 403), web search

The partial SDRF has the complete file mapping and passes parse_sdrf; sdrf-tools rules blocks rows 9-11 (organism part).

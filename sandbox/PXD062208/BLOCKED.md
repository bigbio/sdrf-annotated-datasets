# PXD062208 - BLOCKED (organism not established for several samples; mixture run has several organisms)

## Established
- PRIDE record: purified peptides and proteins analysed on a Waters Synapt XS (ESI, positive mode), by native ion mobility MS and by a column-free Taylor dispersion method (HYDRAULIC-MS). No digestion, no database search.
- Publication: DOI 10.1039/D5AN00344J, PMID 40421519 (Analyst 2025).
- Deposit: IM-MS.zip, HYDRAULIC-MS.zip and excel.xlsx (the spreadsheet has no cell content).
- The zip central directories list 13 Waters run folders (7 in IM-MS.zip, 6 in HYDRAULIC-MS.zip). Their names give the analyte; see PXD062208.runs.tsv (headers read by HTTP range requests).
- The run-to-analyte map is therefore available. The block is about sample metadata.

## Why no SDRF was built
characteristics[organism] is required, takes one value and does not permit "not available".
- The record lists Homo sapiens, Bos taurus and Saccharomyces cerevisiae for the project as a whole, and says the reagents came from Merck (FKBP12 was a gift). It does not say which protein is from which species.
- Ubiquitin, carbonic anhydrase (CAh), angiotensin II and glutathione have no stated source species in what was read. Assigning one would be an inference.
- The FKBP12_CAh_BSA_Enolase run is a four-protein mixture that cannot take a single organism value.
- Concanavalin A and BSA are identified by their names (jack bean, bovine); enolase, beta-lactoglobulin and FKBP12 are only probable from the project organism list or general knowledge.

## Other points for a curator
- IM_FKBP12 has the acquired name 28082024_FKBP12_RM_FRB_HPROTAC_IM_3, which may indicate added ligand and FRB partner. The record does not say.
- The runs are folders inside two zip archives, so comment[data file] would name an archive member.
- Run name suffixes (ConA_1, ConA_2, ConA_3) do not establish replicates; the headers show different dates, and ConA_3 is named 50uM against 20uM for the other two.

## Not read
- Full text: not open access (Europe PMC, OpenAlex); the publisher page answered HTTP 403.
- Supplementary PDF: https://www.rsc.org/suppdata/d5/an/d5an00344j/d5an00344j1.pdf answered HTTP 404.

Reason: the source species of several analytes is not stated in any source that could be read, and the mixture run cannot be expressed with one organism value.
Unblock: the submitter or a curator with the article and its supplement supplies the source species (or catalogue numbers) of each protein and peptide; a curator decides how to encode the four-protein mixture and the archive-member data files.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD062208
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/07/PXD062208/
- https://doi.org/10.1039/D5AN00344J

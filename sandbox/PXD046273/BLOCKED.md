# PXD046273 - blocked

**Reason:** No source that could be read states which TMTpro channel holds which sample. The deposit is one TMT multiplex in 24 fractions (esf_6169.raw to esf_6192.raw) plus one Proteome Discoverer pepXML. The record and the paper describe two G401 dTAG-DCAF5 clones, DMSO or 50 nM dTAG-V-1, 4 or 24 h, biological duplicate, but give no channel assignment.

**Unblock:** The submitters provide a table of channel to sample (clone, treatment, time, replicate) for the 16-plex, including any unused channels. Supplementary Table 6 or the Supplementary Information of the paper may help if a person can supply them; whether they name channels is not known.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD046273 (and /files/all). 24 raw files and one pepXML; no sample sheet or design file.
- Deposited search output: https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/01/PXD046273/wp-esf_317_f24_20220217.pep.xml (streamed once, searched for sample and channel names). It names the quantification method "TMT 16 plex_CPD_UH290430"; no channel-to-sample assignment was found.
- Paper (author manuscript, PMC11184678, text from https://pmc-oa-opendata.s3.amazonaws.com/PMC11184678.319/PMC11184678.319.txt; doi:10.1038/s41586-024-07250-1): Methods, figure legends and Data Availability. Data Availability assigns Supplementary Table 6 to PXD046273. No channel map.
- figshare article search for "DCAF5 SMARCB1": no results.

## Not read
- Publisher supplementary files (static-content.springer.com, MOESM files): HTTP 503.
- PMC copy of the Supplementary Information: the server returned a "Preparing to download" page instead of the PDF.
- Europe PMC fullTextXML and supplementaryFiles for PMC11184678: HTTP 500.
- Code repository cited by the paper (https://github.com/jamyers2358/SWISNF.DCAF5.Dependency): not read, access was not permitted in this run.
- The `sdrf-tools channel-evidence` gatherer was not run, so that it would not fetch the sources above by another route.

## Findings for a later annotation
- Organism Homo sapiens; cell line G401 (rhabdoid tumor); Orbitrap Fusion Lumos; SPS-MS3; Proteome Discoverer 2.5; LysC then trypsin; 24 fractions from high-pH reversed phase.
- Search summary in the pepXML: static TMTpro (+304.207) on K and peptide N-terminus, static carbamidomethyl C; variable Oxidation M, Deamidated N/Q, Phospho S/T/Y, and protein N-terminal Acetyl, Met-loss, Met-loss+Acetyl; 2 missed cleavages; fragment 0.6 Da.
- Disagreements: the PRIDE protocol lists only oxidation as variable and calls the label mass 304.2071 (PRIDE PTM field says TMT6plex); the pepXML lists more variable modifications. Precursor tolerance is 20 ppm in one block of the pepXML summary and 10 ppm in the Sequest HT block. Methods give 4 and 24 h; the Fig. 3c legend reports the 24 h comparison only.

# PXD074606: blocked

Reason: no-channel-map. The deposit is one TMT 11plex set (24 raw fractions, esf2_00870 to esf2_00893), but no public source read here says which sample or treatment is in which reporter channel, or how many replicates each condition has.
Unblock: the submitter provides the 11-channel table (channel, cell line, compound, dose, time, replicate) for experiment wp-esf_256, and confirms the cell line. The supporting-information methods of doi:10.1021/acschembio.6c00345 could not be read and may also hold part of this.

## What was checked
- PRIDE record and file list of PXD074606: 24 raw files and one pepXML; no sample sheet or design file.
- pepXML (first about 400 kB and last about 320 kB, by HTTP range): Proteome Discoverer 2.4 workflow with quantification method "TMT 11plex_UK291564"; no study factors or sample names seen.
- First 3 MB of esf2_00870.raw: sample ID "wp-esf_256"; no channel or condition names seen.
- Article text (PMID 42677456, PMC13813067, NCBI efetch): reports global proteomics of EW8 cells treated with 1 uM XY-09-36 for 6 h and of Kelly cells for 5 h; it gives no channel map and does not say which of the two PRIDE accessions holds which experiment.
- Sibling accession PXD074370: diaPASEF timsTOF runs, a different acquisition design; its record gives no information on the TMT channels.
- Supplement (Supplementary_Figures_and_Methods.docx, Supplementary_Tables_S1-S5.xlsx): not read. Europe PMC supplementaryFiles answered that the article is not open access; the PMC file links returned a browser download-check page; the publisher page returned HTTP 403. No attempt was made to get past these.
- figshare search and Europe PMC preprint search: no hit.
- sdrf-tools channel-evidence, fetch and curated did not run to completion in this environment.

No partial SDRF was written.

## Technical facts for a later annotation
- Homo sapiens; Orbitrap Eclipse; TMT 11plex, SPS-MS3; data-dependent acquisition; LysC then trypsin; 96 high-pH fractions pooled to 24.
- SequestHT node in the pepXML: trypsin (full), 2 missed cleavages, precursor 10 ppm, fragment 0.6 Da; fixed TMT6plex (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), phospho (S,T,Y), protein N-term acetyl, Met-loss, Met-loss+acetyl. The record states 20 ppm precursor and lists only oxidation as variable.

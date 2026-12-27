# PXD066986 — BLOCKED

`PXD066986` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD066986)) is held in `sandbox/PXD066986/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD066986 is a TMT-multiplexed rat jejunum proteomics deposit (Cheng et al., Nat Commun 2026, PMC13249821) with NO recoverable channel-to-sample map. Deposited Proteome Discoverer search outputs show two TMT sets, each fractionated over 10 raw files: run1.zip (files HFX3_FFRA19H100089..098-1A.raw) uses channels 126, 127N, 127C, 128N, 128C, 129C, 130N, 130C, 131 (9 channels); run2.zip (files HFX3_FFRA19H100099..108-1A.raw) uses channels 126, 127N, 127C, 130C, 131 (5 channels). The only per-channel labels in those outputs are the Proteome Discoverer defaults ('126, Control' and 'Sample' for every other channel), which is the generic default and not a sample map. The paper states only aggregate design: 12 rat jejunal segments, control n=4 and afatinib n=8 (early-stage / 3 days n=3, mid-stage / 6 days n=5), plus 'a common reference was created by pooling an equal quantity of each sample'. It never says which channel of which set holds which animal, which channel is the pooled reference, or how the 12 samples split between the two sets. 14 channels are occupied against 12 samples; the likely explanation (channel 126 = pooled reference in each set) is an inference, not a documented fact, and even then the control / early / mid assignment of the remaining 12 channels is unknown. Inventing a channel identity would be fabrication. The PRIDE/ProteomeXchange record is also unreliable for this deposit: the species field says Mus musculus although the proteomics samples are Rattus norvegicus (the deposited FASTA is rattus_norvegicus_uniprot_2019.01.18.fasta), and the record gives no labelling information (the prefill default 'label free' is contradicted by the TMT channels in the search output). The one other deposit cited in Data Availability, NCBI BioProject PRJNA1427952, contains two mouse Visium HD spatial-transcriptomics libraries (SRR37357096/97) and nothing from the proteomics experiment. Other facts that were verified but cannot unblock the map: instrument Q Exactive HF-X Orbitrap (InputFiles.txt of both searches; the paper also mentions an Orbitrap Exploris 480 for some work), HCD fragmentation, TMT6plex (UNIMOD:737) N-term/Lys fixed plus carbamidomethyl-Cys in the PD output, acquisition dates 2019-11-25 to 2019-11-28.

## Public Sources Checked

- PRIDE/ProteomeXchange record and PX XML for PXD066986 (https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD066986&outputMode=XML) - no sample sheet, no labels, species/instrument dropdowns only
- iProX project page and file list IPX0012903000 / IPX0012903001 (http://download.iprox.org/IPX0012903000/IPX0012903001/) - 20 raw files, rattus_norvegicus_uniprot_2019.01.18.fasta, run1.zip, run2.zip; no sample sheet or design file
- run1.zip and run2.zip Proteome Discoverer exports (InputFiles, Proteins, PeptideGroups, PSMs, MSMSSpectrumInfo, match_result_readme) - channel headers only carry the PD default Control/Sample designation
- Europe PMC full text PMC13249821 (https://doi.org/10.1038/s41467-026-71739-8) - Methods, Results, Data availability
- Supplementary Information PDF (MOESM1), Reporting Summary (MOESM2), Peer Review File (MOESM3) - no per-channel table; reviewer exchange only restates the 12-sample design
- Source Data workbook (MOESM4, 18 sheets, Figures 1-9 and S1-S9) - no proteomics / TMT sheet
- Europe PMC supplementaryFiles endpoint and the PMC open-access bucket (pmc-oa-opendata) - all supplementary files retrieved and inspected
- Main-text Figures 1 and 3 (rat model design and omics summary) - no channel labels
- NCBI BioProject PRJNA1427952 / SRA (E-utilities) and ENA portal - Visium HD mouse spatial transcriptomics only
- sdrf-tools channel-evidence and sdrf-tools iprox-files - channel-evidence cannot query PRIDE for an iProX-hosted dataset; iprox-files only returns the same 20 raw files

## Files

- `sandbox/PXD066986/BLOCKED.md` — this note
- No SDRF was built (see reason above).

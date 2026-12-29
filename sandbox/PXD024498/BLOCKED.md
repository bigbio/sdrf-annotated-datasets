# PXD024498 - blocked

Reason: no-channel-map. The data are iTRAQ 8-plex, and no public source states which reporter channel holds which sample (sucrose vs mannitol culture, or any replicate).
Unblock: the submitters or corresponding author provide the channel-to-sample table for the 8-plex (channels 113-119 and 121), saying which culture and biological replicate each channel holds and whether any channel is empty.

## Established
- Organism: Bacillus amyloliquefaciens X030; whole-cell protein at 20 h (paper methods). Two media compared, sucrose-added (SG) and control (CG) (paper, Table S2).
- Quantification: iTRAQ 8plex, peptide labelled (ProteinPilot 5.0.1 search summary in Run_1__FDR.xlsx; reporter ions in the Run_1.mgf head). The search quantifies all eight channels.
- Instrument: TripleTOF 5600+ (acquisition metadata in 1.wiff; search setting "TripleTOF 5600").
- Search: trypsin; cysteine alkylation set to iodoacetic acid; FASTA "uniprot-taxonom_Bacillus-filtered-reviewed:yes".
- Deposit: 18 numbered .wiff runs and 3 blank runs, each with a .wiff.scan file.

## Disagreements between sources
- PRIDE record and protocol give Orbitrap Fusion with EASY-nanoLC; 1.wiff records TripleTOF 5600+ with ekspert nanoLC 400. Only 1.wiff was opened.
- The paper and PRIDE protocol say iodoacetamide; the search summary says iodoacetic acid.
- The protocol describes 12 combined fractions; the deposit has 18 numbered runs.
- The search lists 21 input files, including 8-2-60min.wiff, 10-1.wiff and 18-blank.wiff; the deposit instead has blank1, blank2 and blank3_ and no file of the first two names.

## Why the map cannot be derived
- Figure S2 shows SDS-PAGE lanes 1-2 as CG and 3-5 as SG. This is a gel, not a channel assignment, and it covers five lanes against eight channels.
- Table S2 gives SG:CG ratios only; no channels are named. Matching ratios to reporter pairs would be an inference and would not identify all channels or replicates.

## Sources tried
PRIDE record and file list; paper full text (PMC8821659); Europe PMC supplementary files (DataSheet_1.pdf, Figure 3); Run_1__FDR.xlsx (parameters, input files, ratio columns); head of Run_1.mgf; 1.wiff metadata strings. `sdrf-tools channel-evidence` was tried twice and failed both times with an EBI read timeout.

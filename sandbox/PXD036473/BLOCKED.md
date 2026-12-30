# PXD036473 - blocked

**Reason:** No public source assigns the TMT 6-plex channels (126-131) to samples. The deposit holds one set of 48 fraction raw files (20201107-coreservice-2D-TMT-s1 to s48) and one Proteome Discoverer 1.4 result file. The PRIDE record names the constructs (WT and R294D CTPS1-APEX2 in HEp-2 "under different condition") but gives neither the conditions nor a channel map.

**Unblock:** A table giving, for each of the six reporters, the construct (WT, R294D or other control), the culture condition and the biological replicate. The submitters can provide it; the full text or supplement of the preprint may also state it.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD036473 . No publication listed and no sample table, design file or parameter file deposited.
- Deposited 20201107-coreservice-2D-TMT-1.msf, read in part (schema, processing node parameters, input file list): https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/11/PXD036473/20201107-coreservice-2D-TMT-1.msf . The quantification method is "TMTe 6plex (Custom)" with channels named only 126-131 and ratios to 126.
- Preprint by the same group, doi:10.64898/2026.02.10.704981 (HSPB8 and CTP synthase filaments; its abstract mentions APEX2 proximity labelling). Only the abstract and metadata were read. bioRxiv answered HTTP 429 for the full text on 2026-12-29 and Europe PMC does not hold it. It is not confirmed that it reports this run or a channel map.
- Europe PMC search for the accession (no hit) and one web search (no channel assignment found).

## Search settings recorded in the .msf, for a later annotation

- Trypsin, 2 missed cleavages; precursor tolerance 10 ppm; fragment tolerance 0.05 Da; SwissProt, Homo sapiens.
- Fixed: Methylthio (C). Variable: Acetyl (protein N-term), Gln->pyro-Glu (N-term Q), Oxidation (M), TMT6plex (K), TMT6plex (N-term).
- MS2 HCD, FTMS. PRIDE lists the instrument as LTQ Orbitrap Elite (raw headers not checked).
- PRIDE's experiment type "Top-down proteomics" conflicts with the trypsin-based search.

# PXD009668 - BLOCKED (TMT channel map absent; SILAC orientation unconfirmed; label-free subset only drafted)

## Established
Queiroz et al. 2019, Nat Biotechnol (PMID 30607034, doi 10.1038/s41587-018-0001-2). 106 raw files and one Proteome Discoverer 2.1 .msf per analysis.

| group | files | state |
|---|---|---|
| HEK293 OOPS, UV crosslinked (HEK_CL_1-5) | 5 | drafted |
| U2OS oligo(dT) RBP-capture, CL and NC (Oligo_*) | 6 | drafted |
| U2OS subcellular fractions (Cytoplasm, HeavyMembranes, LightMembranes) | 15 | drafted |
| MCF10A OOPS, UV crosslinked | 5 | drafted |
| E. coli OOPS, UV crosslinked | 5 | drafted |
| SILAC: U2OS washes 16, U2OS and HEK293 UV dose 16, U2OS and HEK293 RNase 16 | 48 | not drafted |
| TMT: nocodazole arrest (10-plex) 8, thymidine-nocodazole (11-plex) 8 | 16 | not drafted |
| Crosslink-site assessment (Kit_FT, EtOH_FT) | 6 | not drafted |

Drafts: partial-PXD009668-human-lfq.sdrf.tsv (31 rows) and partial-PXD009668-ecoli-lfq.sdrf.tsv (5 rows). Both pass parse_sdrf with cached ontologies. They have had no independent review and are not finished SDRFs.

- TMT: the .msf study definitions of the four TMT analyses list the channels (126 to 131, or 131C) with generic sample names and no factors. In ThyNoc_RBP the channels 130C, 131N and 131C are typed "Control". No time point or replicate is assigned to a channel in the article text, its main figures, or these files.
- SILAC: Figure 2a draws light = UV crosslinked, heavy = not crosslinked; Figure 2e draws heavy = RNase, light = no RNase. These are schematics. The article states nothing on label swaps between replicates, nor the orientation of the UV-dose runs. The .msf files name samples only Light and Heavy.
- Crosslink-site runs: the cell line is not stated in the sources read, and it is not established whether runs 1-3 are biological replicates.
- The supplementary tables and Supplementary Text could not be downloaded: PMC returned an HTML page instead of each file, Europe PMC supplementaryFiles returned no archive, the publisher page returned HTTP 503. Supplementary table 6 (per-sample parameters) may hold the missing maps.

## Draft checks
- sdrf-tools rules and reconcile raise a label blocker on both drafts, because the PRIDE record states TMT and SILAC. The drafted files were searched without quantification method or label modification (.msf), but the blocker stands.
- reconcile also reports that the PRIDE record does not name trypsin as a digest reagent; the article and the .msf files do.

Reason: no channel-to-sample map for the 16 TMT files and no replicate-level label orientation for the 48 SILAC files, so the dataset cannot be annotated completely.
Unblock: submitter or curator provides the TMT channel table (both plex sets) and the SILAC light/heavy assignment per file, and the cell line and replicate meaning of the Kit_FT and EtOH_FT runs; a readable copy of the supplement may be enough.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD009668
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD009668
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/12/PXD009668/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6591131/

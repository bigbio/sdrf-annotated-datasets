# PXD026905: BLOCKED

Reason: no-channel-map (also no-sample-map): the iTRAQ 4-plex channels cannot be assigned to samples in sets G1, G2 and G3.
Unblock: the submitters supply, for each of G1, G2 and G3, the condition and animal on each of iTRAQ114, 115, 116 and 117.

Checked:
- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD026905): 36 RAW files named set G1-G3, SCX fraction (FT, 100, 250, 500) and replicate a-c. The protocol lists 114-117 against four conditions "with two biological replicates for each one".
- Publication PMC8878313 (doi:10.3390/pathogens11020187), Methods 4.7: two hamsters per group, iTRAQ 4-plex; the channel sentence names only two conditions. G1-G3 are not mentioned.
- Supplement (tables S1A-C, supplementary PDF): three pairwise comparisons with two biological replicates each; no channel or set labels were found in the table titles, headers or figure legends. That G1-G3 correspond to these three comparisons is a hypothesis only.
- Deposited PatternLab peptide index: channel masses 114-117, no sample or file names.
- Raw headers (four files): method and instrument only, no sample description.

The draft PXD026905.sdrf.tsv (144 rows) holds the technical metadata with channel-neutral source names (set and channel). It is not a finished annotation.

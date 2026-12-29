# PXD025642 BLOCKED

Reason: no-channel-map. Three TMT sets (S9380TQ01-03, 9 fractions each, TMT6plex 126-131); no source read states which variety/temperature/replicate is on which channel of which set.
Unblock: submitter supplies the channel-to-sample table (channels 126-131) for each of TQ01, TQ02, TQ03.

## Checked
- PRIDE project record and file list: 27 raw + search01-03.zip; no design or annotation file listed.
- Paper PMC8695758 (full text): MS30 and MS37 at 20/35/43 C, three biological replicates, TMT kit; no channel layout.
- Supplement Data_Sheet_1.xlsx: physiology per replicate; protein values per condition only, averaged over replicates.
- mqpar.xml of all three searches (identical except raw paths): experiment names empty.
- search01 txt/summary.txt, parameters.txt and proteinGroups.txt header: reporter columns 0-5, no sample names.
- `channel-evidence` tool: did not complete (Europe PMC read timeout / time limit); the sources above were read by hand.
- Not read: raw file headers, article figure images, proteinGroups.txt of search02/03.

## Notes for a later annotation (search output disagrees with the paper/PRIDE text)
- FASTA is Medicago_sativa_3879_TX_20190912.fasta, not "human uniprot".
- Variable modifications searched: Acetyl (Protein N-term), Deamidation (NQ), Oxidation (M); fixed Carbamidomethyl (C).
- Max missed cleavages 2 (text says 4); Trypsin/P; MaxQuant 1.5.2.8; fragment tolerance 0.02 Da; main search 4.5 ppm in mqpar (text says 5).
- Fractions 1-9 per set (mqpar).

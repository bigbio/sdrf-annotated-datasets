# PXD064563: BLOCKED

Reason: no TMTpro channel-to-sample map. The 12 raw files are fractions of one 18-plex, and no public source says which channel carries which of the 18 samples.
Unblock: the submitter provides the TMTpro channel of each Table S3 SampleID (WT_3h_1 to dksA_22h_3).

## Known
- Salmonella enterica serovar Typhimurium ATCC 14028s; WT, delta-cyaA and delta-dksA at 3 h and 22 h in triplicate (paper Methods; Table S3, sheet "Mass spec conditions").
- 12 fraction files: F1A, F1B, F3A, F3B, F5A, F5B, F7A, F7B, F9A, F9B, F11A, F11B.
- The F1A raw header says Orbitrap Fusion Lumos; the paper and the PRIDE instrument field say Orbitrap Eclipse.

## Checked for the map, none found
PRIDE record and file list (raw, mzXML, mzIdentML only), article text, supplementary PDF, Table S3, start of one raw header. Table S4 was only previewed and Table S2 holds oligonucleotides.
The row order of Table S3 does not establish channel order. Comparing reporter ions in the mzXML files with the Table S3 abundances was not attempted; it would give an inferred map, not a stated one.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD064563
- https://pmc.ncbi.nlm.nih.gov/articles/PMC13308603/
- https://doi.org/10.1126/sciadv.aed2171

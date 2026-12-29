# PXD056524 - BLOCKED (no TMT channel map)

PXD056524 ("Bile acid profilling in human cells") is a TMT 10plex SPS-MS3 photoaffinity-probe chemoproteomics study of human THP-1 cells, with 12 raw files and one Proteome Discoverer .msf, on an Orbitrap Fusion Lumos. It belongs to the bioRxiv preprint 10.1101/2025.04.16.649255 (PMC12633437), which cites this accession.

Reason: no source read says which probe treatment and biological replicate each TMT reporter carries. The preprint names the treatments (CA2, DCA2, DCA4, excess-DCA competition; biological duplicates) but no channel order. The .msf study definition has only default sample names and no factors. The supplement document has no channel table. Supplementary Data S1 could not be read (not in the PMC copy; bioRxiv answered HTTP 429). Channel identities were not inferred from reporter intensities or order.

Unblock: the submitter states the treatment and replicate of each reporter (126 to 131), or a curator reads Supplementary Data S1 and finds the mapping in its headers.

Checked: PRIDE record and file list; the .msf (study information, study definition, processing parameters, read by HTTP range requests); preprint version 2 full text; its supplement document; Europe PMC searches.

Already established for a later run: files 062024_WL_HH_THP1_7..12 are fractions 1-6 and _1.._6 are fractions 7-12 (.msf); trypsin; TMT6plex on K and peptide N-terminus, carbamidomethyl C fixed, oxidation M variable; 10 ppm / 0.6 Da (main Sequest HT search).

https://www.ebi.ac.uk/pride/archive/projects/PXD056524

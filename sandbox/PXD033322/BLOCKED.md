# PXD033322 BLOCKED

Reason: no-channel-map. One TMTpro 16plex set in nine fractions (SD197TQ_1.raw to SD197TQ_9.raw); no public source assigns the 16 channels to treatments or replicates.

Unblock: the submitter supplies channel -> treatment (and genotype, if any), biological replicate, and any pooled or reference channel.

Checked:
- PRIDE project record and file list (9 raw files and search.zip).
- Paper full text (PMC9213538), main Fig. 6 image and legend.
- Supplementary files MOESM1-MOESM3 (PDF text) and Source Data MOESM4 (xlsx sheet names, labels and Fig6 sheet), from the PMC open-access bucket. Europe PMC supplementaryFiles returned HTTP 500 and the publisher site HTTP 503.
- From search.zip (read by range requests): SD197TQ.pdStudy (no factors; samples named by channel only; fraction numbers 1-9), Proteins.txt headers (channel 126 "Control", others "Sample"), ResultStatistics.txt, MSMSSpectrumInfo.txt (file IDs).
- Not read: SD197TQ.msf and SD197TQ.pdResult (about 3.7 GB each).

Organism: Mus musculus (peritoneal macrophages, plasma membrane fraction).

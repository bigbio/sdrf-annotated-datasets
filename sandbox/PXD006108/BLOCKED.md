# PXD006108 - BLOCKED (no iTRAQ channel-to-sample map)

Reason: no public source states which iTRAQ reporter channel carries which sperm pool, so the channel rows cannot be written without inventing sample identities.

Unblock: the submitter states, for each of the two runs sets, the sample on each reporter channel (A. baerii: 113, 114, 115, 116; A. schrenckii: 117, 118, 119, 121), giving quality group, member individuals and whether two channels of one group are independent pools or repeat labellings, and re-uploads complete raw-file archives.

## Established
- Multiplexed iTRAQ 8-plex reagent, one set of four channels per species. Reporter ions read from the first part of each deposited peak list (not the whole file): A. baerii has 113-116 (each in over 90% of spectra that show at least two reporters); A. schrenckii has 117, 118, 119, 121. This identifies the channels used, not their samples.
- Paper: high and low quality sperm pools compared per species. Table 1 and Fig 6 legend list A. baerii high AB3, AB4, AB7, AB10 and low AB2, AB6, AB8, AB9; A. schrenckii high ASK1, ASK2, ASK6 and low ASK3, ASK4, ASK7.
- The paper, its figures and tables, the PRIDE record, the mzTab metadata and the headers of the PRIDE XML files give no channel assignment. The article has no supplementary data files (the Europe PMC archive holds only figure and table images). No code or data repository is linked. Methods say only that tags "113-121" were added.
- Four channels for two quality groups per species is not explained.

## Further problems
- Both deposited RAW.zip archives are incomplete. The first member of each declares a compressed size (218,730,166 bytes, A. baerii; 240,994,363 bytes, A. schrenckii) larger than the whole archive (120,838,144 and 51,884,856 bytes), and there is no central directory. Only part of one mzML fraction is present in each.
- Species of the second set: the paper says A. schrenckii; PRIDE and its XML/mzTab say A. baerii x A. schrenckii.
- Instrument: the paper says "TOF-5600, Bruker"; the mzML headers name ABI WIFF source files and PRIDE lists TripleTOF 5600+.
- Precursor tolerance: the paper says 0.05 Da; the A. baerii PRIDE XML says 20 ppm.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD006108
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/10/PXD006108/
- https://doi.org/10.1371/journal.pone.0186003 (PMID 29077704, PMC5659609)

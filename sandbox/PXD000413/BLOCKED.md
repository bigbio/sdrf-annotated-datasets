# PXD000413 blocked

Mouse embryonic fibroblast reprogramming to iPSCs, TMT 6-plex, LTQ Orbitrap Velos (Benevento et al., Nat Commun 2014, PMID 25494451, doi:10.1038/ncomms6613).

**Reason:** No source read states which TMT channel holds D16L, D21L and D21-zero in the third mixture (36 of the 148 raw files).

**Unblock:** The submitters or authors give the channel of each Mix3 sample (and what any remaining channel holds), or a supplementary item that states it is read.

## What is established

- The article (Methods) and thesis chapter 4 say Mix3 holds the three low-dox samples (D16L, D21L, D21-zero) and an internal standard. Figure 1 of both shows channel assignments for Mix1 and Mix2 only.

| Channel | Mix1 (files named Mix1) | Mix2 (files named mix2) |
|---|---|---|
| TMT126 | internal standard pool | internal standard pool |
| TMT127 | 2' MEF (day 0) | D16H |
| TMT128 | D2H | D18H |
| TMT129 | D5H | 2' iPSC (labelled D30) |
| TMT130 | D8H | 1' iPSC |
| TMT131 | D11H | Rosa26-rtTA ESC |

- The article says the internal standard pools the Mix1 and Mix2 samples; the thesis says all samples. This also needs settling.
- The Mix3 Proteome Discoverer search (pepXML header and the start of the .msf) names the method "TMT 6plex KC128929 (Custom)" with channels 126-131 and ratios to 126. No sample names were seen in the parts read (first 0.4 MB of the pepXML, first 22 MB of the .msf).

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD000413
- ProteomeXchange record: https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD000413
- Article, accepted PDF: https://dspace.library.uu.nl/handle/1874/304285
- M. Benevento, Utrecht dissertation 2014: https://dspace.library.uu.nl/handle/1874/294765
- Deposited Mix3 search files: https://ftp.pride.ebi.ac.uk/pride/data/archive/2014/11/PXD000413/

## Not read

- Supplementary information of the article (the text cites Supplementary Fig. 1 for the data integration): https://www.nature.com/articles/ncomms6613 returned HTTP 503 on repeated attempts; Europe PMC has no supplementary files for it (HTTP 404).
- Companion article Hussein et al. 2014 in the Utrecht repository (https://dspace.library.uu.nl/handle/1874/304103): the PDF download returned HTTP 401.

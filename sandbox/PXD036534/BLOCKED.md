# PXD036534 annotation blocked

PXD036534 (iTRAQ proteomics of wheat near-isogenic lines for the qDSI.4B.1 drought QTL, Nouraei et al., Plant Genome 2024;17(1):e20343, DOI 10.1002/tpg2.20343, PMID 37199103, PMC12807022) is an iTRAQ 8-plex study. It has 3 sets (`220317_4944-45_iQ1`..`iQ3`) x 12 fractions = 36 RAW files (plus 36 matching `.mgf`, not used, and 3 ProteinPilot `.group` outputs of 654-772 MB). The paper does cite PXD036534 (Methods 2.7).

The channel -> sample map is not available:
- **Paper (PMC12807022 full text):** states only "iTRAQ 8-plex", that 100 ug of each sample was labelled and "samples from the same set were combined", and the design: tolerant (T) and susceptible (S) isolines of NIL pair qDSI.4B.1-8, well-watered vs drought stress (7 days at anthesis), three biological replications, main-stem flag leaf. It gives no 113-121 tag assignment for any set, and does not say how many samples (of 8 channels) each set holds or which set holds which replicate/group. No Methods or table text mentions the tags.
- **PRIDE FTP folder:** only `.raw`, `.mgf`, `.group` and `checksum.txt`; no sample sheet or study-design file.
- **`.group` files:** ProteinPilot results of 654-772 MB each; not read (no byte-range access from this environment). They might hold the tag labels but a channel-to-condition map would still be a guess without sample names.

Not guessed: 3 reps x 4 groups = 12 samples would not fill 3 x 8 = 24 channels, so any T/S x WW/DS layout would be invented.

Search parameters (from paper, not from a deposited file): ProteinPilot 5.0.2 Paragon, trypsin, MMTS cysteine alkylation, iTRAQ 8-plex peptide labelled, UniProt T. aestivum cv. Chinese Spring (UP000019116), 1% FDR.

**Evidence checked:** PRIDE FTP directory listing; Europe PMC fullTextXML of PMC12807022 (Methods 2.1-2.7, figure and table captions, supporting-information section). The PMC web page itself was blocked by a browser check.

**To unblock:** the iTRAQ tag layout per set from the authors (Proteomics International / UWA), or reading the sample/tag labels from the `.group` files.

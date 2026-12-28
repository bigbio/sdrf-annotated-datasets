# PXD014880: blocked

Reason: no-channel-map. The assignment of the iTRAQ 8-plex reporters (113-119, 121) to strain and treatment is not published in any source that was checked.
Unblock: The submitter provides, for each of the three 8-plex sets, which sample (strain, treatment, biological replicate) was labelled with each reporter, including what the channels not described in the article contain.

## What is established
- Organism Saccharomyces cerevisiae. Strains BY4741 (wild type) and an ncl1 deletion strain (article: deletion library in the BY4741 background).
- The article (PMID 31416893, DOI 10.26508/lsa.201900360) states that the 8-plex experiment used wild-type and ncl1-deleted strains treated with cysteine and with leucine plus cysteine for 6 h, in biological triplicate. Its figures and tables also report ratios against an untreated control.
- 23 acquisitions (wiff, wiff.scan and mgf for each, 69 files): 8 salt fractions for the first set (seven R1-iTRQ-YEAST files and iTRQ-YEAST100mM), 7 for the yEASTREP2 set, 8 for the yEASTREP3 set.

## What was checked and does not give the channel map
- PRIDE project record and file list (no search result or sample table deposited).
- Article full text and figure captions; four figure images from the journal site, including Figure S2 (no labelling scheme seen); Supplementary Tables 1-7 (headers and first rows; ratios are given by condition name, not reporter) and Table 8 (metabolomics parameters).
- Peer-review file of the article (searched for iTRAQ, channel and reporter numbers).
- Text strings of two wiff headers (iTRQ-YEAST100mM-10ul, yEASTREP2150mM): sample names give only fraction and replicate.

## Notes for a later annotation
- The wiff headers read name a TripleTOF 6600; the PRIDE record lists TripleTOF 5600 (the article names both).
- The PRIDE record lists an iTRAQ4plex modification and ProteinPilot 5.0; the article states 8-plex for this experiment and ProteinPilot 4.0.
- The PRIDE disease entry (cardiovascular system disease) does not describe the yeast samples.
- Salt steps in the file names (35 to 350 mM, plus 30 and 50 mM "re" files) differ from the steps listed in the article (30 to 250 mM).

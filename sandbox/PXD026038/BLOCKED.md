# PXD026038: blocked

Reason: metadata-missing. `comment[fraction identifier]` is required, and no source that could be read states that the twelve files of each repetition are fractions or how they are numbered. The independent review failed the draft on this point.

Unblock: the article Methods (doi:10.1016/j.jprot.2021.104314, closed access) or the submitters state the fractionation and how the file numbers 01-12 relate to fraction numbers.

## Established
- 108 `.wiff` files: three iTRAQ sets (A, B, C), twelve files per set, three repetitions (-01, -02, -03), from the input file lists of the deposited ProteinPilot `.group` files. No `.group` file lists the set B `-01` files.
- Channels (article Fig. 1, drawn for biological replicate 1): 114 virus-free 3 d, 115 virus-free 5 d, 116 RBSDV 3 d, 117 RBSDV 5 d. Ratio headers in supplementary mmc3 agree.
- Three biological replicates (Fig. 1). The PRIDE text says two repeats with three replicates.
- Searches: MMTS, trypsin, 0.05 Da / 0.1 Da, TripleTOF 5600. The preparation text says iodoacetamide.
- The B-2 and B-3 searches were set to iTRAQ 8plex, the other seven to 4plex. In four 3 MB samples of each file, B-1 (4plex, same input files as B-2) had 623 matches at confidence 0.95 or higher, B-2 had 7 and B-3 had none. This indicates that the 8plex setting does not fit the data.
- Peptide overlap in search A-1 (ten of twelve files) is consistent with fractionation. It does not establish the numbering.

## Sources tried
PRIDE record and file list; article abstract, figures and supplementary mmc1-mmc3; Europe PMC (no open full text); OpenAlex (no open copy); figshare search (nothing); `.group` files; header of XQF-C1-01.wiff (no fraction information found).

A withdrawn draft SDRF exists outside the deliverables. It must not be published.

# PXD041348 - BLOCKED (no TMTpro channel-to-sample map)

## Established
- Publication: PMID 37680342, PMC10482334, DOI 10.3389/fbioe.2023.1230422.
- CHO-K1 GS cells (Cricetulus griseus) producing an IgG, fed-batch bioreactors, L-cysteine (Cys) versus S-sulfocysteine (SSC) feed.
- Proteomics: 42 samples (two conditions, days 3, 5, 7, 10, 12, 14, 17, three replicates), TMTpro 16plex, trypsin, high-pH fractionation, nanoLC, timsTOF Pro, DDA PASEF.
- Supplementary Table S3 names the replicates: Cys = BIO 4, 8, 12; SSC = BIO 3, 7, 11.
- Deposit: ten sets (D3, D5, D7, D10, D12, D14, D17, Set2 Mix1, Mix2, Mix3), each with four fraction peak lists (MGF), one zip of Bruker .d folders and one PEAKS mzIdentML.

## Not established
- Which TMTpro channel holds which condition and replicate, in any set.
- What the Set2 Mix1-3 sets contain. The paper does not describe them.
- What the channels beyond six hold in a day set. In D3 fraction 1, reporter peaks occur at nine positions (126, 127N, 128N, 129N, 130N, 131N, 132N, 133N, 134N), while the paper gives six samples per day. Only this fraction was examined.

## Sources checked
- PRIDE project record and file list: no sample sheet or design file.
- Paper full text: no channel assignment.
- Supplementary Table1.xlsx (S1-S8, text searched) and DataSheet1.docx (figure legends): per-replicate ratios, no channel names.
- mzIdentML: search settings and spectrum files, no sample or channel labels seen in the fields inspected.
- Bruker SampleInfo.xml (one fraction each of Set2 Mix1, Set2 Mix3, D5 and D17): run identifiers only.
- The paper cites no code or data repository other than PRIDE.
- Reconstruction attempt: D3 fraction 1 MGF reporter peaks were compared with the S3 day 3 ratios over all six-of-nine channel assignments. The best correlation was about 0.10 and close to the next ones, and changed with the protein filter. Identified spectra mostly keep only three or four reporter peaks, so this is not evidence for any assignment. Fractions 2-4 and the other sets were not compared.

## Other points for a curator
- Cysteine modification conflict: the paper and PRIDE protocol give iodoacetamide and carbamidomethyl (+57.02 Da). All ten mzIdentML files record a fixed Carboxymethyl (+58.005 Da) on C, with fixed TMTpro on K and the N-terminus.
- D3.zip does not begin with a zip local-header signature (first 64 bytes read on 2026-12-29), and a member read from it failed to decompress. The submitter should check the file.

Reason: the sample in each TMTpro channel is stated nowhere in the public record, so no SDRF row can be assigned without guessing.
Unblock: the submitter provides, for each of the ten sets, a table of channel (all used channels) to condition, day and biological replicate, including what any extra channels and the Set2 mixes contain.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD041348
- https://europepmc.org/article/PMC/PMC10482334
- https://doi.org/10.3389/fbioe.2023.1230422.s002
- https://doi.org/10.3389/fbioe.2023.1230422.s001
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/08/PXD041348/

# PXD007669 - Metabolic oscillations on the circadian time scale in Drosophila S2 cells (TMT10 proteomics)

Reason: no public source says which TMT10 reporter channel carries which sample, or which of the four raw-file sets (S2_1 to S2_4) is which of the four TMT sets in the paper.
Unblock: the submitter supplies, for each of S2_1, S2_2, S2_3 and S2_4, the sample (time point or pool) in each channel 126, 127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C and 131.

## Details

- Deposit: 48 raw files (S2_1 to S2_4, 12 fractions each) and MaxQuantOutput.tar.gz.
- Paper (PMC6078164, Proteomics data analysis): four 10-plex sets. Quantification set 1: pooled sample, CT30 to CT54 in 3 h steps. Quantification set 2: pooled sample, CT57 to CT81. Validation set 1: CT24, CT30, ... CT78. Validation set 2: CT27, CT33, ... CT81. The samples are listed by set, without reporter tags. The order of a list is not a stated channel order.
- The referenced schemes (Figure 2A, Appendix Figure S4D) show sampling times and set membership only.
- MaxQuant summary.txt names the experiments TMT1 to TMT4 after the raw-file sets. parameters.txt, proteinGroups.txt and summary.txt give reporter indices 0 to 9 only, with no sample names and no link to the quantification or validation sets.

## Checked

PRIDE record and file list; article full text; Appendix PDF and review process file; deposited MaxQuant output (parameters.txt, summary.txt, proteinGroups.txt header); bioRxiv preprint 10.1101/191338 full text (same scheme); first 256 KB of the first fraction of sets S2_1, S2_3 and S2_4 (vial positions only, no sample description).

Not read: the preprint supplementary page (HTTP 429), the set S2_2 raw header (transfer failed). The `sdrf-tools channel-evidence` helper timed out; the same sources were read by hand.

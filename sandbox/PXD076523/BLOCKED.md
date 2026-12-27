# PXD076523 - BLOCKED

## Reason
The sample-to-file mapping cannot be established from public evidence, and this brief forbids inventing one.

- The only raw deposit is one archive (260106.ZIP, 35 GB) holding 12 Bruker .d folders, named sample1_47pos (3 runs), sample2_47neg (3), sample3_85 (3), sample4_95 (3). The PEAKS result workbook (combined_proteingroups_peaks.xlsx) also has 3 runs of sample5_120 (15749-15751) that are not in the archive, so raw-file coverage is incomplete.
- The paper (Nat Commun, PMC13462943) and its Supplementary Information describe an anti-G9a immunoprecipitation from iPSCs (control, P1, P2, with an anti-PFAS IgG negative control). They give no table linking sample1..sample5 or the numbers 47/85/95/120 to a control, patient or antibody.
- Supplementary Data 4 (sheet "Supplementary Data 4") has three hit lists: "Positive control", "P1" and "P2". The Positive control list matches the PEAKS sheet sample1_47pos_15733 value for value (area and spectral counts), and both the P1 and the P2 list match sample3_85_15741 and no other run. P1 and P2 therefore cannot be told apart, and sample4_95, sample5_120 and sample2_47neg (presumably the negative-control IgG) have no stated identity.
- Which cell line (control C1/C2/C3, P1 or P2 clones) each run came from is not stated, and the "three replicates" in the PRIDE record are the three injections per sample name, not shown to be biological replicates.
- The linked dataset px:PXD079241 is not retrievable from the PRIDE API (404), and the EGA study is not proteomic.

## What would unblock it
A sample sheet or author statement mapping each of sample1_47pos, sample2_47neg, sample3_85, sample4_95 and sample5_120 to cell line (control or patient/variant), antibody (anti-G9a or anti-PFAS IgG) and biological versus technical replicate status, plus deposit of the missing sample5_120 raw folders (15749-15751).

# PXD016444: BLOCKED

Cucumber (Cucumis sativus) iTRAQ 8-plex study of ethylene-induced adventitious rooting (PeerJ 2021, PMID 33868797, PMC8034359). No SDRF was built.

## Reasons

1. Raw data are incomplete (truncated deposit).
   - The only raw deposit is `RAWdata.zip.zip` (85,423,652 bytes; SHA-1 846f9d0a9d90d88719cc246799a0967e237bbbcc, equal to the PRIDE checksum).
   - It holds `RAW data.rar` (85,433,144 bytes). The RAR has one entry, `RAW data/P16638_1_F1.raw`, which declares 381 MB compressed and 579 MB uncompressed. The archive ends early; extraction gives only a partial 115 MB file.
   - No other fraction, and no second replicate set, is deposited. The PRIDE submission type is PARTIAL.

2. The channel-to-sample map is not fully established.
   - The paper (Methods) assigns 113 = control 12 h, 114 = control 24 h, 115 = control 48 h, 116 = Ethrel 12 h, 117 = Ethrel 24 h, 118 = Ethrel 48 h, and states two biological replicates.
   - The deposited result tables hold ratios to a reference (`/REF`) for 14 samples: C0-1, C0-2 and replicates -1/-2 of C12, C24, C48, E12, E24, E48.
   - No source read states which tag carries the 0 h sample (C0) or the reference (presumably 119 and 121, but that would be a guess), what the reference is, or whether replicates -1 and -2 are two 8-plex sets with the same layout.

## Sources read

- PRIDE project record and file list (API v3).
- Deposited `1-`, `2-`, `3-` result workbooks, `kegg.xlsx`, `cluster.txt`, `cluster_list.txt`: no tag numbers or run names.
- `RAWdata.zip.zip`, the RAR block headers, and the header strings of the partial raw file.
- Article full text (Europe PMC XML).
- Supplements from the PMC open-access bucket: s004.docx (differential protein table, no channel information) and s005.zip (assay and qPCR raw data, no channel information). s006.zip holds Western blot pictures (listed, not read). s001-s003 are GO figures (not read).

Not obtained: Europe PMC `supplementaryFiles` returned HTTP 500; peerj.com returned HTTP 403 (not worked around). `channel-evidence` failed with an Ebi read timeout. The deposited figure images and GO.xlsx were not read.

## Observations for a later annotation

- Partial raw header: Q Exactive (APT-QE02), acquired in the folder 20170213-20170228; MS method 60 min, Top20, HCD NCE 30, 70,000 / 17,500 resolution, dynamic exclusion 60 s; LC method name `...60min_300ulmin_foriTRAQ`. The paper says 120 min.
- PRIDE lists the experiment as "Top-down proteomics"; the workflow (SCX fractions of iTRAQ-labelled peptides) is bottom-up.
- PRIDE lists Brassica napus as a second organism; the paper describes only cucumber ('Xinchun No. 4').
- The paper's text says "whole seedlings" for the proteomics material, and elsewhere "explants".

## What would unblock it

- A complete re-upload of the raw files (all SCX fractions of every 8-plex set).
- The submitters' statement of the tags used for C0 and REF, the composition of REF, and the set layout of replicates 1 and 2.

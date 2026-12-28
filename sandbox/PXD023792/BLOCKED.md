Reason: metadata-missing. 22 of the 30 TMT channels (Col, Ova, BR, Ref samples; 131 = NA) have no stated material, disease or organism part, so organism part would be "not available" on most rows.
Unblock: the submitter (or a curator with a citable source) gives material, tissue of origin and disease for every channel of TMT sets 1-3, including the content of Ref1-3 and of channel 131.

The sample-to-channel and run-to-fraction maps ARE established; only sample metadata is missing.

- Channel map (all 30): evidence/channel_map.tsv, from https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/05/PXD023792/2876_NONORM_3sets_0mc_SNquan_CorrFactOn_Fusion_180514_32_101.xlsx and the study definition in 2876_3sets_0mc_Fusion_180514_32_101.msf. PDX1-4 agree with the PRIDE record.
- Run map: evidence/run_map.tsv, from raw headers. Set 1 = runs 32-51, set 2 = 57-76, set 3 = 82-101 (Fr 01-20). Runs 52-56 and 77-81 are wash, blank and HeLa QC. The msf FractionNumber runs in the reverse order.
- Search: Proteome Discoverer 2.2 / Mascot; trypsin, 0 missed cleavages; Methylthio (C), TMT6plex (K, N-term) fixed; Oxidation (M) variable; 5 ppm; 0.6 Da. Orbitrap Fusion, SPS-MS3 (CID identification, HCD quantification).

Sources checked: PRIDE record and file list; the article (PMC11046918); the result table; the msf (partial, by range requests); raw headers; Europe PMC searches for the sample labels and related scaffold studies; the related breast cancer deposits PXD018367 and PXD042671 (different raw files) and their articles (PMC7327418, PMC11194446 with supplement), none of which names these labels; PRIDE keyword searches. The supplement of PMC11046918 could not be downloaded (Europe PMC 500/429, publisher 503).

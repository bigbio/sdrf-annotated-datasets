# PXD033711: blocked

Reason: the per-channel mixing design (E. coli and HeLa amounts in each of the 18 channels) is in no readable public source; in addition, the TAG-TMTpro runs hold 54 samples (three reagent sets sharing reporter names) that comment[label] cannot distinguish, and channel replicate status is unstated.

Unblock: the channel mixing table from the article (doi:10.1021/acs.analchem.2c02099) or the submitter, how channel replicates were prepared, and a convention for Ala-/Gly-TMTpro labels in the TAG runs.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD033711 (120 raw files: TAG, A, G, T sets of 30 fractions; 6 .msf)
- Article: abstract only (closed access)
- Supplement PDF: https://ndownloader.figshare.com/files/37273288 (methods, Figures S1-S16, Tables S1, S4, S5)
- Table S2: https://ndownloader.figshare.com/files/37273281
- Table S3: https://ndownloader.figshare.com/files/37273284 (download failed)
- First 8 MB of https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/10/PXD033711/Lumos05151-80_XM_WZ_20220619_TAG_F1-30_TMTpro.msf (reporter channels only, no sample names)

## Established (partial)
- Human (HeLa) and E. coli (DH5alpha) digests; trypsin; acrylamide alkylation (propionamide, Cys); Orbitrap Fusion Lumos, SPS-MS3; search 10 ppm / 0.6 Da, Trypsin/P, Oxidation (M) variable.
- E. coli measured in all 18 channels, HeLa only in 131N-135N (Figures S6, S15).
- T, A and G runs are the separate TMTpro, Ala-TMTpro and Gly-TMTpro experiments by file name and method text; TAG runs are the combined experiment.

# PXD069757 / IPX0011942000 - TMT assays BLOCKED (DIA time course annotated separately)

**Project:** Integrative dynamic proteomics and acyl-proteomics analyses in *Clostridium butyricum* DORA_1.
**Subproject IPX0011942001:** proteomics and acyl-proteomics (Orbitrap Ascend).

The dataset contains three assay types:

| Assay | RAW files | Status |
|---|---|---|
| DIA time course (4-22 h, 3 replicates) | 18 | annotated in `datasets/IPX0011942000/` |
| TMT proteome (4 fractions) | 4 | BLOCKED |
| TMT acetyl-omics (Kac) | 3 | BLOCKED |
| TMT butyryl-omics (Kbu) | 3 | BLOCKED |

## Why the TMT assays are blocked
The ten TMT RAW files are `20241124_CB_TMT_4H_12H_22H_F1..F4`, `20241206_CB_TMT_Kac_mix_1_4`, `20241207_CB_4H_12H_22H_TMT_Kac_F1/F2`, `20241128_CB_TMT_4H_12H_22H_Kbu_F1/F2` and `W20241128_CB_TMT_4H_12H_22H_Kbu`.

The names show that 4H, 12H and 22H samples were TMT-labelled and fractionated, but the deposit gives **no TMT plex size, no channel-to-sample table and no replicate structure** for any of the three assays. The search archives (`TMT proteomics.7z`, `TMT acetyl-omics.7z`, `TMT butyryl-omics.7z`) are reports, and nothing in the subproject record assigns channels 126-131 (or a larger plex) to timepoints, replicates or the Kac/Kbu enrichment fractions.

Writing 4- or 3-row SDRFs with a single label per run would either collapse multiple channels into one sample or invent the channel map.

## What would unblock them
The TMT design for the proteome, Kac and Kbu assays: plex size, channel -> timepoint/replicate assignment, and which fractions belong to which plex.

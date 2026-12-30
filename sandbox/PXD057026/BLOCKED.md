# PXD057026 - BLOCKED

Reason: no-channel-map. No source states which sample is in which TMTpro 18-plex channel, for any of the three sets.

Unblock: the submitters give the genotype, condition and animal for all 18 channels of each set, including channels that appear in no figure.

## Deposit
Mouse brown adipose tissue (HFD), Orbitrap Fusion. 29 files: 25 raw, 3 .msf, 1 FASTA.
- BAT set (2022): 9 raw, JAL_GSB_Bea_BAT_TMTp_{Fr1-Fr6,FrA,Fr135,Fr246}.raw
- Mitochondria set (2022): 9 raw, JAL_GSB_Bea_MitoTMT_{Fr1-Fr6,FrA,Fr135,Fr246}.raw
- Mitochondria set (2024): 7 raw, JAL_LabGSB_Cint_MitTMTp_{Fr1-Fr6,FrA}.raw
A full annotation would be up to 450 rows, one file per set.

## Checked
- PRIDE record, protocols and full file list.
- Paper (PMC11730624): Methods and figure legends state 18-plex TMTpro and group sizes, but no channels.
- Europe PMC supplement: supplementary PDFs (including reporting summary and peer review) and the Source Data workbook. No reporter channel column.
- All three .msf files: StudyInformation names are "<file> - [channel]" with no factor values; quantification methods list 18 active tags.

## Data check (inference, not a source statement)
Per-gene reporter ratios from a sample of each .msf (unfiltered PSMs) were matched to the per-animal Zq columns of the Source Data.
These candidates can be put to the submitters for confirmation. They are not a verified map.

| set | source-data sheet | group | candidate channels | strength |
|---|---|---|---|---|
| Mito 2022 | S3B, S5H | WT HFD (5) | 126, 127N, 127C, 128N, 128C | r 0.85-0.97 |
| Mito 2022 | S3B, S5H | MCJKO HFD (4) | 129N, 129C, 130N, 130C | 129N weak (0.49-0.60), others 0.89-0.99 |
| Mito 2022 | S5H | WT HFD 4 C (4) | 131N, 131C, 132N, 132C | two weak (0.53, 0.67) |
| Mito 2024 | S7B | WT HFD (3) | 133N, 126, 130C | r 0.69-0.83 |
| Mito 2024 | S7B | MCJKO HFD (3) | 131C, 129N, 127C | r 0.84-0.95 |
| Mito 2024 | S7B | eIF2aKO HFD (3) | 134C, 129C, 128C | r 0.70-0.93 |
| Mito 2024 | S7B | eIF2a/MCJKO HFD (3) | 131N, 130N, 132C | r 0.70-0.95 |
| BAT 2022 | S4D | WT (4), MCJKO (5) | not resolved | only 12 proteins overlap |

Channels with no matching source-data column: Mito 2022 has 133N, 133C, 134N, 134C, 135N; Mito 2024 has 127N, 128N, 132N, 133C, 134N, 135N; BAT has nine of 18. These channels carry reporter signal, and nothing says what they hold.

## Notes for a later annotation
- Search settings (from the .msf workflows): precursor 2 Da, fragment 0.03 Da; fixed TMTpro (K, N-term) and Carbamidomethyl (C); variable Oxidation (M), protein N-term Acetyl and Met-loss+Acetyl; Phospho (STY) in the 2024 set only.
- The search enzyme is named Trypsin_K and cleaves after K only. The paper names no protease (FASP).
- The PRIDE protocol says "18- or 10-plex" and resolution 70,000; the paper says 18-plex and 60,000. The .msf files show 18-plex for all three sets.

# BLOCKED: IPX0003271000 (PXD027958) — TMT channel map missing

No SDRF is provided. Three TMT10 phosphoproteome subprojects are deposited without a channel-to-sample map.

## What the deposit contains

- 29 TMT10 runs across three subprojects, e.g. `F_20160420_ZHW_CD_BAT_Room_Cold_TMT10_pho_F01..Fxx.raw` (brown adipose tissue, room vs cold), with the same pattern for other tissues/conditions.
- The PX XML names Q Exactive HF-X / Orbitrap Fusion.
- Publication: PMID 34526909 (Front Physiol 2021, PMC8435799). Its methods describe a "multiplex TMT based quantitative phosphoproteome strategy" for 16 °C vs 22 °C BAT, but the text gives no TMT plex, channel list or channel-to-sample assignment (it points to Supplementary Figure 1).

## Why no SDRF

Every TMT run needs its reporter-channel map, and the design here has at least two genotypes/tissues/conditions multiplexed per run. The file names carry only condition tokens and the TMT10 marker; without a channel map the rows cannot be built.

## Unblock

The TMT plex and channel assignment for each run (channel -> tissue/condition/genotype/replicate), plus the fraction counts, from the authors or Supplementary Figure 1.

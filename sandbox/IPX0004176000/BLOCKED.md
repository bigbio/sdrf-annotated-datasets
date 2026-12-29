# PXD032090 / IPX0004176000 - BLOCKED

**Project:** Parental salt priming improves the low temperature tolerance in wheat offspring via modulating the seed proteome (*Triticum aestivum*, seed, BTO:0001226).
**Subproject IPX0004176001:** same title.

## What the deposit contains
- Ten RAW files `P20200802342_F1.raw` ... `_F10.raw`, i.e. a fractionated LC-MS/MS series from one sample set.
- A wheat UniProt FASTA archive; no search output with sample columns.
- Subproject detail: TMT (PRIDE:0000314). The protocol describes a single Q-Exactive DDA run series and no TMT channel assignment.

## Why no SDRF is proposed
The ten files are fractions (`F1`-`F10`), not samples. The study compares parental salt priming versus control in two wheat varieties (and their offspring), but the deposit gives **no TMT plex size, no channel-to-sample table and no run-to-condition mapping**. The instrument field is the placeholder "Thermo Fisher Scientific instrument model" (MS:1000483), so even the model is unstated in the structured record.

An SDRF would need one row per TMT channel per fraction with the channel labels and the priming/variety assignment; both are missing.

## What would unblock it
The TMT design (plex size, channel -> variety/priming/offspring sample) and confirmation that F1-F10 are fractions of that plex, plus the actual instrument model.

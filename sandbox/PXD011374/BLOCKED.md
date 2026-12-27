# PXD011374: held in sandbox, the TMT128 / TMT130 assignment is in doubt

`PXD011374.sdrf.tsv` (mouse liver phosphoproteome after partial hepatectomy, PP2Acalpha knockout and wild type,
TMT, 96 rows) follows the channel assignment stated in the paper:
126 = Sham wild type, 128 = hepatectomy wild type, 130 = Sham knockout, 131 = hepatectomy knockout.

**Do not use it before the assignment is confirmed.**

## The doubt

The second independent review compared reporter intensities in the deposited `search.zip` (normalized to column
totals) with what the paper reports, and found that they fit 128 = Sham knockout and 130 = hepatectomy wild type:

- FASN S2403: the paper reports 2.11 (hepatectomy/Sham, wild type). 130/126 gives 2.09; 128/126 gives 1.11.
- PDHA S232, reported to drop after hepatectomy: 130/126 is 0.42 to 0.48; 128/126 is 0.71 to 0.79.
- A PP2Acalpha-specific peptide (one TMT set) is reduced in 128 (0.55) and 131 (0.59), not in 130 (1.11),
  which points to 128 and 131 being the knockout channels.

The SDRF was not changed: a channel map is not set from abundance patterns.

## What would unblock it

Confirmation from the authors, or a sample sheet, giving the sample in each TMT channel. If 128 and 130 are
swapped, the genotype, treatment, strain, source name and factor values of those 48 rows have to be exchanged.

## Review status

Two independent reviews failed. The first (liver-specific knockout not stated) was addressed; the second is the
blocker above and is open in the provenance record.

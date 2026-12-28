# PXD014329 - BLOCKED

**Project:** Targeting of tumor cells by the adenovirus E4orf4 protein via Par3 (anti-Flag AP-MS from MDA-MB-231 cells, E4orf4 against LacZ control, three experiments).

## Why no SDRF is proposed

1. **No raw files.** `CTRL_1.RAW` to `CTRL_3.RAW` and `E4ORF4_1.RAW` to `E4ORF4_3.RAW` are text files. Each is byte-identical to the Mascot peak list `.MGF` of the same name and merges three to seven runs.
2. **Instrument not settled.** The record and the paper name a TripleTOF 5600 and a QSTAR. The spectra of all six files show the low-mass cutoff of an ion trap, and experiment 3 comes from a folder named `ELITE`.

## What is known

`CTRL_n` is the Ad-LacZ control and `E4ORF4_n` the Ad-Flag-E4orf4(WT)-mCherry infection of experiment n (mzIdentML sample names, paper). The evidence manifest lists the runs merged in each file and the search settings.

## What would unblock it

The original acquisition files with the gel piece of each run, and the instrument of each experiment.

An independent review confirmed the block.

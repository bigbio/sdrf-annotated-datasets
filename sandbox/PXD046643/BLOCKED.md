# PXD046643: BLOCKED (channel-to-sample map not established)

## Reason
The deposit is two TMT10plex sets of human podocytes (set 1 and set 2). No source gives a channel-to-sample map:
the PRIDE record, the article (PMC12288980, doi:10.1172/jci.insight.181298), its supplementary PDF and Excel files,
and the sample definitions inside the two deposited .msf files (channels only; 126 flagged "Control"; no study factors).

- Set 1: the supplement (sheet "HPOD CKAP4 KD proteomics", 3 untreated, 3 scramble, 3 CKAP4 knock-down) can be
  compared with reporter intensities sampled from the set 1 .msf. This points to 126/127N/127C = untreated 1-3,
  128N/128C/129N = scramble 1-3, 129C/130N/130C = knock-down 1-3, 131 unused. The match is correlational
  (sampled spectra, simplified normalisation), not an exact reproduction of the published values, so it is not used.
- Set 2: apparently the overexpression experiment (CKAP4 reporter signal raised in 129C/130N/130C). The supplement
  has no per-sample values for it, so which channels are untreated, vector control or overexpression, and their
  replicate numbers, cannot be established. An attempt to locate EGFP peptides (to separate vector-containing from
  untreated channels) was stopped before it produced a result.

## What would unblock it
The submitters' or core facility's TMT channel assignment for both sets (or the Proteome Discoverer .pdResult /
.pdStudy with named samples, or per-sample protein tables for both experiments).

## Established facts (reusable)
- 46 raw files (PRIDE). Sample names in the raw headers (PXD046643.run-map.tsv):
  set 1 fractions 1-10 = runs 36-45; 11-16 = 50-55; 17 = 56 (not searched); 18-20 = 58-60; 17 re-run = 61.
  Set 2 fractions 1-20 = runs 67-86.
  Runs 46, 49, 57 = blank; 47 = HeLa digest QC; 48 = IPA wash.
- Note: the .msf study definition numbers set 1 fractions by file order (run 58 listed as 17), which differs from the
  raw-header names.
- TMT method for the sample runs: TMT10plexquan_Multinotch90min (Orbitrap Fusion, EASY-nLC).
- The PRIDE protocol also describes human mesangial sets 3 and 4; no runs for them are in this deposit.
- The article cites a separate zebrafish dataset on MassIVE; nothing was taken from it.

## Partial files
PXD046643.run-map.tsv, PXD046643.channel-match.txt (correlations and permutation tests for the set 1 comparison,
plus set 2 correlations against the set 1 table, which show no match). No SDRF, evidence manifest or provenance
record was written.

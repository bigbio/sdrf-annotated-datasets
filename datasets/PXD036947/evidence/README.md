# Derived evidence for PXD036947

Files cited by `../PXD036947.evidence.json` (sources `reporter` and `headers`). They were derived from public
deposited data by an agent; they are not supplied by the authors.

- `raw_headers.tsv`: header fields of fraction 12 of each of the 13 sets (ThermoRawFileParser 1.4.5 metadata).
- `reporter_matching.tsv`: for each set and TMT channel 126-133C, the two mice whose published protein profile
  correlates best with the channel, next to the mouse in the deposited lookup table (blank if unlisted).
- `sage.json`: search settings.

## Method of `reporter_matching.tsv`

1. Fraction 12 of each set (the files in `raw_headers.tsv`) was converted to mzML with ThermoRawFileParser 1.4.5
   and searched with Sage 0.14.6 and `sage.json` against reviewed UniProt mouse sequences (17285 entries,
   retrieved 2026-12-27). TMT reporters were read at MS3.
2. PSMs: target, spectrum q < 0.01, one protein, summed reporter intensity > 200. Reporter intensities were
   summed per protein, each channel was scaled to the same total, and log2(channel / 134N) was taken
   (134N is the bridge).
3. These profiles were compared by Pearson correlation with the per-mouse values of sheet `protein abundance`
   in Table S1 (https://ars.els-cdn.com/content/image/1-s2.0-S0092867422013186-mmc1.xlsx), using the proteins
   found in both whose standard deviation across mice is above the median (`proteins` column).

## What it shows

- Sets A-K: the best match is the listed mouse for all 161 listed channels (lowest r 0.533; no second-best
  match exceeds 0.764).
- Sets L and L2: both give the same best-matching mouse on every channel, including the listed mice 95 and 96.
  The other 13 channels per set are **assigned from this correlation only**. Their r is 0.59-0.87, and the lead
  over the second-best mouse can be as small as 0.08.

One fraction per set was searched, so the correlations rest on a subset of each proteome.

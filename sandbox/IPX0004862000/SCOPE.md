# IPX0004862000 (PXD036158) — annotation scope

Twelve TMT runs of one 9-plex labelling, high-pH pre-fractionation, Q Exactive HF-X, DDA TopN 20,
templates `ms-proteomics@1.1.0` + `invertebrates@1.1.0`. 108 rows = 12 fractions x 9 channels.

## Two subprojects, one file

The accession ships two subprojects with files, but they are the same deposit: all twelve raws carry
**identical SHA-1s name-for-name** across IPX0004862001 and IPX0004862002 (`9.raw.raw` =
`e405637d516541a9036d3cdfc9d696558778a5d3` in both, and `Proteins.xlsx` is identical too), and PROXI's
file list holds 26 entries = 12 unique raws plus that workbook, twice. Only the two subproject XMLs
differ, and the metadata-poorer copy contributes nothing. One SDRF claims the twelve unique payloads
once; nothing is left unclaimed and no second biological arm is hidden.

## The plex accession

The deposit's prose says "TMT 6 plex", but its own search output shows nine channels
(`126/127N/127C/128N/128C/129C/130N/130C/131`) — a TMT10 layout. `UNIMOD:737` is the right term:
its record is labelled *TMT6plex* with the synonym "Also applies to TMT10plex" and a definition that
enumerates the ten-plex reporters; Unimod has no TMT10plex entry (738 is TMT2plex, 2016 is TMTpro),
and every TMT reagent shares the 229.1629 Da peptide mass. "TMT 6 plex" is the Proteome Discoverer
name for the static modification, not a reagent count.

## Evidence worth knowing

- **Channel map**: decoded from the deposited PD export, which models the whole experiment as one
  FileSet "F1" with nine channel columns naming each sample; the only inference is "one labelling,
  twelve fractions", corroborated by the deposited sub-summary, one batch directory (`214-1…214-12`),
  one method file and twelve distinct vials (A1–A8, B1–B4).
- **Channel 126 is a real sample, not a pooled reference**: its per-channel normalised abundance
  (mean 2,211.4 / median 1,001.6 over 4,294 groups) matches the other eight channels rather than
  sitting ~9x above them, and the PD tag "Control" is the group-ratio anchor, not a pool.
- **Modifications** come from the deposited informatics protocol (CAM C fixed; TMT6plex at K and Any
  N-term fixed; Oxidation M and Acetyl Protein N-term variable) and override the repository
  `MS:1002864`. Tolerances 10 ppm / 0.02 Da come from the same block.
- Instrument `Q Exactive HF-X MS:1002877`, HCD `MS:1000422` at a single `32 NCE` (no stepped element)
  and DDA `PRIDE:0000627` were read from all twelve raw headers.
- Group codes `BM` / `BP` / `BY` are the depositor's own and stay unexpanded: a deposited per-file map
  exists, but nothing states what the letters mean.

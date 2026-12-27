# PXD052304: BLOCKED

## Reason
The TMT channel-to-sample map cannot be established. The record states that nine samples
(3 light levels x 3 replicate cultures) were labelled with a TMT10plex kit, pooled and
fractionated. No source consulted says which channel holds which sample, which channel is
unused, or (explicitly) how the nine-sample sets map onto the two file groups. File names
carry only an alga name and a fraction-like number (B1-B20 A. fragilissima, D1-D20
H. opuntia). No SDRF was built.

## Evidence consulted
- PRIDE project record (protocols; no publication, no DOI, empty references).
- PRIDE file list and FTP directory: 40 raw files, two FASTA databases, checksum.txt.
  No search parameters, evidence/proteinGroups tables or sample sheet are deposited.
- `sdrf-tools channel-evidence` (only source available: the record).
- Europe PMC (accession and keyword queries), Crossref and web search: no publication
  for this dataset found.
- Zhang et al., PNAS 2024, doi:10.1073/pnas.2403222121 (same algae; main text only):
  cites PXD033672 and PXD033648 (CO2 treatments), not PXD052304 or a light experiment.
  Its supplement was not read, as it belongs to other datasets.
- First 256 KiB of metaP-B1_A.fragilissima.raw and metaP-D1_H.opuntia.raw: Orbitrap
  Fusion Lumos, original names ZH-B1 / ZH-D1, a "140min ... TMT" method; no channel
  or sample labels seen.

## What would unblock it
From the submitter (or a future publication), for each of the two algae:
1. channel -> light level (30 / 150 / 300 umol photons m-2 s-1) and culture replicate;
2. the unused TMT10plex channel;
3. confirmation that B and D files are one pooled plex each, and their fraction numbers.
Also useful: the MaxQuant mqpar.xml (modifications, tolerances).

## Notes for a later annotation
- PRIDE lists the experiment type as "Data-independent acquisition", which conflicts with
  TMT10plex labelling in the protocol.
- PRIDE lists only Halimeda opuntia as organism; the B files are named for Amphiroa
  fragilissima.

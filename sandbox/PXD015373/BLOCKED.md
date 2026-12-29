# PXD015373: BLOCKED

## Reason
All 233 runs are TMT multiplexed (TMT10 / TMT11 in the run names). No source that could be read states which
temperature, compound concentration or sample is in which TMT channel, on any plate. No SDRF was written:
every row would need an invented channel map. No evidence manifest or provenance record exists, because
both are bound to an SDRF.

## Evidence checked
- PRIDE project record and full file list (515 files: 233 raw archives, 281 Mascot .dat, 1 xlsx).
- Deposited sample_mapping_TSA_in_tissues.xlsx (both sheets): experiment to plate mapping only, no channels.
- Mascot .dat headers (all 281): search settings and the MGF name only; no channel or temperature assignment.
- Publication (doi 10.1038/s41587-019-0388-4, PMID 31959954): abstract only. Europe PMC lists no PMCID,
  no open full text and no supplementary files.
- Publisher article page and supplementary file on static-content.springer.com: HTTP 503.
- bioRxiv preprint (doi 10.1101/500306): PDF download refused with HTTP 429 on every attempt, including
  after waiting longer than the stated retry delay. Its full text was not read.
- Europe PMC preprint record PPR65547 full-text XML: HTTP 500.
- figshare search and GitHub repository search: nothing for this study.
- Sibling projects PXD015397, PXD015427, PXD015458, PXD016277: their small files are the same xlsx or
  file-mapping tables; none gives a channel map.

## What would unblock
The Methods and supplementary tables of the article or preprint (or the authors' isobarQuant / TPP
configuration tables) giving, for each experiment type and plate: channel to temperature (TPP-TR), and channel
to temperature and compound concentration (blood mini 2D-TPP, panobinostat and JQ1), plus the empty or
reference channels of the TMT11 sets, and the donor design. A person with journal or preprint access could
supply these.

## Partial file
PXD015373.run_inventory.tsv: run-level table (plate, fraction number from the run name, experiment from the
deposited xlsx, search database and modifications). It is not an SDRF.

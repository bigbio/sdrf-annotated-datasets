# PXD016725: blocked, iTRAQ 8-plex channel-to-sample map not established

ADCK4 knockout and control human cultured podocytes, with and without arachidonic acid, iTRAQ 8-plex
(Widmeier et al., J Am Soc Nephrol 2020, PMID 32381600, doi:10.1681/ASN.2019070756).

No SDRF was built. Nothing public that could be read says which reporter channel holds which sample.

## What is established
- Deposit: 24 raw files, two series of 12 fractions (`AZ444-1..12.raw`, `AZ446-1..12.raw`), and two
  Proteome Discoverer 1.4 searches (`AZ444-1-12.msf`, `AZ446-1-12-humandb.msf`), one per series.
- PRIDE protocol: mitochondrial fractions of control and ADCK4 KO podocytes, trypsin, iTRAQ 8-plex,
  off-line fractionation, Q Exactive; arachidonic acid treatment in the description.
- Both searches quantify reporter channels 113, 114, 115, 116, 117, 118, 119 and 121.

## What was tried
- PRIDE project record and full file list: no sample sheet, design file or channel list.
- Both `.msf` files (file list and processing-node parameters, read with HTTP range requests): the channels
  carry only their reporter masses as names. Ratios are reported against 113. Neither a ratio
  denominator nor a selected ratio identifies a sample.
  The AZ446 search also lists an `AZ445.raw`, which is not deposited.
- Publication full text: not read. Europe PMC answers "not open access" for PMC7269352 (and HTTP 500 on
  `fullTextXML`), the article is not in the PMC open-access bucket, and `europepmc.org`,
  `pmc.ncbi.nlm.nih.gov` and `doi.org` are not allowed by this session's network settings. Only the
  abstract was read; its supplementary files were not seen.
- bioRxiv preprint (doi:10.1101/712323): found through Europe PMC, host not allowed by the network settings.

## What would unblock it
Any one of:
- the Methods section or supplement of the JASN article or preprint, if it states the channel of each sample
  (a maintainer with access can check this);
- the sample-to-channel sheet from the authors or the labelling provider (Poochon Scientific), for both
  series, saying also what distinguishes the AZ444 and AZ446 series (replicate experiment or other).

Do not assign channels from the order of the conditions in the description or from reporter abundances.

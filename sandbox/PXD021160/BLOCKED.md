# PXD021160: blocked, TMT11plex channel-to-sample map not established

Rat proximal tubule cell line NRK-52E with native rat kidney and liver samples in one TMT11plex set
(Khundmiri et al., J Am Soc Nephrol 2021, PMID 33122286, doi:10.1681/ASN.2020010009).

No SDRF was built. Nothing public that could be read says which reporter channel holds which sample.

## What is established
- Deposit: 24 high-pH fractions (`Jalal_080820_TMT_f01.raw` to `_f24.raw`) of one multiplex and the MaxQuant
  1.6.17.0 `txt` folder (`Jalal_RatTMT_txt.zip`).
- PRIDE protocol: NRK-52E lysates labelled with TMT11plex and combined with similarly processed native rat
  kidney and liver samples; Trypsin/Lys-C; Orbitrap Fusion Lumos, TMT MS2. The search is Trypsin/P,
  carbamidomethyl (C) fixed, oxidation (M) variable.

## What was tried
- PRIDE project record and file list: no sample sheet or channel list.
- MaxQuant `parameters.txt`, `summary.txt` and `proteinGroups.txt` from the archive: one experiment
  (`Jalal_Rat`), reporter columns numbered 1 to 11 only. No `mqpar.xml` or experimental design file is in
  the zip.
- Publication: only the abstract was read. It does not state the proteomic samples. Europe PMC lists the
  article as not open access (HTTP 500 on `fullTextXML`), it is not in the PMC open-access bucket, and
  `pmc.ncbi.nlm.nih.gov` is not allowed by this session's network settings, so its methods, figures and
  supplement were not seen.
- The authors' database site (`esbl.nhlbi.nih.gov`): not allowed by the network settings.
- A web search summary mentions several NRK-52E passages compared with whole kidney and a diluted
  kidney-plus-liver mix. It was not verified against the article and gives no channel.

## What would unblock it
Any one of:
- the proteomics methods, figure legends or supplementary table of the article, or the authors' NRK-52E
  proteome table, if its columns name the TMT channels (a maintainer with access can check this);
- the channel loading sheet from the authors, naming for each channel the sample type, passage or animal,
  and any mixing ratio.

Do not assign channels from reporter intensity patterns, even though liver and kidney proteins look separable.

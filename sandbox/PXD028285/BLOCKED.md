# PXD028285: BLOCKED (TMT channel-to-sample map not established)

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD028285
- Title: Deep proteomic and phosphoproteomic profiling of DIPG responses to radiation therapy
- Publication: Xie J et al., Neuro Oncol 2023;25(10):1828-1841, PMID 36971093, DOI 10.1093/neuonc/noad064, PMC10547515
- Organism: Homo sapiens. Instrument: Q Exactive HF (PRIDE record).

## Reason

The deposit is a TMT16-plex (TMTpro) experiment. No source that could be read says which sample is in which channel.

## Evidence

- PRIDE protocol: about 20 million cells per sample, TMT16-plex labeling, pooled, 40 concatenated basic-pH fractions; 95% of each fraction for TiO2 phosphopeptide enrichment, 5% for the whole proteome. It names no cell line, radiation dose, time point or replicate, and no channel.
- Project description: "Different DIPG tumor models have different responses to radiation therapy". The models are not named.
- File list (122 files): 60 RAW (`Shelatgrp_whl01-20`, `Shelatgrp_whl021-040`, `x_p01-04`, `X_p05-08_HF`, `x_p09-20`), 60 pepXML and 2 XLSX. No sample sheet or design file.
- `Shelatgrp_TMTpro_WHL_Xie_20210405.xlsx` and `Shelatgrp_TMTpro_deepPhos_Xie_20210107.xlsx` (one sheet each): intensity columns are headed only `sig126 (S1)` to `sig134N (S16)`. Contrast headers group the anonymous labels (for example S1-S8 against S9-S16) without saying what any group is. No cell-line names, doses or treatments were found in either workbook.
- The paper's abstract describes AZD1390 plus radiation across pHGG cell lines. It gives no proteomic sample design. Which lines went into the TMT set cannot be taken from it.

## Sources tried and not read

- Europe PMC `fullTextXML` and `supplementaryFiles` for PMC10547515: "not open access".
- NCBI efetch: the publisher does not allow full-text XML download (front matter only).
- PMC article page: reCAPTCHA challenge.
- Europe PMC PDF render and the publisher DOI page (academic.oup.com): HTTP 403.
- None of these was worked around. The article body, legends and supplement were therefore not read. They may contain the design.
- A web search and a Europe PMC preprint search found no preprint of this paper. A related bioRxiv preprint (10.1101/2024.11.01.621526) reports no mass spectrometry in the part read.
- A figshare search returned no result. `sdrf-tools channel-evidence` failed on a Europe PMC HTTP 500 error.

## What would unblock it

1. A person with access reads the Neuro-Oncology article and supplement (also listed by web indexes under BioStudies S-EPMC10547515, not opened here) and finds the S1-S16 (or TMT channel) to cell line, treatment, time point and replicate table.
2. Failing that, the submitters (contact on the PRIDE record) provide that table.

With the map, the file assignment should also be confirmed: which RAW series is whole proteome and which is phosphopeptide-enriched (the names and the two workbooks suggest `whl` and `x_p`, but this was not verified from search parameters or raw headers), and why there are 40 `whl` and 20 `x_p` files. Whole proteome and phosphoproteome would then be separate SDRF files.

No draft SDRF was built: every one of the 16 sample rows per run would have had an unknown identity.

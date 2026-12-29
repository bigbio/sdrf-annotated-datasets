# PXD058121 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: top-down assay families pending

## Evidence note

# PXD058121: heterogeneous top-down runs need assay-level classification

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD058121) and [paper](https://doi.org/10.1073/pnas.2419607122) describe intact degradomics of α-synuclein with purified 20S proteasomes, including brain-, liver-, and spleen-derived mouse complexes and multiple time courses. The deposit has 97 RAW spectra. Forty-two filenames explicitly name one of those three organs, while 32 name 20S without an organ, 13 name α-synuclein without 20S, nine identify targeted `MSMS_PrecursorMZ` scans, and one names a cytochrome-c standard. These categories are distinct acquisitions, not 97 biological replicates of one study design.

The organ-named time-course files can be parsed by organ, time and replicate suffix, but the remaining files need an assay/source classification before every deposited RAW can be represented. In particular, assigning an organ to generic `AlphaSyn_20S` files from the paper's main time-course example would be an unsupported inference. The dataset also mixes purified mouse proteasome with α-synuclein substrate, standalone substrate and a protein standard; sample organism/material fields must be chosen per assay rather than broadcast from PRIDE's project-level mouse field. Continue with the deposited search workbooks and paper supplement to classify these file families before building a 97-row SDRF.

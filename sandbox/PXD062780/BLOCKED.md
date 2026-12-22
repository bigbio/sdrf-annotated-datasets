# PXD062780 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: histone run key pending

## Evidence note

# PXD062780: two-by-two histone study lacks file key

The [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12624059/) reports acidic histone extraction from C8orf33-proficient and -deficient U2OS cells, with two biological repeats for quantitative H4 acetylation analysis. The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD062780) deposits four Arg-C RAW spectra, `Seq89857`, `Seq89859`, `Seq89861`, and `Seq89863`, all with the same acquisition suffix, plus a matching `.msf` search file for each. The four filenames do not state whether a run is control or C8orf33-deficient, nor which biological repeat it is.

Although the paper establishes two conditions and two repeats, assigning the four spectra to those cells by sequence order would be a guess. A file-to-condition key is needed before building the SDRF.

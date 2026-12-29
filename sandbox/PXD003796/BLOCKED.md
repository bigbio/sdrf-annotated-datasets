# PXD003796 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: gel condition conflict

## Evidence note

# PXD003796: gel-band condition conflict

The [PRIDE file list](https://www.ebi.ac.uk/pride/archive/projects/PXD003796) has 20 RAW spectra: three named `MMP1` with gel-slice numbers 12–14 and seventeen named `MMP2` with numbers 2–9 and 13–21. The [primary paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5047162/) instead describes the in-gel comparison as ECM digested with **MMP-1 versus MMP-13**, with each gel lane cut into 21 slices. The `MMP2` filename token therefore cannot safely be translated to the paper’s MMP-13 condition, nor can the paper's MMP-13 designation be applied to those files without a run key. The accession also contains only a subset of the 42 gel slices implied by two complete lanes.

Hold condition-level SDRF annotation until the deposited sample/gel key reconciles the `MMP2` token with MMP-13 and explains the subset of slices. This is a scientific mapping conflict, not a validator issue.

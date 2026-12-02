# PXD017144 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: treatment run key pending

## Evidence note

# PXD017144: six treated-cell runs lack a condition key

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD017144) describes SDS-PAGE of lysates from cells treated with polysulfides, followed by in-gel digestion and LC-MS/MS. Its six RAW files are `Seq56629_QE3.raw`–`Seq56634_QE3.raw`; none names a cell line, polysulfide reagent, dose, control, gel slice, or replicate. The accompanying Proteome Discoverer `.msf` search files use the same sequence stems. The [study](https://doi.org/10.1074/jbc.RA119.012357) tests several polysulfides and caspase responses, but the project metadata and filename inventory do not link those experimental conditions to the six spectra.

A run-level sample key is needed before assigning a treatment or biological replicate to these files. The paper's study-wide conditions cannot be broadcast to each RAW file.

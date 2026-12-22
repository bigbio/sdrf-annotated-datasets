# PXD002766 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: dimethyl channel key pending

## Evidence note

# PXD002766: isotope-channel and vendor-RAW mapping pending

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD002766) describes an arginine-starvation phosphoproteomics experiment in *Leishmania* using dimethyl labeling and phospho-enrichment. Its 18 spectra are named only `Seq33557_E1O1.mzData` through `Seq33574_E1O1.mzData`. None of the sequence numbers encodes the biological condition, replicate, enrichment fraction, or light/heavy dimethyl channel. The only other deposited file is a search result; the project-level protocol does not provide an accession-scoped run or channel key.

The archive classifies the `.mzData` files as RAW, but they are converted spectra rather than vendor RAW files. The SDRF workflow expects deposited vendor acquisition files in `comment[data file]`. A trustworthy annotation needs a channel-to-sample key and a decision about how to represent these converted-only spectra under the project format policy.

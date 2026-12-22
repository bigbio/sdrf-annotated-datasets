# PXD025222 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: factorial run key pending

## Evidence note

# PXD025222: factorial sample design lacks run key

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD025222) describes DDM-enriched microtubule fractions from wild-type and Δldpkar3 *Leishmania* promastigotes, before and five hours after a differentiation signal. The eight RAW spectra are `Seq55076_QE3.raw`–`Seq55079_QE3.raw` and `Seq55523_QE3.raw`–`Seq55526_QE3.raw`; their sequence numbers do not state genotype, time, or replicate. The processing description gives a 2 × 2 factorial design but does not map its four cells to the eight files. The numerous accompanying `.msf` search outputs are named by sequence number, not condition.

Do not assign the two four-run blocks to genotypes or time points by sequence order. A sample sheet, Proteome Discoverer study design, or result table with file-to-condition labels is needed before writing the SDRF.

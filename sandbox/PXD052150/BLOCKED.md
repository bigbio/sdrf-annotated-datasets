# PXD052150 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: assay run key pending

## Evidence note

# PXD052150: four runs lack assay and sample mapping

The [PRIDE deposit](https://www.ebi.ac.uk/pride/archive/projects/PXD052150) contains four RAW files: `Seq73499_HF.raw`, `Seq73500_HF.raw`, `Seq75822_QE3.raw`, and `Seq75823_QE3.raw`, with four matching Proteome Discoverer `.msf` search files. The [publication](https://doi.org/10.1038/s41467-026-75486-8) studies LM32Cs1C1 snoRNA and the structure and translation function of *Leishmania* ribosomes. The file names distinguish two instrument/run blocks but do not identify their sample genotype, snoRNA construct, life stage, replicate, or assay type. The project protocol describes common preparation, not a run key.

The HF and QE3 pairs should not be assumed to represent different conditions or replicates. A Proteome Discoverer study design or deposited sample table is needed to map the four spectra.

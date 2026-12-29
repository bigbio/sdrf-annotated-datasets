# PXD054809 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: run-to-strain key pending

## Evidence note

# PXD054809: run-to-strain key pending

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD054809) describes a label-free comparison of culture supernatants from wild-type *Aeromonas jandaei* DSM 7311 and a ΔtssB mutant. Its file list has six RAW files, `Seq78473_88min_HF.raw` through `Seq78478_88min_HF.raw`. The deposited [results workbook](https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/08/PXD054809/78473-8_proteinGroups-genes-perseus.xlsx) has three LFQ intensity columns for each strain (`tss B 1–3`, `WT-1–3`). The [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12135965/) also reports three biological replicates per strain.

Neither the PRIDE filenames nor the results workbook headers link a sequence number to a strain or replicate. An SDRF that assigned `Seq78473`–`Seq78478` to those six biological samples would guess that mapping. Retain the accession for a run-level design or MaxQuant `experimentalDesign` key.

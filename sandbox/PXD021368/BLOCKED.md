# PXD021368 - BLOCKED

**Project:** KCC2 protein complexes from mouse forebrain plasma membranes (20 raw files).
**Reason:** the raw files carry facility sample numbers only (61624 ... 85381) and no source read says which file is which sample.

## What was checked

- Design in the paper: immunoprecipitation, BN-PAGE bands at 300, 600 and 800 kDa with 4 biological replicates each, non-immune IgG controls, SDS-PAGE bands of KCC2 for phosphosites
- Supplementary tables S2-S14: organised per sample but name no raw files
- Raw header sample names are generic; the deposit has only per-file mzXML/mzID

Files were not assigned by number order or by matching spectrum counts, since that would be inference.

## What would unblock it

A table mapping each raw file number to band (300/600/800/SDS), antibody (KCC2 or IgG) and replicate.

# PXD027367 - blocked

Reason: no-sample-map. The six SWATH-MS runs (RP_200721-SWATH-OE1..OE6), the quantitative part of the study, cannot be assigned to the samples F1-F3 (female) and M1-M3 (male) from public sources.

Unblock: the submitter (or corresponding author) states which run is which sample and replicate, and confirms the injection volume per run.

## What is known

- DIAquantitationEO.xlsx has columns OE_F1, OE_F2, OE_F3, OE_M1, OE_M2, OE_M3; it names no run files.
- The paper says the six samples were loaded in random order; OE1..OE6 is not a stated mapping to F1..M3.
- The .wiff sample names equal the file names; vial positions are 46, 48, 50 (OE1-3) and 47, 49, 51 (OE4-6).
- OE1-3 were run with 3 uL acquisition and autosampler methods, OE4-6 with 5 uL ones (the paper says 5 uL). Acquisition order: OE1, OE4, OE2, OE5, OE3, OE6. If OE1-3 and OE4-6 are the two sexes, injection volume is confounded with sex; this should be asked of the authors.

## Partial SDRF

PXD027367.sdrf.tsv holds the five DDA spectral-library runs only (male pool, female in-solution pool, female in-gel pool in three slices). It passes parse_sdrf validation (one ontology parent check could not be run offline). It was not independently reviewed. RP_poolOE-hembras is not an input of the deposited searches.

## Public sources checked

- PRIDE project record and file list for PXD027367
- PMC8722417 full text (doi:10.1186/s13071-021-05118-1) and supplementary files 1-7 (BioStudies S-EPMC8722417)
- Deposited DIAquantitationEO.xlsx, ProteinIdentSpectralLibrary_OE.xlsx, SpectraLibraryTranscriptomeOE.txt
- Headers of all eleven deposited .wiff files (the .wiff.scan files were not read)

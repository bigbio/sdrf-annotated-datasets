# PXD013494 - BLOCKED (16 of 45 RAW files have no sample map)

Reason: The only deposited searches for biological replicate 1 (experiments 2262 and 2263, Mascot F072268-F072283) were run on peak lists gf_L11241-gf_L11256. The deposit has no such RAW files; it has gf_L11341-gf_L11356 (acquired 29-30 June 2017 per file header). Those are not the searched data: retention times of gf_L11341 at the searched scan numbers differ (for example scan 7389: 103.085 min in F072268, 107.6 min in the RAW), and the precursor lists of gf_L11341-gf_L11349 contain at most 68% of the peptides of any deposited search (28% for gf_L11349 against F072276), against 85-99% for the files that do match. gf_L11350-gf_L11356 were not tested. No source therefore assigns these 16 files to genotype, lane or gel slice.

Unblock: The RAW files gf_L11241-gf_L11256, or a submitter statement saying what gf_L11341-gf_L11356 are (genotype, replicate, separation and gel slice for each). A curator also needs to choose between PXD013494 and PXD013424 (same 45 RAW files).

## What is established (29 files, samples_partial.tsv)

Arabidopsis thaliana leaf, StrepII-tagged CLPC1-WT and CLPC1-TRAP affinity eluates, biological replicate 2.

- Experiment numbers come from the PRIDE XML titles and Table S1, which gives genotype, replicate and separation: 2266/2267 SDS-PAGE replicate 2, 2264/2265 native PAGE.
- gf_L11408-L11413: WT SDS-PAGE; gf_L11414-L11419: TRAP SDS-PAGE. No XML title links L11408-L11417; the assignment rests on the .dat peptide counts matching Table S1 per experiment.
- gf_L11481-L11489: WT native PAGE; gf_L11490-L11497: TRAP native PAGE. gf_L11489 has no search file; its assignment is inferred from the band numbering (unverified).
- Conflict: the XML files for gf_L11418 and gf_L11419 are titled 2263; the run folder, search batch and Table S1 counts indicate 2267.
- The .dat to RAW link was checked against the RAW files for L11414-L11416, L11418, L11485-L11488 and L11490-L11497; for the others it rests on the file name in the search.

This adds to the earlier PXD013424 record: the experiment numbers can be linked to files for replicate 2, and the replicate 1 RAW files are not the ones searched.

# PXD058448 - BLOCKED (organism part not stated for 104 of 348 runs)

Reason: no public source read names the tissue of 74 old/young runs and 30 SS-31 "OC" runs, so characteristics[organism part] cannot be filled for them without guessing.

Unblock: the submitter states, for the runs 093023_combined_old_young_*, 10162023_old_young_*, 12272023_old_young_*, 01022024_old_young_* and 031721_AB_mito_ss31_{3_OC7,6_OC5,8_OC4}_*, the tissue the mitochondria came from, ideally with a run-to-sample sheet giving for each comparison the mice (age, sex), the biological replicate and which sample carried the RH and which the SH iqPIR cross-linker.

## What is established
- Mus musculus chemical cross-linking MS; 348 RAW files and 348 pepXML files (PRIDE file list). It is one of five deposits behind a reanalysis paper on XLinkDB data (PMID 40126368, doi:10.1021/acs.jproteome.4c01030).
- Every run mixes two samples labelled with alternative isobaric iqPIR cross-linkers.
- pepXML headers of the runs sampled: Comet/Mango, trypsin, 2 missed cleavages, 20 ppm, fragment bin 0.02, static carbamidomethyl C, variable oxidation M and iqPIR stump on K (+197.032422). One RAW header read (10162023_old_young_FemaleD_SCX_10.raw): Q Exactive Plus, HCD NCE 30 (PRIDE lists Q Exactive HF).
- Tissue or sample can be traced for: kidney calcium / CsA / ADP series (run names; Table S1 comparisons), podocyte vs tubule runs, SS-31 kidney (K) and liver (L) runs of mice 120_1 and 121_5 (Table S1), heart runs (run names), and the TAC runs (same files in the failing-heart deposit PXD027757).

## What is missing
- The 74 old_young runs without a tissue token: the run names, the pepXML paths (young_old/...), the one RAW header read and supplementary Table S1 (labels such as Female(old/young)_pairA, no description) name no tissue. The mitochondrial FASTA used in the search does not identify a tissue. A published aged-mouse skeletal muscle study from the same laboratory exists, but nothing links these runs to it.
- The 30 031721_AB_mito_ss31_*_OC* runs: names and pepXML paths (031821_ss31_mito_new_mice) give no tissue.

## Other points for a later annotation
- 28 runs (061623_pod_tub_*) are already annotated in PXD062836 (same names and byte sizes); 5 runs (092120_3713_TAC_*_1.raw) are also in PXD027757. The other runs were not found in any annotated SDRF of the collection, so the deposit as a whole is not a duplicate.
- Which sample carried RH or SH is not stated for most comparisons. The annotated sibling deposits (PXD058430, PXD058435) use one row per run for the mixed pair, which avoids assigning it.
- Biological replicate identity is not stated for several series.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD058448
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/01/PXD058448/
- https://doi.org/10.1021/acs.jproteome.4c01030 (author manuscript PMC12767268)
- https://ndownloader.figshare.com/files/53185808 (Table S1); https://ndownloader.figshare.com/files/53185805 (supplementary figures)
- https://digital.lib.washington.edu/researchworks/bitstreams/f1d6d38c-8d29-461c-863a-86143029fe4c/download (related dissertation; a search of it for these cohorts found only the published female skeletal-muscle study)

XLinkDB itself could not be read (certificate verification failed from the command line; HTTP 503 through the fetch tool). It may hold sample descriptions.

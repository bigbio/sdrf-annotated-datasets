# PXD068196: BLOCKED (not annotated)

## Reason
The nature of the four numbered samples per strain (`3UTR_1` to `3UTR_4`, and likewise for the other
strains) cannot be established. The PRIDE record and deposited `experimentalDesignTemplate.txt` / `mqpar.xml`
give only the suffixes. They do not say whether these are biological replicates (separate cultures),
separate preparations of one culture or repeated injections. That decides the source names and replicate
columns. It is also not stated whether the heavy wild-type spike-in is one preparation shared by all 20 runs.

## Sources tried
- PRIDE record and file list: read; no replicate statement.
- experimentalDesignTemplate.txt, mqpar.xml: read; run-to-experiment map and search settings only.
- Europe PMC (PMID 41242541): abstract only; no open full text, no supplementary files.
- Publisher (ScienceDirect, 10.1016/j.jmb.2025.169546): HTTP 403.
- bioRxiv 10.1101/2025.02.19.639054 (v1, v2): HTTP 429 (rate limited) on repeated attempts.
- SSRN 10.2139/ssrn.5145684: HTTP 403.
- figshare search: no hit. Web search: no methods text on replicates.
- txt.zip and search.zip were not downloaded.

## What would unblock it
The Methods or figure legends of the paper or preprint (a person can open them in a browser), or the authors,
stating: (1) what replicates 1-4 are; (2) whether one heavy wild-type batch was spiked into all runs;
(3) strain background and the genotypes of the five swap strains.

## Established so far
- 20 Thermo raw files, one per experiment, unfractionated; map in experimentalDesignTemplate.txt.
- Saccharomyces cerevisiae. Each run: swap strain labelled light dimethyl (DIMETHYL0, +28.031) and
  wild type labelled heavy dimethyl (13CD2, DIMETHYL6, +34.063), so a complete SDRF has 40 rows.
- Groups (4 runs each): 3UTR, 5UTR, Promotor, Promotor_and5, Fas2inTRP2.
- Orbitrap Exploris 480, DDA, Trypsin/P with 2 missed cleavages, 4.5 ppm precursor, 20 ppm fragment,
  Carbamidomethyl (C) fixed, Oxidation (M) and protein N-term Acetyl variable.

## Partial files
`draft/samples.tsv` and `draft/technical.tsv` are unreviewed drafts. Source names in them are placeholders
that assume separate samples and one shared wild type. No SDRF was built: `sdrf-tools build` refused the
two-label rows with the dimethyl label values tried, and the file was not written by hand.
No evidence manifest or provenance record was created, and no validation checks were run.

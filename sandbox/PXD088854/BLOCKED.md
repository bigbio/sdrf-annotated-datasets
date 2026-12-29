# PXD088854: BLOCKED

Reason: no source states which sample or sgRNA 24 of the 51 raw files (the 2023-03-02 runs) hold, and biological/technical replicates cannot be established.

Unblock: the submitter provides, per raw file, the sgRNA (including which non-targeting guide), biological replicate and technical replicate.

## Details
- Study: human HEK293T dCas9-APEX2 (CASPEX) genomic locus proteomics at the ATP7B promoter, label free, Q Exactive HF.
- Deposit: 51 raw files. mqpar.xml and summary.txt cover 27 runs (2022-11-09), assigned by the submitter to NT1, NT2, reg1-reg7 (3 runs each).
- The other 24 runs (2023-03-02) have only file names (CASPEX-NT, g1-2 ... g7-1). Raw header strings of the files sampled give vial positions but no sample description.
- Preprint (doi:10.64898/2026.06.29.735243, v2 text) cites PXD088854: 7 tiled sgRNAs, two biological replicates per region; no run table in the main text. Its supplements returned HTTP 429.
- The authors' GitHub repository (scanozcan/GLproxScape) and Zenodo record 20337799 contain no in-house ATP7B run map.
- Note for the annotator once unblocked: PRIDE lists organism part 'kidney' and HEK293; the sample protocol says HEK293T. Settle the cell line.
- Search settings (27 searched runs): Trypsin/P, 2 missed cleavages; fixed Carbamidomethyl (C); variable Oxidation (M), Acetyl (Protein N-term); 4.5 ppm precursor, 20 ppm fragment.
- No draft SDRF or provenance record was written; PXD088854.runs.tsv records the run-level facts.

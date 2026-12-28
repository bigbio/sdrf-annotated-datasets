# PXD006660 co-elution analysis

- File: PXD006660-coelution.sdrf.tsv, 180 rows x 27 columns (90 raw files x 2 dimethyl channels), template ms-proteomics v2.0.0.
- Samples: three lysates (biological replicates), 30 SEC fractions each; a heavy-labelled spike-in pooled from the fractions of replicate 1.
- Validation: parse_sdrf passed with warnings (one ontology parent check needs a live lookup). sdrf-tools rules and reconcile: no finding. sdrf-tools structure: technical-replicate-varies-within-file for the 60 runs of series B and C (sample channel 1, shared spike-in pool 2 or 3). convert-openms: fails with "Label DIMETHYL0 is not recognized".
- Heavy label: DIMETHYL4, from MS1 pair spacing (+4.025 Da per label) in two raw files; the paper says only "heavy".
- Label and dimethyl modification cells were mapped by script after `sdrf-tools build`, which has no dimethyl channel names.
- Open items: replicate letters A/B/C numbered 1/2/3; mass tolerances not reported; no factor value (the SEC fraction is in comment[fraction identifier]).
- Not annotated: 56 TB_B14 / TB_B15 files (vial-to-pool map not public).
- Review status: REVIEW_PENDING_EXTERNAL (second round, after repair of the first review).

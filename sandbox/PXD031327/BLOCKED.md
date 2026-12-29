# PXD031327: blocked

Reason: no-channel-map. The six TMTpro-labeled Xenopus laevis runs (a25006, a25007, a25009, a25011, a25012, a25013; searched with fixed TMTpro on K and N-term) have no public channel-to-sample map.

Unblock: the authors (submitter) state the TMTpro channels used and what each holds. Alternatively a curator accepts the label-free human subset alone.

## Partial SDRF
PXD031327.sdrf.tsv covers the six label-free human runs (xb01744-xb01749). It passes parse_sdrf validation (warnings only), schema-check and manifest-coverage.
`sdrf-tools rules` and `reconcile` report a label blocker because the PRIDE record registers TMT. The paper shows TMTpro applies only to the Xenopus experiment.
Status of the partial file: REVIEW_PENDING_EXTERNAL.

## Public sources checked
- PRIDE project record, file list and Key.xlsx
- Paper (PMID 35331916, PMC9195054), author manuscript text via NCBI efetch
- Cited Xenopus method paper (PMC8052291): describes SL-TMT generally, no map for these runs
- mzIdentML search parameters of xb01744, xb01747, a25006, a25011
- Europe PMC supplementaryFiles: refused (article not open access); the supplement was not read

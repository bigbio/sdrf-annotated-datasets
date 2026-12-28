# PXD006660 cross-linking analysis (xQuest experiment 2)

- File: PXD006660-xlms.sdrf.tsv, 80 rows x 32 columns, templates ms-proteomics v2.0.0 and crosslinking v1.0.0.
- Samples: ten three-fraction SEC pools (3-5 to 29-30), four peptide SEC fractions each, injected twice.
- Factor: sec fraction pool.
- Validation: parse_sdrf passed with warnings (no biological replicate column; one ontology parent check needs a live lookup). sdrf-tools structure and rules: no finding. convert-openms: succeeds, with default tolerances.
- sdrf-tools reconcile reports labelled_annotated_as_label_free; the dimethyl labelling applies to the co-elution analysis only.
- Open items: xQuest variable modifications and tolerances not reported; biological replicate not stated.
- Not annotated: 56 TB_B14 / TB_B15 files (the required fraction identifier and the pool of each vial are not public). The DSS isotope coding has no matching ontology term.
- Review status: REVIEW_PENDING_EXTERNAL (second round; SDRF unchanged, omission finding rejected).

# PXD053261 — acquisition method evidence required

An eight-row [draft table](evidence/PXD053261/draft.tsv) maps every RAW file to the
BT-549 or Hs 578T cell line, FOXC1 or IgG pull-down, and replicate R1 or R2.
The accession-scoped PRIDE project and file records are stored in
`annotations/evidence/PXD053261/`. The draft passes structural and ontology
validation and the online SDRF check (10/10 checks clean).

The [independent review](PXD053261.review.json) rejected the draft because it
asserts data-dependent acquisition for all eight runs. The PRIDE project,
[paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11338131/), and deposited file
list do not establish that acquisition mode. The pinned SDRF template requires
an acquisition-method term and does not permit `not available` in this column.
The eight-run RAW instrument methods, or another accession-bound source that
states the acquisition mode, are needed to resolve this finding. The draft must
be rebuilt and independently re-reviewed before it is treated as annotated.
The failed SDRF was moved out of the releasable annotation path; the review
report retains the original artifact name for provenance.

# PXD074780: proteome (SWATH) part BLOCKED

`PXD074780-phosphoproteome.*` is not affected (independent review: PASS).

## Reason

The independent review failed `PXD074780-proteome.sdrf.tsv`. No public source read states which of the 18 SWATH runs are biological replicates and which are technical replicates. The assignment in the draft (samples MOCK1-3 and BPA1-3, injections A-C) rests only on file-name tokens, archive grouping and acquisition order.

Sources read: PRIDE record and protocols, article abstract, supporting information, the run list and condition labels in the deposited Spectronaut .sne (no replicate numbers found), archive listings, wiff method streams. The FragPipe replicate design in the deposit covers the phosphoproteome runs only.

Not read:
- Publisher full text (ACS, closed access).
- bioRxiv preprint doi:10.64898/2026.03.04.709712 (v1, v2; Europe PMC PPR1218290). bioRxiv returned HTTP 429 (rate limit) on the HTML, PDF and XML URLs on 2026-12-27; Europe PMC fullTextXML returned HTTP 500. Only metadata and abstract were obtained.

## What would unblock it

One of:
- Methods or figure legends in the preprint (retry after the rate limit) or in the publisher full text that state the biological and technical replication of the SWATH global proteomics.
- A statement from the authors mapping the runs to samples.
- A Spectronaut condition setup export (run, condition, replicate).

## Partial files

- `PXD074780-proteome.sdrf.tsv`: unapproved draft; do not contribute. File list, archive URIs, treatment groups and acquisition and search settings passed the review checks. `source name`, `characteristics[biological replicate]` and `comment[technical replicate]` are unsupported.
- `PXD074780-proteome.evidence.json`, `.provenance.json`: keep and continue them; do not start a new record.

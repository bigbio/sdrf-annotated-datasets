# REVIEW_FAILED: IPX0003567000 (PXD031018)

The SDRF was generated and independently reviewed but did not pass.

- blocker: comment[instrument] vs comment[data file], rows 1-3 — The Bruker timsTOF Pro cannot have produced the listed .raw files; the artifact asserts an impossible instrument/file pairing.
- important: characteristics[developmental stage] and characteristics[sex], header and rows 1-3 — Both columns are unlicensed by the only declared template (ms-proteomics v1.2.0); no organism template is declared.
- important: comment[cleavage agent details], comment[reduction reagent], comment[alkylation reagent], rows 1-3 — Documented trypsin, dithiothreitol and iodoacetamide are annotated as sentinels.

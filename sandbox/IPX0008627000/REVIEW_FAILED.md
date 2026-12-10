# REVIEW_FAILED: IPX0008627000 (PXD051631)

The SDRF was generated and independently reviewed but did not pass.

- blocker: characteristics[organism] and comment[instrument], data rows 22-81 (vector_*, BIPD_1_1-12, BIPD_2-1-12) — 60 of 81 rows carry organism Acyrthosiphon pisum and instrument LTQ Velos, but their own subproject (IPX0008627002) is recorded as Homo sapiens / LTQ Orbitrap.
- important: characteristics[organism] and characteristics[material type], rows 1-21 (deposit prose) — The AP-MS rows match the structured subproject species but that species (Acyrthosiphon pisum, a pea aphid) contradicts the record's own description of HEK293T (human) cells; material type is 'tissue' on all 81 rows for a
- important: characteristics[developmental stage] and characteristics[sex], header and rows 1-81 — Both columns are unlicensed by the only declared template (ms-proteomics v1.2.0); the project declares no organism template.
- important: comment[fraction identifier] and characteristics[biological replicate], data rows 22-81 — The 12-fraction runs are annotated as fraction 1 and every row as biological replicate 1, collapsing 12 fractions x 5 samples into 60 single-fraction replicate-1 rows.
- important: comment[cleavage agent details], comment[reduction reagent], comment[alkylation reagent], comment[fractionation method], rows 1-81 — Documented trypsin, dithiothreitol, iodoacetamide and high-pH reversed-phase fractionation are all sentinels.

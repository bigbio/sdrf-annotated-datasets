# PXD010825: not ready for datasets/

**Why it is held:** The pig heart file failed the second and last independent review round: comment[modification parameters] is missing although PRIDE lists modified residues and the supplement shows palmitoylation and trimethylation, and the evidence manifest wrongly says no modifications are stated. The one-row HEK293T file (PXD010825-hek) passed review and can be promoted on its own if wanted.

The text below is the annotating agent's report from before review.

# PXD010825: annotated, REVIEW_PENDING_EXTERNAL

Top-down, label free, maXis II, DDA.
- PXD010825.sdrf.tsv: 5 rows (pig heart; NS and Azo extracts, NS SR/Mit runs 1 and 2, Azo SR/Mit). Templates ms-proteomics, vertebrates, top-down.
- PXD010825-hek.sdrf.tsv: 1 row (HEK293T ER/Mit enriched, Azo). Templates ms-proteomics, human, cell-lines, top-down. Own evidence, provenance and validation files.

Left out: Azo-CardiacTissue-SRandMit-2.baf (same size and SHA-1 as the file without -2; the deposited _2 msalign differs, so a second Azo run may exist but its raw file was not deposited).

Validation: cache-only ontology validation passes (live OLS timed out); structure, rules, reconcile and convert-openms pass.

Open items: number of pigs not stated (no biological replicate column); SR/Mit runs 1/2 treated as technical replicates (10 vs 30 kDa MWCO); targeted CID runs cannot be told apart from top-3 DDA runs; precursor tolerance, modifications and collision energy not stated.

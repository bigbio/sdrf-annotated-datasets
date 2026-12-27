# PXD006817: not ready for datasets/

**Why it is held:** blocked after repair: no source states the preparation design of the HP1a_R1/R2 runs

The text below is the annotating agent's report from before review.

# PXD006817

Status: BLOCKED (external review FAIL, upheld). No source states that HP1a_R1 and R2 are independent immunoprecipitations or how they relate to bio3/bio4, so their replicate numbers are unsupported. Strain (C57BL/6J x 129S4/SvJae, CVCL_C865) was added to the ESC rows. Must not be contributed. Unblock: authors state the preparation design.

Earlier summary: 56 rows, 44 columns; ms-proteomics 2.0.0, vertebrates 1.1.0, cell-lines 1.1.0.
FLAG-HP1 IP-MS in mouse V6.5 ESCs and pre-iPSCs; 28 immunoprecipitates, two injections each. Sample-to-run groups come from the six deposited MaxQuant summaries.
Validation: parse_sdrf (live and cache), structure, openms, rules, schema-check, manifest-coverage pass. reconcile: Trypsin/P vs "trypsin" (kept the search setting, conflict recorded); organism part "embryo" for cultured cells (developmental origin).

Open points
- 05-13-15_HP1a_R1/R2 MCN runs (4): in no MaxQuant output, no control, salt concentration not stated (not available); R1/R2 as independent IPs rests on the naming scheme plus the supplement's "two injections for each independent sample".
- Cellosaurus accession and sex are those of parental V6.5; pre-iPSC line has none.
- Alkylation/reduction not written (not stated).

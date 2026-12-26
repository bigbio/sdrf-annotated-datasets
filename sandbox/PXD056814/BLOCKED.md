# PXD056814: not ready for datasets/

**Why it is held:** held: MS1-only HDX rows need an acquisition method term the spec does not provide; SDRF also lacks a column naming the ZIP of each run (review FAIL)

The text below is the annotating agent's report from before review.

# PXD056814: annotation report

Status: REVIEW_PENDING_EXTERNAL. 116 rows x 32 columns.

## Design
- eEF1A1 (rabbit liver) and eEF1A2 (rabbit muscle), purified proteins; GDP or GTP; HDX exchange times 0.001 min ("in"), 10 s, 1 min, 5 min, 25 min, 150 min, 24 h; four technical replicates (some groups hold fewer or differently named runs, all deposited runs are listed); 2 nondeuterated MSE runs per paralog.
- Templates: ms-proteomics 2.0.0, vertebrates 1.1.0.
- Files: comment[data file] is the run folder inside the deposited ZIP, comment[archive file] the ZIP.

## Validation
parse_sdrf (live and --use_ols_cache_only) passes with warnings (no biological replicate column; two ontology checks not verifiable from cache). Structure, rules (run from the checkout, the installed copy lacks a data file), convert-openms, schema-check and manifest-coverage pass. reconcile reports organism_contradicted: a false positive from "human elongation factors" in the project description; the paper states rabbit.

## Open items
- Exchange time 150 min (DynamX export, most run names) versus 2 h (paper, record).
- KD_211130_eEF1A1_seq_07/08 sit in A2_seq.raw.zip and contain eEF1A2 peptides; annotated as eEF1A2.
- MS1-only runs carry the root acquisition term (no specific PRIDE term); corpus HDX files use "NT=MS1 only (HDX)", which fails live ontology validation.
- Cleavage agent is "unspecific cleavage" with comment[digestion enzyme] = Nepenthesin-2 (no MS term).
- Number of protein preparations, rabbit stage/sex/strain: not stated.
- Paper found by search (Novosylna et al., Nucleic Acids Res, PMC12614217, cites PXD056814); PRIDE links only the HRaDeX methods paper.

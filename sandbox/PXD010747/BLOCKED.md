# PXD010747: not ready for datasets/

**Why it is held:** Independent review failed it: no readable source says whether the file number (1-3) or letter (A-C) is the independent culture, so the biological replicate IDs and source names are unsupported.

The text below is the annotating agent's report from before review.

# PXD010747: READY_FOR_EXTERNAL_REVIEW (REVIEW_PENDING_EXTERNAL)

Human dermal fibroblasts, label-free SWATH (DIA), 2x2 design DTT x PDGF. 36 rows x 33 columns (12 cultures x 3 injections), templates ms-proteomics v2.0.0 + dia-acquisition v1.1.0.

Validation: parse_sdrf (--use_ols_cache_only) exit 0, warnings only (PRIDE parent-term check); structure OK; rules no finding; reconcile clean; schema-check and manifest-coverage pass; artifact_sha256 = digest. `convert-openms -t2` fails only on `not available` precursor tolerance.

Caveats for the reviewer (all in manifest limitations):
- The paper is not open access and could not be read (abstract only). Culture design comes from the PRIDE protocol: three biological and three technical replicates per condition.
- Number = biological replicate, letter = technical injection is inferred from the deposited table labels (1a,1b,1c ...) and a peak-area similarity check (supports it in 3 of 4 groups, ambiguous in DTT); no sentence states it. If the reviewer judges this insufficient the accession should be BLOCKED.
- Instrument: protocol says TripleTOF 6600, PRIDE field says 5600; protocol taken (conflict recorded).
- Carbamidomethyl/iodoacetamide follow the PRIDE PTM field; the 2 GB .swath search file was not read. Tolerances, collision energy, SWATH windows, reduction reagent, disease and treatment doses: not available.
- Data files are deposited as .wiff.zip and kept under those names.
Review: external reviewer pending; provenance has the annotate entry only (model unknown, identifier withheld by session policy).

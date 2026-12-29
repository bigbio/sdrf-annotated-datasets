# PXD023811: not ready for datasets/

**Why it is held:** blocked after repair: no source shows 860-A2/B2/C2 come from independent cultures

The text below is the annotating agent's report from before review.

# PXD023811

Status: BLOCKED (external review FAIL, upheld). No source states that the September 2020 RKC0860 immunoprecipitates (860-A2/B2/C2) come from cultures independent of 860-A/B/C, so biological replicates 4-6 and their source names are unsupported. The SDRF is unchanged and must not be contributed. Unblock: authors state the culture design.

Earlier summary: 24 rows, 32 columns, template ms-proteomics v2.0.0 (bacterium; no organism template applies).
Design: HA immunoprecipitation in S. aureus strains (RKC0374, 0536, 0840, 0859, 0860, 0942, 0944), PpiB and TF pulldowns with empty-vector controls, three cultures each. RKC0860 has two triplicates (A-C April 2020, A2-C2 September 2020), annotated as biological replicates 1-6.
Validation: parse_sdrf (live and cache-only), structure, convert-openms and rules pass; schema-check and manifest-coverage pass. reconcile reports cleavage agent Trypsin/P vs the record's "trypsin"; kept Trypsin/P because both MaxQuant searches used it (conflict recorded).

Open points
- RKC0860 September set as independent preparations is inferred (separate pulldown experiment, separate batch, different missed-cleavage rate); no source states it.
- Supplementary tables not downloadable (PMC browser check, journal 403).
- Precursor tolerance not written. comment[technical replicate] omitted (single injections).

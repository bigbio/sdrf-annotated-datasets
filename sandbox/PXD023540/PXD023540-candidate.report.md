# PXD023540 candidate annotation (status: BLOCKED, see BLOCKED.md)

72 rows x 48 columns: 6 fraction files x 12 TMTpro channels. 12 samples: mock, infected, infected +
camostat mesylate, infected + calpeptin (3 each). Templates: ms-proteomics 2.0.0, vertebrates 1.1.0,
cell-lines 1.1.0. Review: none (external reviewer).

## Checks
1. parse_sdrf validate-sdrf --use_ols_cache_only: passed with warnings (no comment[technical replicate];
   "study sample", "untreated", "calpeptin", "Vero E6" not in ontology; 5 checks need live OLS).
2. schema-check: valid; 1 unresolved conflict (organism).
3. manifest-coverage: all 33 valued columns covered.
4. rules (run with python -m tools from the clone): no finding.
5. artifact_sha256 equals sdrf-tools digest: dd44557c6ad610a8984198c1b4c5a9ff562970b1028a072f85a411138545543f
structure: OK. reconcile: 1 MAJOR, "record names Trypsin/Arg-C, only Trypsin declared". Kept: the wet-lab
digest is trypsin; ArgC (semi-specific) is the search setting. convert-openms was not run.

## Limitations
RAW headers not read. Fraction order taken from the A-F letters; Methods say 5 enriched fractions,
6 are deposited. No quantification in this search, so the channel map was checked on PXD023538
reporter intensities (same RAW files). The stated 50 mM inhibitor dose is implausible and not encoded.

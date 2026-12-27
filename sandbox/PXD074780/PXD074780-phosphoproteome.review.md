# Review of PXD074780-phosphoproteome.sdrf.tsv

Verdict: PASS

SHA-256: 677ea17dff523c820af339e1efae20bcea77f5030ed8e6e4f1d807f1324651bc

No blocking or important issue: the deposited FragPipe design assigns the 18 runs to samples MOCK_1-3 and BPA_1-3 with replicate 1-3, three runs each; settings agree with the deposited parameters and raw data.

## Checks

- spec_compliance: pass. parse_sdrf validate-sdrf --use_ols_cache_only exit 0 (ontology warnings only); sdrf-tools structure OK; sdrf-tools rules (run from the bundle) no finding.
- ontology_integrity: pass. sdrf-tools check: all terms verified, no label, ontology or UNIMOD mismatch. Cellosaurus CVCL_7162 re-read.
- source_evidence: pass. 18 of 18 runs: replicate and condition from the experiment_annotation.tsv and fp-manifest in HTR8_PHOS_SEARCH.zip; instrument and method IDA_50min_2023_05_11 confirmed in every .wiff; tolerances, modifications from fragger.params. MS1 range and dissociation rest on one run's mzML header.
- file_mapping: pass. 18 of 18 .wiff members of the six PHOS zips; mzML CBRn_m/TBRn_m correspond to wiff CBRn.m/TBRn.m.
- design_consistency: pass. Three replicates per condition, three runs per sample, factor mirrors treatment.
- omission_safety: pass. No unsupported demographic found; sex left not available (Cellosaurus: unspecified).
- deterministic_validation: pass. Validator, structure, rules, schema-check and manifest-coverage all succeeded.

## Findings

1. [minor] biological_replicate (record), evidence claims characteristics[biological replicate] and comment[technical replicate]: The source column is named 'replicate'; neither it nor any source read says the three samples per condition are independent cultures, or at which step the three runs of a sample were split. The manifest has no limitation or uncertainty saying so. Evidence: MOCK_Only and BPA_Only experiment_annotation.tsv. Correction: add the limitation.
2. [minor] search_settings (record), comment[precursor mass tolerance], comment[fragment mass tolerance], rows 1-18: The deposit's own sdrf.tsv files give other tolerances (precursor 40 ppm; fragment 15 ppm for MOCK, 20 ppm for BPA) and this is not recorded as a conflict. The 20 ppm from fragger.params stands. Evidence: HTR8_PHOS_SEARCH.zip MOCK_Only/sdrf.tsv and BPA_Only/sdrf.tsv against fragger.params (calibrate_mass=2).
3. [minor] sources (record), evidence manifest: sources, limitations, unavailable: A preprint of the paper exists (bioRxiv doi:10.64898/2026.03.04.709712, versions 1 and 2, Europe PMC PPR1218290) and is neither listed nor declared unavailable; the manifest says only that the publisher full text is closed. Evidence: bioRxiv details API lists v1 (2026-03-07) and v2 (2026-03-25), published as 10.1021/acs.chemrestox.6c00191. This review could not read the full text either (bioRxiv HTTP 429, Europe PMC fullTextXML HTTP 500). Correction: read it, or list it under unavailable; check its replicate statements.

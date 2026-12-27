# Review of PXD074780-proteome.sdrf.tsv

Verdict: FAIL

SHA-256: 374621854ba23db766940e227f717a476e5e99fc3ec5e92150449b80917703b3

Files, acquisition settings, treatment groups and search modifications agree with the public deposit, but no public source read establishes which SWATH runs are biological or technical replicates.

## Checks

- spec_compliance: pass. parse_sdrf validate-sdrf --use_ols_cache_only exit 0 (ontology warnings only); sdrf-tools structure OK; sdrf-tools rules (run from the bundle) no finding.
- ontology_integrity: pass. sdrf-tools check: all terms verified, no label, ontology or UNIMOD mismatch. Cellosaurus CVCL_7162 re-read.
- source_evidence: fail. 18 of 18 runs: instrument and method name confirmed in every .wiff; SWATH window edges 349.5-924.5 confirmed in one; digest, reagents and modifications supported by PRIDE and the .sne. 0 of 18 runs have a source for biological or technical replicate number.
- file_mapping: pass. 18 of 18 .wiff names are members of the six SWATH zips and match the run list recorded from the .sne; no extra or missing run.
- design_consistency: fail. Six samples of three runs rests on file-name tokens (1-3, A-C) and acquisition order only.
- omission_safety: fail. Replicate and sample identity assert more than the sources support.
- deterministic_validation: pass. Validator, structure, rules, schema-check and manifest-coverage all succeeded.

## Findings

1. [blocker] biological_replicate (unsupported-value), characteristics[biological replicate] and source name, rows 1-18: Six biological samples with replicates 1-3 per condition are inferred from file names. No public source read states that MOCK1-3 and BPA1-3 of the SWATH runs are biological replicates. Evidence: PRIDE protocols and abstract state no replicate design; SI xlsx and PDF give none for the global runs; the .sne (all gzip members searched for 'replicate') yields only BPA and MOCK condition labels. The FragPipe annotation belongs to the 2023 DDA phosphoproteome runs, a different acquisition. The si-s5 tables are targeted assays with samples 1-4, not these runs. Correction: a full-text or author statement mapping runs to samples; otherwise keep the file out of datasets/.
2. [blocker] technical_replicate (unsupported-value), comment[technical replicate] and source name, rows 1-18: A, B, C are taken to be repeat injections of one sample, from the suffix, the archive grouping and round-robin acquisition times. Evidence: No protocol, search setting or publication text read says so; an archive named 'MOCK1_All_REP' does not say what kind of replicate. Correction: as above.
3. [minor] sources (record), evidence claim characteristics[biological replicate], source si-s5: si-s5 is cited as treating MOCKn/BPAn as separate samples, but it reports other experiments (targeted, MOCK1-4 and BPA1-4 in HTR-8). Evidence: tx6c00191_si_005.xlsx headers: Intensity MOCK1-4, BPA1-4. It does not support replicate numbering of the SWATH runs.
4. [minor] sources (record), evidence manifest: sources, limitations, unavailable: A preprint of the paper exists (bioRxiv doi:10.64898/2026.03.04.709712, versions 1 and 2, Europe PMC PPR1218290) and is neither listed nor declared unavailable; the manifest says only that the publisher full text is closed. Evidence: bioRxiv details API lists v1 (2026-03-07) and v2 (2026-03-25), published as 10.1021/acs.chemrestox.6c00191. This review could not read the full text either (bioRxiv HTTP 429, Europe PMC fullTextXML HTTP 500). Correction: read it, or list it under unavailable; check its replicate statements.

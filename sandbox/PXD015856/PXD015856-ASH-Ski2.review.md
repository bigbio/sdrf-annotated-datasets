# Independent review: PXD015856-ASH-Ski2.sdrf.tsv

Verdict: **PASS**
Artifact SHA-256: `4a0ba3887e40c06f425bb6989d328e46d27a778e9e5f829a4a6a284c002c19a1`

No blocking or important finding. The deposit is not fully covered (Flam_17), so sandbox only.

## Checks

- spec_compliance: pass. parse_sdrf validate-sdrf (ms-proteomics) passes with live ontology lookup and with cache only; only warning is the absent technical replicate column. sdrf-tools structure OK.
- ontology_integrity: pass. sdrf-tools check: all terms verified, 0 hallucinated, 0 label mismatches, 0 UNIMOD swaps. The one wrong-ontology flag is PRIDE:0000590 (HCD), the term widely used in this repository.
- source_evidence: pass. Reviewer re-counted spectra in all deposited X!Tandem results. Even runs Flam_02-16 carry 229-327 ASH-Ski2 spectra, odd runs 13-19. Of the 70 possible 4+4 nuclease splits, Flam_02,06,10,14 reproduces Table S4 best (median absolute difference 3.6 points, next split 10.3). The native N-terminal peptide MLFVIRPGR, which an N-terminally tagged construct cannot give, occurs only in Flam_10,12,14,16. Instrument, HCD, collision energy 27, tolerances 10 ppm / 0.02 Da and modification settings were confirmed on every run of this SDRF. Europe PMC supplementaryFiles retried once (HTTP 500); the supplement read from the PMC open-access copy. No disagreement contradicts an SDRF value.
- file_mapping: pass. 16 data files all exist in the PRIDE file list, no duplicates. Across both SDRFs 52 of 53 mzXML files are covered; Flam_17.mzXML is declared as left out.
- design_consistency: pass. Counts match the paper: 4 untreated, 4 nuclease-treated, 8 control runs; both tag orientations. Factor values mirror the characteristics row by row. Assignments are reconstructions from public deposited data, not a published run table.
- omission_safety: pass. No demographic or unsupported sample value found. Control nuclease state is kept 'not available'; the search contaminant database gives no nuclease-enzyme entry that would settle it.
- deterministic_validation: pass. validate-sdrf rc 0; structure OK; check as above; score 95/100; rules: no finding; schema-check valid; manifest-coverage complete.

## Are the run-to-sample assignments established?

Bait versus control follows directly from the deposited search results. Nuclease state and tag side are reconstructions from those results, checked against published values. The reviewer reproduced them and judges them established by public evidence, not invented. Replicate numbers are order labels for separate assays. An author run table would still be the better source.

## Findings

1. **minor** (file_mapping, other) at data file Flam_17.mzXML (no row). One deposited run is not annotated. It is declared as a blocker, and the file stays in sandbox; it cannot move to datasets/ until the run is identified or confirmed as not a study sample. Evidence: PRIDE file list has 53 mzXML files, the two SDRFs cover 52. Flam_17 has a run length of about 50 min against about 90 min for Flam_01-16.
2. **minor** (source_conflict, record) at evidence manifest: no uncertainties list (source name, biological replicate, bait, nuclease treatment, factor values). These design columns are reconstructed from the deposited search results and run names, but none is listed under uncertainties. Correction: add one uncertainties entry per column with candidate sources. Evidence: gather-context source order: reconstruction from result tables and file names is recorded under uncertainties. Only limitations mention the inference.
3. **minor** (acquisition, record) at evidence manifest claims diss and ce. The claims rest on two sampled files. Correction: cite per-run coverage. Evidence: Reviewer range reads of all runs in this SDRF show only HCD and collision energy 27.0, so the values stand.
4. **minor** (evidence_record, record) at evidence manifest claims label, ver, tool, tmpl. The label claim value (NT=label free sample;AC=MS:1002038) differs from the SDRF cell (label free sample); the version, tool and template claims cite PRIDE, which says nothing about them. Evidence: Compared claim values and sources with the SDRF and the PRIDE project record.
5. **minor** (nuclease_treatment, spec-format) at characteristics[nuclease treatment] and factor value[nuclease treatment], untreated bait rows. The bare word 'none' is flagged by sdrf-tools score. Correction: consider an explicit phrase such as 'no nuclease treatment'; 'not available' would be wrong here. Evidence: sdrf-tools score consistency issue.
6. **minor** (biological_replicate, design-structure) at characteristics[biological replicate] all rows. Numbers are ordinals in lane or run order over separate pull-down assays. The paper states triplicate or quadruplicate assays but not independent cultures or extracts, and no published number-to-run table exists. They must not be read as pairing across conditions. Evidence: Methods, pull-down: 'performed in triplicate with clarified whole-cells extract'; Proteomic analysis: replicate counts per bait and controls.

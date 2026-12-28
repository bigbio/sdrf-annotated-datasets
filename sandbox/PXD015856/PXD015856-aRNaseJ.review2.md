# Second adversarial review: PXD015856-aRNaseJ.sdrf.tsv

Verdict: **FAIL**

Artifact SHA-256: `74da7c20cba6b9b073865c463879942e870d3f2a5a8ebe204283979483a8891f`

FAIL on one point of form: HCD carries an accession the specification forbids. Bait, control, nuclease, lane and fraction assignments are reconstructions that the deposited results support and the manifest declares as such; none was found invented.

## Findings

1. **important** (dissociation_method, spec-format) - comment[dissociation method], all 36 rows
   HCD is encoded as NT=HCD;AC=PRIDE:0000590. The SDRF-Proteomics specification says not to use PRIDE:0000590 for HCD. Correction: NT=beam-type collision-induced dissociation;AC=MS:1000422 or NT=HCD;AC=MS:1000422, with the claim 'diss' updated to match.
   Evidence: Specification README, note under 'Sample Preparation and Fragmentation': 'Do not use PRIDE:0000590 or MS:1002481'. sdrf-tools check: Wrong ontology 1 (PRIDE where MS is expected), status ISSUES FOUND, exit 1. The fact itself (HCD) is correct: all 36 runs.

2. **minor** (evidence_record, record) - evidence manifest claim nuc
   The claim says serum albumin is high only in P3, P7, P11. Control lane P8 also carries albumin spectra (14, against 24-36 in P3, P7, P11 and 0-4 elsewhere). The nuclease assignment does not depend on it.
   Evidence: Recount of the deposited X!Tandem results, A+B+C per lane.

3. **minor** (nuclease_treatment, spec-format) - characteristics[nuclease treatment] and factor value[nuclease treatment], rows of lanes P2, P6, P10
   'none' is read by sdrf-tools score as a stand-in for 'not available'. A phrase such as 'untreated' states the same fact without ambiguity (already noted in limitations).
   Evidence: sdrf-tools score, consistency section.

## Checks

- spec_compliance: fail. parse_sdrf validate-sdrf (ms-proteomics) passes with warnings and structure passes, but comment[dissociation method] uses PRIDE:0000590, which the specification says not to use.
- ontology_integrity: fail. sdrf-tools check: 13 terms verified, 1 from the wrong ontology (PRIDE:0000590). No label mismatch or UNIMOD swap.
- source_evidence: pass. 36/36 runs: HCD and 27 NCE in MS2 scan records, Q Exactive in headers, identical X!Tandem input parameters (10 ppm, 0.02 Da, [RK]|{P}, listed modifications). Spectra recounted per lane: aRNase J 340-452 in six lanes and 1-7 in six. Of all 20 ways to pick three untreated lanes among the six bait lanes, P2/P6/P10 fits the Table S3 nuclease effects best (mean absolute difference 9 percentage points; next 17), with and without total-spectrum normalisation. Source file digests match. The Europe PMC supplementary endpoint timed out on retry; the supplement was read from the other copy.
- file_mapping: pass. 36 distinct data files, all in the deposit; the other 17 mzXML files are Flam_01-17, outside this analysis. Flam_17 is unassigned and recorded as a blocker.
- design_consistency: pass. 12 lanes by 3 fractions; 6 control and 3+3 bait pull-downs as in Table S3; factors mirror characteristics. Replicate ordinals and the three-fraction reading against 'one piece' in the paper are declared as uncertainties.
- omission_safety: pass. Control nuclease state is not available; no technical replicate, strain or reagent value is asserted without a source.
- deterministic_validation: pass. All commands ran: validate-sdrf exit 0, structure exit 0, rules no finding, score 95, schema-check valid, manifest-coverage all 20 columns, digest as frozen; check exit 1 (the finding above).

## Run-to-sample assignments

No run-to-sample table is published. Lane and fraction come from the run names; bait against control and untreated against nuclease-treated come from the protein content of the deposited search results, checked against Table S3. These are inferences, not author statements, and the manifest says so. The dataset stays in sandbox because Flam_17.mzXML is unassigned.

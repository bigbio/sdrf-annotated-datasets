# PXD061059 annotation report

**Dataset:** A novel nuclear RNA export pathway in the human testis – NXT2 is key player and azoospermia candidate gene

**Review gate:** APPROVED for sha256 `d0629c0862f92310aba6e619b38283ac31fa03e14b48b97ba6ee575a3cc3437d`; independent fresh-context reviewer (`independent-hook-agent`), review report `annotations/PXD061059.review.json` (copy of `scratchpad/PXD061059/review-report-1.json`).

## Outputs

- `annotations/PXD061059.sdrf.tsv`: 15 rows x 31 columns; 15 data files; 15 sources
- Evidence manifest: `annotations/PXD061059.evidence.json` (16 claims, 7 sources); local evidence in `annotations/evidence/PXD061059/`
- Validation log: `annotations/PXD061059.validation.txt` (all rounds; the last round matches the current hash)
- Templates: NT=human;VV=v1.1.0, NT=ms-proteomics;VV=v1.1.0

## Sample groups (factor values: rows)

- NXT2: 3
- NXF3: 3
- NXT1: 3
- rabbit IgG isotype control: 3
- mouse IgG isotype control: 3

## Key evidence

- **characteristics[organism] rows 1-15**: Homo sapiens
- **characteristics[organism part] rows 1-15**: testis
- **characteristics[developmental stage] rows 1-15**: adult
- **characteristics[sex] rows 1-15**: male
- **characteristics[enrichment process] rows 1-15**: immunoprecipitation
- **characteristics[pooled sample] rows 1-15**: not pooled / pooled
- **comment[proteomics data acquisition method], comment[dissociation method], comment[ms1 scan range] rows 1-15**: DDA; HCD; 350-1750 m/z
- **comment[cleavage agent details] rows 1-15**: NT=Trypsin;AC=MS:1001251 (INFERRED)
- **comment[modification parameters] rows 1-15**: not available
- **comment[label] rows 1-15**: label free sample
- **comment[technical replicate], comment[fraction identifier] rows 1-15**: 1; 1
- **comment[sdrf version], comment[sdrf annotation tool], comment[sdrf template]**: v1.1.0; manual curation; ms-proteomics/human v1.1.0
- **source name, characteristics[individual], characteristics[biological replicate], characteristics[bait], factor value[bait], characteristics[disease] rows 1-15**: testis lysate 1 (donor1): NXT2 x3, NXF3 x3, NXT1 x3, rabbit IgG x3, mouse IgG x3; disease normal
- **comment[instrument] rows 1-15**: NT=Orbitrap Fusion Lumos;AC=MS:1002732
- **comment[data file] all rows**: every RAW file of the deposit, one row each
- **comment[alkylation reagent] all rows**: NT=Iodoacetamide (IAA);AC=PRIDE:0000599

## Validation

Last round of `parse_sdrf validate-sdrf` (bare template names), `sdrf-tools structure`, `sdrf-tools reconcile` and `parse_sdrf convert-openms -t2`; full output in the validation log. `schema-check` and `manifest-coverage` pass.

## Values left as `not available`

- `characteristics[age]`
- `characteristics[ancestry category]`
- `comment[modification parameters]`

## Remaining minor review findings

- comment[cleavage agent details], rows 1-15: NT=Trypsin;AC=MS:1001251 is inferred from the 2020 sibling deposit PXD017772 (same lab/facility), not stated for this dataset in PRIDE, the paper, or PXD052904. Correction criterion: keep only if accepted as facility-standard inference; replace with the stated enzyme if the authors/search output document a different one.
- file (all rows): FAIMS interface with compensation voltages -50 V and -70 V is not captured. Correction criterion: optionally add a comment column recording the FAIMS CVs per run.
- file (missing columns): Recommended characteristics[cell type] (and precursor/fragment mass tolerance) absent. Correction criterion: optionally add characteristics[cell type] = 'not applicable' (whole-tissue lysate); tolerances only if a source states them.
- characteristics[enrichment process], rows 1-15: 'immunoprecipitation' is not a descendant of EFO:0009090 (warning-level template expectation). Correction criterion: acceptable as is; switch if a PRIDE/EFO child term for immunoprecipitation/affinity purification becomes available.
- annotations/PXD061059.evidence.json claims[characteristics[pooled sample]] and sources[ols]: Manifest claim value 'not pooled / pooled' and the lysate 3 pooled OA statement (and HP:0011962 in the ols source) describe samples not in this SDRF; every SDRF row is 'not pooled', 'normal'. Correction criterion: restate the claim as 'not pooled' (lysate 1, single donor) and drop references to lysate 3/HP:0011962.
- characteristics[sex] / characteristics[disease], rows 1-15: Lysate 1 donor is a transgender person under hormonal treatment with full spermatogenesis; 'male' (biological sex per TERMS.tsv) and 'normal' are defensible but the hormonal-treatment context is only in the manifest. Correction criterion: none required; optionally record treatment context in a free-text comment.

## Limitations / open items

- The digestion enzyme is not stated in PRIDE, the paper or the deposited .msf files (spectrum export only). Trypsin is INFERRED from the same lab's PXD017772 deposit, which states that Dynabeads IP samples are digested with trypsin by the Turku Proteomics Facility standard protocol; comment[cleavage agent details] does not permit 'not available'.
- No search parameters (modifications, tolerances) are deposited or described (Mascot via PD); comment[modification parameters] is 'not available' and tolerance columns are omitted. Reduction reagent not described (column omitted); alkylation reagent IAA rests on the PRIDE identifiedPTMs entry MOD:00397.
- Donor age and ancestry are not reported; 'not available'. Lysates 1 and 2 come from transgender persons with full spermatogenesis under hormonal treatment; characteristics[sex] 'male' records the biological sex of the testis donor.
- characteristics[biological replicate] numbers the independent pulldowns from the same lysate (the paper calls them independent replicates); they are not different donors.
- The FAIMS interface (CV -50 V and -70 V) used for these runs is not captured in a dedicated column.
- characteristics[enrichment process] 'immunoprecipitation' (CHMO:0001691) is not under EFO:0009090 (template warning-level expectation); no closer child term exists for antibody pulldown.

Nothing committed or contributed. Community contribution (`/sdrf-skills:sdrf-contribute PXD061059`) is possible once the gate shows APPROVED.

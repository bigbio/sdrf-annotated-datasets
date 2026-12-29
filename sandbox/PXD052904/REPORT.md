# PXD052904 annotation report

**Dataset:** A novel nuclear RNA export pathway in the human testis – NXT2 is key player and azoospermia candidate gene

**Review gate:** APPROVED for sha256 `6d68368cb7c59964543d65230e7ee3ceb4f70511d2d098bfece468a8eab26329`; independent fresh-context reviewer (`independent-hook-agent`), review report `annotations/PXD052904.review.json` (copy of `scratchpad/PXD052904/review-report-2.json`).

## Outputs

- `annotations/PXD052904.sdrf.tsv`: 6 rows x 32 columns; 6 data files; 6 sources
- Evidence manifest: `annotations/PXD052904.evidence.json` (18 claims, 7 sources); local evidence in `annotations/evidence/PXD052904/`
- Validation log: `annotations/PXD052904.validation.txt` (all rounds; the last round matches the current hash)
- Templates: NT=human;VV=v1.1.0, NT=ms-proteomics;VV=v1.1.0

## Sample groups (factor values: rows)

- IgG isotype control | normal: 2
- NXT2 | normal: 3
- NXT2 | obstructive azoospermia: 1

## Key evidence

- **characteristics[organism] rows 1-6**: Homo sapiens
- **characteristics[organism part] rows 1-6**: testis
- **characteristics[developmental stage] rows 1-6**: adult
- **characteristics[sex] rows 1-6**: male
- **characteristics[enrichment process] rows 1-6**: immunoprecipitation
- **characteristics[pooled sample] rows 1-6**: not pooled / pooled
- **comment[proteomics data acquisition method], comment[dissociation method], comment[ms1 scan range] rows 1-6**: DDA; HCD; 350-1750 m/z
- **comment[cleavage agent details] rows 1-6**: NT=Trypsin;AC=MS:1001251 (INFERRED)
- **comment[modification parameters] rows 1-6**: not available
- **comment[label] rows 1-6**: label free sample
- **comment[technical replicate], comment[fraction identifier] rows 1-6**: 1; 1
- **comment[sdrf version], comment[sdrf annotation tool], comment[sdrf template]**: v1.1.0; manual curation; ms-proteomics/human v1.1.0
- **source name, characteristics[individual], characteristics[biological replicate], characteristics[bait], factor value[bait], characteristics[disease] rows 1-5**: testis lysate 2 (donor2): IgG isotype control x2 (231208_IgG_1/2), NXT2 x3 (231208_NXT2_1-3); disease normal
- **source name, characteristics[individual], characteristics[pooled sample], characteristics[disease], characteristics[bait] row 6**: 231208_NXT2_4 = NXT2 pulldown of lysate 3 (pooled, obstructive azoospermia)
- **comment[instrument] rows 1-6**: NT=Q Exactive HF;AC=MS:1002523
- **comment[data file] all rows**: every RAW file of the deposit, one row each
- **comment[alkylation reagent] all rows**: NT=Iodoacetamide (IAA);AC=PRIDE:0000599
- **factor value[disease] rows 1-6; characteristics[biological replicate] row 6**: normal (lysate 2) / obstructive azoospermia (pooled lysate 3); row 6 biological replicate 'pooled'

## Validation

Last round of `parse_sdrf validate-sdrf` (bare template names), `sdrf-tools structure`, `sdrf-tools reconcile` and `parse_sdrf convert-openms -t2`; full output in the validation log. `schema-check` and `manifest-coverage` pass.

## Values left as `not available`

- `characteristics[age]`
- `characteristics[ancestry category]`
- `comment[modification parameters]`

## Remaining minor review findings

- comment[cleavage agent details] rows 1-6: Trypsin is inferred from a different deposit (PXD017772, same lab and facility), not stated for this dataset. Correction criterion: keep only while no dataset-specific source exists; replace if the submitters, facility protocol or a search result for PXD052904 names the enzyme.
- comment[alkylation reagent] rows 1-6: Iodoacetamide rests only on the PRIDE identifiedPTMs entry MOD:00397, not on a described alkylation step. Correction criterion: acceptable as is; switch to 'not available' if MOD:00397 is shown to be a submission-form default rather than a searched modification.
- characteristics[disease] / factor value[disease] row 6: Supplementary Data 5 labels the lysate-3 column 'Abundance_NXT2_NOA' (non-obstructive) while Methods and Results state obstructive azoospermia with HP:0011962. The SDRF follows the text, which is the better-supported reading. Correction criterion: none required; mention the discrepancy if the producer writes curator notes.
- row 6 (231208_NXT2_4): Mapping of 231208_NXT2_4 to pooled lysate 3 is by elimination (no explicit file map), and the obstructive-azoospermia condition has n=1 with no matched lysate-3 IgG control, so disease is confounded with lysate/donor. Correction criterion: no change required; the limitation is already recorded in the manifest.
- characteristics[enrichment process] rows 1-6: CHMO:0001691 immunoprecipitation is not a descendant of EFO:0009090 as TERMS.tsv expects; no EFO/PRIDE child term covers antibody pulldown. Correction criterion: replace if a suitable EFO:0009090 descendant becomes available.
- characteristics[bait] / factor value[bait]: characteristics[bait] is not defined in TERMS.tsv or any template; it is a valid custom column but free-text. Correction criterion: optional - none required for approval.

## Limitations / open items

- The digestion enzyme is not stated in PRIDE, the paper or the deposited .msf files (spectrum export only). Trypsin is INFERRED from the same lab's PXD017772 deposit, which states that Dynabeads IP samples are digested with trypsin by the Turku Proteomics Facility standard protocol; comment[cleavage agent details] does not permit 'not available'.
- No search parameters (modifications, tolerances) are deposited or described (Mascot via PD); comment[modification parameters] is 'not available' and tolerance columns are omitted. Reduction reagent not described (column omitted); alkylation reagent IAA rests on the PRIDE identifiedPTMs entry MOD:00397.
- Donor age and ancestry are not reported; 'not available'. Lysates 1 and 2 come from transgender persons with full spermatogenesis under hormonal treatment; characteristics[sex] 'male' records the biological sex of the testis donor.
- characteristics[biological replicate] numbers the independent pulldowns from the same lysate (the paper calls them independent replicates); they are not different donors.
- Row 6 (231208_NXT2_4) is assigned to the pooled obstructive-azoospermia lysate 3 by elimination (Supplementary Data 5 column is named 'Abundance_NXT2_NOA', while Methods say obstructive azoospermia, HP:0011962); the deposit has no explicit file map.
- characteristics[enrichment process] 'immunoprecipitation' (CHMO:0001691) is not under EFO:0009090 (template warning-level expectation); no closer child term exists for antibody pulldown.
- Row 6 age is 'not available' rather than 'pooled': parse_sdrf validate-sdrf (human template) rejects 'pooled' in characteristics[age] with a pattern error.

Nothing committed or contributed. Community contribution (`/sdrf-skills:sdrf-contribute PXD052904`) is possible once the gate shows APPROVED.

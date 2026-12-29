# BLOCKED: IPX0010995000 (PXD060490)

The SDRF maps all 13 digitised DDA-PASEF runs (12 deposited `.d.zip` archives plus the
nested `Exp193971…Slot1-24` run inside `Exp193968…Slot1-21_1_1535.d.zip`), but the
deposit does not contain the sample-name → run map.

The deposited quantitative table (`search files.xlsx`) names 12 samples as
`HA_1..3`, `HFD_1..3`, `HS_1..3`, `NFD_2..4` (four groups: adenosine, high-fat diet,
semaglutide, normal-fat diet), while the 12 archives are identified only by experiment
id (`Exp193957` … `Exp193974`) and their `SampleInfo.xml` carries no sample name.
No file, sheet or protocol in the deposit links the two naming schemes, so
`factor value[sample group]` and the group/arm assignment are `not available`.

Consequences:
- No experimental comparison is encoded; the file is sandbox-level.
- `characteristics[biological replicate]` numbers the 13 runs 1..13 (no replicate map).
- `comment[cleavage agent details]` uses the only sentinel the column permits
  (`not applicable`); no digestion enzyme is documented.
- Modifications and mass tolerances are not documented (no search-parameter file).

Validation: `parse_sdrf validate-sdrf` (ms-proteomics + vertebrates, OLS cache) exit 0;
`sdrf-tools structure` OK; `sdrf-tools reconcile` exit 0; evidence manifest schema-valid
and covers every valued column. Independent review failed on the unresolved group
assignment (design), which is why this file stays in `sandbox/`.

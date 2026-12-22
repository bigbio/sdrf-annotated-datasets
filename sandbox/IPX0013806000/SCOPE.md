# IPX0013806000 — annotation scope

- **Accession:** IPX0013806000 / PXD069474 (iProX, 1 subproject IPX0013806001)
- **Title:** Hepatic LONP1 Overexpression Ameliorates Hepatic Steatosis and Fibrosis in mice
- **Publication:** J Hepatol 2026;84(3), doi 10.1016/j.jhep.2025.10.024, PMID 41177405 (subscription only; no PMCID)
- **Deposit size:** ~18.75 GB (6 Bruker `.d.zip` raws + 1 GB `Results.zip` of DIA-NN output)
- **Status:** ANNOTATED — `datasets/IPX0013806000/IPX0013806000.sdrf.tsv`, 6 rows x 40 columns
- **sha256:** `e0e11e0a3f947e7e77c7d2e1bcab4eb7d79d458a8d2a29c9f61282990b82f19d`
- **Templates:** `ms-proteomics@1.1.0` + `vertebrates@1.1.0` + `dia-acquisition@1.1.0`
- **Validation:** `parse_sdrf validate-sdrf` exit 0 (warnings only); `sdrf-tools structure` OK; `sdrf-tools check --offline` CLEAN; pinned-1.1.0 SchemaRegistry 0 errors; `schema-check` and `manifest-coverage` exit 0.
- **Review:** tracked in the review gate; the independent reviewer is dispatched by the orchestrator. This producer does not approve its own artifact.

## Why these templates

| template | reason |
|---|---|
| `ms-proteomics` | bottom-up shotgun LC-MS/MS proteomics |
| `vertebrates` | *Mus musculus* (NCBI TaxID 10090); mice are not `human` |
| `dia-acquisition` | dia-PASEF, `Mode_ScanMode = 9` in the deposited Bruker method; PRIDE:0000450 |

No `cell-lines` (liver tissue, not a line), no `clinical-metadata`/`oncology-metadata` (animal study), no multiplexing (record: "The project did not do TMT labeling.").

## Design

Six mouse livers, 3 + 3:

| arm | treatment | n | files |
|---|---|---|---|
| control | AAV-3×flag, CDAHFD 8 weeks | 3 | `XC03069DA_CTRL1/2/3_*` |
| LONP1 overexpression | AAV-TBG-Lonp1, CDAHFD 8 weeks | 3 | `XC03069DA_LONP1_OE1/2/3_*` |

`factor value[treatment]` mirrors `characteristics[treatment]` cell for cell. Both arms are CDAHFD-fed MASH mice, so `characteristics[disease] = metabolic dysfunction-associated steatohepatitis` (MONDO:0007027) is on all six rows — the control arm is a vector control, not a healthy control.

## Key non-obvious decisions

1. **Instrument = `MS:1003230` timsTOF Pro 2**, taken from the raw (`analysis.tdf` `GlobalMetadata InstrumentName`), not from the PROXI/iProX dropdown (`timsTOF Pro`, MS:1003005). The record prose also says "timsTOF Pro 2".
2. **DIA window edges are measured, not nominal.** `diaSettings.diasqlite::DiaWindowsSpecification` (65 rows: 1 MS1 + 64 diaPASEF windows, `IsolationWidth = 7.000000`, `IsolationOverlap = 0.000000`) gives centres 404.5207673090822 … 845.5207673090822. Outer edges = centre ± 3.5 → **401.0207673090822 / 849.0207673090822**. The consecutive-centre identity `next = mz + (w_i + w_next)/2` holds exactly for all 63 steps (7.0 = (7.0+7.0)/2). The lower edge is independently corroborated by the method polygon corner `Mass = 401.0207673090822`. Not 400/850 (the rounded prose), not the MS1 300–1500 range.
3. **Dissociation = beam-type CID (`MS:1000422`)** on all six rows. An earlier draft used `MS:1000133` from the method's `MSMSAuto_FragmentationMode = 0` and the `analysis.tdf` enum `0:CID;1:ETD`; that is a vendor *label*, not a PSI-MS mapping. The same property table shows Bruker's own vocabulary — `1:MS/MS (isCID)`, `5:MS-MS/MS (bbCID)`, `6:MS/MS (Pasef)`, `9:dia-PASEF` — in which "CID" is collision-cell activation; this method is `Mode_ScanMode = 9`, and the applied activation is the collision-cell ramp `Energy_Ramping_Collision_Energy_StartEnd = [20, 59]` eV. A timsTOF has no ion trap, so `MS:1000133` (generic collisional excitation) cannot describe it and `MS:1000422` (beam-type collision cell) is the process. Sibling files in this batch and the blocked-then-repaired IPX0012547000 all use `MS:1000422`.
4. **Modifications:** Carbamidomethyl C Fixed is search-side evidenced — `report-first-pass.pr_matrix.tsv` `Modified.Sequence` carries 15,669 `(UniMod:4)` tokens over 66,906 precursors and **no** other UNIMOD token (so no oxidation was searched). Met-loss (`UNIMOD:765`, protein N-term, fixed) comes from the record prose "Excision on N-term Met … specified as fixed modification"; DIA-NN does this as sequence pre-treatment so it leaves no token.
5. **`comment[collision energy] = not available`** — the deposit defines a mobility-dependent ramp (20–59 eV), not stepped CE; `DiaWindowsSpecification.CollisionEnergy` is NULL.
6. **Tolerances `not available`** — DIA-NN auto-optimised mass accuracy (17.03 ppm MS1); a measured accuracy is not a configured tolerance.

## Known limitations

- **Limitations.** PRIDE 404 (iProX-only); the paper is paywalled (J Hepatol 2026;84(3), PMID
  41177405, no PMCID) so protocol values come from the deposited prose and raws; `parse_sdrf
  convert-openms` rejects the legal `not available` tolerances; `sdrf-tools reconcile` emits four
  findings that are false positives, each quoted from the record text (a "disease on control runs"
  hit where CTRL is the AAV vector, two cleavage-agent regex hits on prose, and a TMT hit on a
  section heading while the body says the project did no TMT labelling). All six `.d.zip` archives
  were opened and their DIA ladders are identical.

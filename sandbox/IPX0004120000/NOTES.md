# IPX0004120000 / PXD031858 — annotator notes (tranche 2)

**Status: ANNOTATED, REVIEW_PENDING.** One SDRF: `datasets/IPX0004120000/IPX0004120000.sdrf.tsv`,
2 rows x 45 cols, ms-proteomics@1.1.0 + human@1.1.0 + cell-lines@1.1.0, sha256
`6e39f5f50ce205d1c862797dd1ac23c1878d0138571e66321b63b3e4295822dc`.

## One file, not two

Two subprojects, both with files:

- IPX0004120001: `P20210602674_CONTROL_Slot1-35_1_1951.d.zip` (7434.24 MB) + `txt.zip` + XML
- IPX0004120004: `P20210602674_INHBITOR_Slot1-36_1_1952.d.zip` (10496.00 MB) + `txt.zip` + XML

The vendor raws are **distinct runs of one acquisition** (same instrument MS:1003005, same
species, same publication, same contact and ModificationList, adjacent plate slots 35/36 and
run counters 1951/1952 from plate `P20210602674`, one operator session 2021-07-14). The two
`txt.zip` SEARCH deposits are **the same archive**: both 141,871,587 bytes and the
IPX0004120004 copy is byte-identical to the IPX0004120001 copy at offsets 0-4095 and
141,869,539-141,871,586; that archive's `summary.txt` already lists BOTH raws. So the
subprojects do not double-cover a raw file, and there is no second acquisition — one SDRF,
two rows. A `-IPX0004120004` split would have duplicated one acquisition's declaration.

## Evidence chain that mattered

- `txt.zip` (141 MB, assembled from 68 HTTP-Range chunks off `download.iprox.cn`, testzip clean)
  is a MaxQuant 1.6.14.0 txt output: `summary.txt` (Enzyme Trypsin/P, Specific, missed
  cleavages 2; Variable Ox(M)+Acetyl(Protein N-term); Fixed Carbamidomethyl(C); Multiplicity 1;
  LC-MS run type TIMS-DDA; the two raws), `parameters.txt` (per-analyzer tolerances),
  `msms.txt` (80,081 PSMs; Fragmentation = HCD for all; Mass analyzer = TOF for all).
- Raw `.d.zip` bundles were enumerated from their zip central directory over Range (118
  members). Small DEFLATE members were then read **by absolute offset** and inflated locally:
  `1951.m/microTOFQImpacTemAcquisition.method` (Bruker otofControl XML: configuration
  `timsTOF_Pro`, `MSMS_Pasef_NumRampsPerCycle 8`, `Energy_Ramping_Collision_Energy_StartEnd
  20.0/59.0`), `1951.m/hystar.method` (nanoElute, 60 min, tip_25_75_1.9, 0.30 uL/min, oven 60 C),
  `SampleInfo.xml` (`MS_Method = DDA PASEF-standard_0.94sec_cycletime_1500v_moderate_0.75_1.35_10K.m`,
  Slot1:35, SampleType Sample).
- Paper PMC9115554 for the wet-lab protocol (trypsin, DTT, DMEM, 50 uM ERAP1-IN-1 72 h) and for
  the "immunopeptidome" claim — which the deposited workflow does **not** implement (whole-cell
  tryptic digest, no MHC enrichment), so `immunopeptidomics@1.0.0` was not used.

## Values a reviewer will probe

- `comment[fragment mass tolerance] = 0.05 Da` (applied TOF tolerance) although paper/record say
  20 ppm.
- `comment[collision energy] = 20 eV;59 eV` = endpoints of the raw CE ramp.
- `characteristics[disease] = hepatoblastoma` (Cellosaurus CVCL_L855), not HBV infection.
- Free-text `characteristics[treatment]` (`untreated`, `ERAP1-IN-1 50 uM`).
- `sdrf-tools reconcile` exits 1 (`cleavage_agent_unsupported`) because the iProX prose never
  names the enzyme; the deposited `summary.txt` does (Trypsin/P). False positive.

Full reasoning: `annotations/iprox-liang/scratchpad/IPX0004120000/IPX0004120000.report.md`
(manifest: `IPX0004120000.evidence.json`, validation log: `IPX0004120000.validation.txt`).

## Validation

pinned 1.1.0 SchemaRegistry 0 errors / 16 ontology warnings; `parse_sdrf validate-sdrf` exit 0
(warnings only); `structure` OK; `check --offline` CLEAN; `convert-openms -t2` SUCCESS; repo CI
`[OK]`; `schema-check` valid; `manifest-coverage` exit 0 (31 columns).

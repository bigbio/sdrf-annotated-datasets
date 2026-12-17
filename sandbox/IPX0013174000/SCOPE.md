# SCOPE — IPX0013174000 / PXD067862 (Zebrafish head, P. gingivalis OMVs, Astral DIA)

Status: ANNOTATED — reviewed and approved under a hash-bound receipt
(`independent-IPX0013174000`).

## Deposit

- iProX IPX0013174000, one subproject IPX0013174001, ProteomeXchange PXD067862
  (PROXI: hosted by iProX, "Unsupported dataset by repository"; PRIDE v3 API 404).
- Title: "Zebrafish Study Provides Evidence for *Porphyromonas gingivalis* Outer Membrane
  Vesicles Eliciting Alzheimer's Disease-Like Pathologies".
- Guo J, Lin K, Liang R, Jiang L, He X, Chen J, Zheng M. Front Cell Infect Microbiol
  2026;16:1761068. PMID 41868145, doi:10.3389/fcimb.2026.1761068, PMC13002584 (open access).
- 6 Thermo `.raw` (2.65-2.83 GB each, 16.83 GB total) + `ref.txt` (Spectronaut protein-group
  report) + `IPX0013174001.xml`. One subproject, Orbitrap Astral, Vanquish Neo, 8-min DIA.

## Templates

- `ms-proteomics@1.1.0` — technology layer.
- `vertebrates@1.1.0` — organism layer for *Danio rerio* (exclusive with human/invertebrates).
- `dia-acquisition@1.1.0` — DIA acquisition (the deposit's own method is DIA).
- `clinical-metadata@1.0.0` — declares `characteristics[phenotype]` (all rows `not available`;
  the sentinel is mirrored by `factor value[phenotype]`).
No `cell-lines` (tissue), no oncology layer, no `single-cell`.

## What the SDRF says (6 rows x 45 columns)

- Two arms of three biological replicates: `zf_head_PBS_1..3` (files `Hi13GJB_C_*`) and
  `zf_head_OMV_1..3` (files `Hi13GJB_T_*`), one label-free DIA run each, fraction 1.
- organism `Danio rerio`, organism part `head` (UBERON:0000033), material type `tissue`,
  developmental stage `Danio rerio larval stage` (EFO:0007695), pooled `pooled`
  (~50 larvae per replicate), disease `normal` (PBS arm) / `Alzheimer disease`
  (OMV arm), treatment `PBS` / `P. gingivalis outer membrane vesicles`.
- instrument `Orbitrap Astral` (MS:1003378), acquisition DIA (PRIDE:0000450),
  dissociation `MS:1000422` (beam-type CID = HCD cell), collision energy `25% NCE`,
  cleavage `Trypsin/P` (MS:1001313), reduction TCEP (PRIDE:0000609), alkylation IAA
  (PRIDE:0000599), mods CAM C fixed (UNIMOD:4) + Ox M variable (UNIMOD:35) +
  Acetyl protein N-term variable (UNIMOD:1).
- DIA ladder from the deposited method's Mass List Table: 300 contiguous windows of
  2.00091 m/z, measured outer edges **380.422805 - 980.695655** (MS1 master scan is
  380-980, MS2 acquisition 150-2000; those are separate columns, not the isolation edges).
- factor `factor value[treatment]` mirrors `characteristics[treatment]` cell-for-cell.

## Open items / limitations

- Every raw was read in two ranges only (bytes 0-32767 and 976000-1009999), plus a contiguous
  0-1048575 block of `Hi13GJB_C_1_1.raw`. All six headers name `Orbitrap Astral` and all six
  method mass-list tables are byte-identical (300 windows, same edges, CE 25, 8-min duration),
  so instrument/ladder/CE are measured per raw; nothing beyond those ranges was inspected.
  `download.iprox.cn` dropped TLS for ~15 minutes mid-run and had to be retried; every byte
  was kept and the C_1_1 header re-read matched byte-for-byte.
- No sample sheet and no per-file condition field: `ref.txt` is a 5-column protein-level
  Spectronaut report, and the raw's only sample metadata is a `ReInject` record naming the
  file itself. The C/T arm code is read off the deposited file names and decoded with the
  paper's documented two-arm design (PBS control vs OMV, n=3); the raw acquisition
  timestamps (19:14, 19:24, 19:34, 19:44, 19:54, 20:03 on 2024-10-16) run in the C1,C2,C3,T1,T2,T3
  order of the names, consistent with three control runs then three treatment runs.
- Precursor/fragment mass tolerances `not available` (no source states one; the record's
  "XIC width <75ppm" is an extraction width). `parse_sdrf convert-openms -t2` therefore
  aborts on `not available` — converter limitation, not a file defect.
- The repository `ModificationList` says `MS:1002864` "No PTMs"; the deposited
  `dataProcessingProtocol` names CAM-fixed + Ox/Acetyl-variable, and the deposited search
  output is protein-level (no mod tokens either way). Prose wins, with the conflict recorded.
- `characteristics[strain or breed]` and `[sex]` `not available` (strain not stated for the
  proteomics samples; larvae are not sexed).
- `comment[ms2 mass analyzer]` omitted: no PSI-MS term for the Astral analyzer exists.

## Artifact

`datasets/IPX0013174000/IPX0013174000.sdrf.tsv`
lf-normalised sha256 `28f868bfb94c1c8c6d056f81cba22822ba3d929dc6496201f9fd51076413db32`

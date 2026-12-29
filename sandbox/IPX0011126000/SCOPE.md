# IPX0011126000 — scope and evidence (tranche-2 annotation)

- **Accession:** IPX0011126000 (subproject IPX0011126001); ProteomeXchange PXD060988.
- **Deliverable:** `datasets/IPX0011126000/IPX0011126000.sdrf.tsv` — 6 rows × 40 columns, LF, sha256 (lf-normalised) `bae0e446c2630277b581717c1618a3eda76a1e6dcbaf8d0c4f630dcc4254496b`.
- **Templates:** ms-proteomics@1.1.0 + vertebrates@1.1.0 + cell-lines@1.1.0.
- **Design:** NIH-3T3 (Mus musculus) vs the two culture substrates — standard substrate (Control1-3) vs Nanopore#3 scaffold (Nanopore#3_1-3); `factor value[treatment]` mirrors `characteristics[treatment]`.
- **Acquisition:** Bruker timsTOF Pro, nanoElute 90 min, TIMS-DDA (PASEF), MaxQuant 1.6.15.0; Trypsin/P; CAM fixed, Ox/Acetyl/Phospho variable.
- **Evidence read:** iProX record + subproject XML + file list; `SEARCH txt.zip` members `summary.txt`, `parameters.txt`, `Phospho (STY)Sites.txt` header, `pasefMsmsScans.txt` head; raw ZIP central directories and `microTOFQImpacTemAcquisition.method` / `hystar.method` for all six `.d.zip`.
- **Not available:** precursor mass tolerance, collision energy (1/K0-dependent ramp 26.5-86.7 eV).
- **Validation:** parse_sdrf exit 0 (warnings only); local 1.1.0 SchemaRegistry 0 errors; structure OK; check --offline CLEAN; score 100/100; repo CI clean; convert-openms fails on the precursor-tolerance sentinel.
- **Status:** REVIEW_PENDING — produced by the annotator, not self-approved. Evidence manifest: `scratchpad/IPX0011126000/IPX0011126000.evidence.json`.

# IPX0004064000 (PXD031473) — annotator notes

Full report: `annotations/iprox-liang/scratchpad/IPX0004064000/IPX0004064000.report.md`
Evidence manifest: `…/IPX0004064000.evidence.json` (schema-check valid, manifest-coverage 25/25)
Validation log: `…/IPX0004064000.validation.txt`
Artifact: `datasets/IPX0004064000/IPX0004064000.sdrf.tsv` — 15 rows × 39 columns,
LF, sha256 e8e705d82a8508e89998f7fb3295a06a98c1224b43f09dd318cd0031cfff2c80
Status: REVIEW_PENDING (tracked in the review gate; producer did not approve its own file)

## Decision log

* **One file, not five.** The five subprojects (IPX0004064001/002/003/005/006) are one
  acquisition: their five deposited `mqpar.xml` files are byte-identical except for the fasta
  and raw paths, all five declare instrument "Q Exactive", and the paper describes a single
  NanoLC-MS/MS method. They differ only in sample group → factor, not split.
* **IPX0004064004 does not exist** in the series; every present subproject carries its three
  raws + mqpar + proteinGroups + XML, so no group is missing.
* **Modifications come from the mqpar**, not from PROXI's `MS:1002864` "No PTMs" (stale) and
  not from the wet-lab prose: CAM C Fixed / Oxidation M Variable / Acetyl Protein N-term
  Variable. No commented-out modification line exists in any mqpar (`<!--` count 0).
* **Glossary → columns:** AG/AMG/PMG → `characteristics[organism part]`; Har/Ele stimulation
  → `characteristics[treatment]`. Both are mirrored by factor columns, so the paper's five
  groups are the (part, treatment) combinations and no level pools two axes.
* **`venom`** for the Har/Ele organism part (UBERON:0007113, validates clean); the three
  chamber names have no UBERON/BTO term and stay as the deposit's own anatomical labels
  (3 + 3 parse_sdrf "not found in ontology" warnings, exit 0).

## Network

`download.iprox.cn` flapped throughout: two short windows served files, the rest timed out at
the TLS handshake. Obtained: five `mqpar.xml` (complete) and `proteinGroups_AG.txt`
(complete). Not obtained: any `.raw` byte (no instrument string, no HCD element, no SHA-1
duplicate test) and the six subproject XMLs. Recipe and what to re-check: `RETRY.md`.

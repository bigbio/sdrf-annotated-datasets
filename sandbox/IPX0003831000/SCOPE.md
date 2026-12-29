# IPX0003831000 (PXD030347) — annotation scope

**Dataset.** Label-free urine proteomics of a mouse PTSD model (Army Medical University). 12 male
C57BL/6 mice (8–10 weeks), 6 foot-shock (PTSD model) + 6 non-foot-shock controls, one Q Exactive HF-X
run each (60-min gradient, TopN 40, HCD NCE 27), Sequest HT + Percolator in Proteome Discoverer 2.5,
Precursor Ions Area Detector quantification.

**Annotation.** `datasets/IPX0003831000/IPX0003831000.sdrf.tsv`, 12 rows x 33 columns,
`ms-proteomics@1.1.0` + `vertebrates@1.1.0`, sha256 (LF-normalised)
`af21859c1f68b21e0ea2e4d4a2a2995ed63acd7845d81f7ddcf315b1bab7c468`.
Status: REVIEW_PENDING (producer does not approve its own file).

**Where the values come from.**

- files / sample identity: deposited `DatasetFileList` (12 raw + 12 `.msf` + 1 XML; only the raws are
  `comment[data file]`).
- instrument, activation, collision energy, MS1 range, MS2 analyzer: raw headers of all 12 raws
  (UTF-16 `Method of Q Exactive HF-X`, `InstrumentSetupMethod` with `Fragmentation_HCD 27`,
  no CID/ETD/stepped element).
- enzyme, tolerances, modifications, labels: the deposited Proteome Discoverer search output
  (`HFX6_P2.msf`, SQLite `ProcessingNodeParameters`/`ProcessingNodes`/`WorkflowInfo`) read over
  HTTP Range.
- organism, sex, strain, age, urine, the two arms: the paper (PMC8963102) plus the iProX record prose.
- group→file assignment: the deposited raw file stems (`HFX6_C*` control, `HFX6_P*` PTSD), 6/6 matching
  the paper; no deposited per-sample group field exists.

**Known defects / limitations.**

1. The deposit cites PMID 34220420 / doi:10.3389/fnins.2021.655247, which is a different article; the
   paper used is PMID 35360173 / PMC8963102 / doi:10.3389/fnins.2022.828382.
2. The paper's LC-MS paragraph (LTQ-Orbitrap Velos Pro, ion-trap CID 35, 350–1800 m/z) contradicts the
   raws (Q Exactive HF-X, HCD 27, 350–1500 m/z) and was not used for those columns.
3. Repository `ModificationList` says `MS:1002864` "No PTMs"; the deposited search parameters name
   Carbamidomethyl (fixed C) and Oxidation (variable M), which win.
4. `characteristics[pooled sample]` omitted: deposit prose says the twelve urines were "pooled", the paper
   and the 12 independent runs say otherwise.
5. A configured Sequest HT static slot `MappingL / +113.084 Da (X)` is not declared (no chemistry, residue X).
6. No per-file acquisition date column (raw timestamps span 2021-04-13 … 2021-04-24).

**Validation.** parse_sdrf exit 0 (two ontology warnings only: `study sample`, `C57BL/6`), pinned-spec
1.1.0 registry 0 errors, `sdrf-tools structure` OK, `check --offline` CLEAN, `convert-openms` SUCCESS
(0 warnings), repo CI `sdrf_review.py` clean. Evidence manifest: `sdrf-tools schema-check` valid,
`manifest-coverage` exit 0 (25 columns).

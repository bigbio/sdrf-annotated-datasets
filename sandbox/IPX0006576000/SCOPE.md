# SCOPE — IPX0006576000 / PXD043080 (Cotton seed germination, G. barbadense vs G. hirsutum)

Status: ANNOTATED (review pending an independent reviewer; this producer does not approve its own file).

## Deposit
- iProX IPX0006576000, single subproject IPX0006576001, ProteomeXchange PXD043080 (iProX-only; PRIDE v3 API 404, PROXI consulted).
- Title: "Comparative proteomic analysis of seed germination between allotetraploid cottons Gossypium hirsutum and Gossypium barbadense".
- Publication: Huwanixi A, Peng Z, Li S, Zhou Y, Zhao S, Wan C. J Proteomics 2024;297:105130. PMID 38401592, DOI 10.1016/j.jprot.2024.105130. Closed access (Unpaywall is_oa=false, no PMC, no EPMC supplements): abstract only.
- 18 Thermo `.raw` (16.15 GB) + `Gossypium_MS_ori_20230618.xlsx` (protein-abundance workbook) + `IPX0006576001.xml`.
- Acquisition: Q Exactive Plus, DDA Top20, HCD 27 NCE, 120 min EASY-nLC gradient (`DDA_120min_gradient_onecolumn_WB_300NL`), 70 000 / 17 500, full MS 350–2000 m/z.

## Templates
- `ms-proteomics@1.1.0` — technology layer.
- `plants@1.1.0` — organism layer (both Gossypium species).
No dia-acquisition (DDA), no cell-lines (seed tissue), no clinical/oncology layer.

## What the SDRF says (18 rows x 31 columns)
- 2 species x 3 germination phases (P1/P2/P3) x 3 biological replicates; one raw per row, each claimed once.
- HAI = Gossypium barbadense, TM = Gossypium hirsutum: workbook sheet names plus 2741 / 3759 protein rows match the record description's species counts exactly.
- instrument MS:1002634 (Q Exactive Plus, from the raw headers), DDA PRIDE:0000627, trypsin MS:1001251, beam-type CID MS:1000422, CE `27 NCE`, label free sample, fraction 1, technical replicate 1.
- reduction reagent PRIDE:0000608 (DTT), alkylation reagent PRIDE:0000599 (IAM) from sampleProcessingProtocol.
- factors: `factor value[organism]` and `factor value[developmental stage]`, each mirroring its characteristic.

## Open items / limitations
- Modifications `not available`: repository ModificationList is MS:1002864 in a block contradicted on instrument (declares Q Exactive, raws are Q Exactive Plus); no search-parameter file; the xlsx carries no UniMod tokens. Wet-lab IAM is not asserted as Carbamidomethyl (campaign brief §4 / IPX0008786000 precedent).
- Tolerances `not available` (no search-parameter file; paper paywalled); `parse_sdrf convert-openms` therefore exits 1 on the sentinel.
- Phase labels P1/P2/P3 are opaque depositor tokens; their hours/stage names would need the paywalled Methods.
- Phase-vs-replicate index order inferred from the workbook labels plus the shared acquisition dates of the three files per phase index.
- Only 5 of 18 raws opened over HTTP Range (all three acquisition dates represented); same method in all five.
- `characteristics[strain or breed]` = `not available` (HAI/TM not expanded to a cultivar by any deposited field).
- `parse_sdrf` cannot resolve pinned template names on this install; the pinned 1.1.0 contract is checked by `sdrf-tools structure` against the local spec, and `parse_sdrf` runs on unversioned names (4 warnings, exit 0).

## Artifact
`datasets/IPX0006576000/IPX0006576000.sdrf.tsv`
lf-normalised sha256 `056c06a3cf698c778a606255bf10f424f0fef4ca7b0ce7eb903a5e71969a54c5`

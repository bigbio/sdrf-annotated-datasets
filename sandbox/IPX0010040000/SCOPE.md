# IPX0010040000 (PXD057078) — annotation scope

Mouse hippocampus, 3 SHAM + 3 VCD-SS animals (corn oil vs 4-vinylcyclohexene diepoxide), bulk tissue,
label-free DDA, six deposited `.raw`, templates `ms-proteomics@1.1.0` + `vertebrates@1.1.0`.

## Where the file deliberately departs from the deposit's own text

The record's LC-MS/MS and "Sequence Database Searching" paragraphs are boilerplate and are falsified by
the deposit:

| the record says | the machine-written source says |
|---|---|
| Q Exactive Plus | `Q Exactive HF-X - Orbitrap MS` in all six raw headers (byte ~5,656) ⇒ `MS:1002877` |
| 27 NCE | `<Fragmentation_HCD EnergyType="normalized">28` plus `nce: 28` ⇒ `28 NCE` |
| MaxQuant 1.6.0.16 on UniProtKB *Rattus norvegicus* | Proteome Discoverer SEQUEST HT exports, 6,362/6,370 protein rows `OS=Mus musculus` |
| 70,000 / 17,500 resolution, top20, 300–1800, 60 s exclusion | 60,000 / 15,000, TopN15, 350–1800, 30 s |

The annotation follows the raw headers and the PD exports, and the divergence is disclosed here rather
than silently "corrected".

## Evidence for the non-obvious columns

- **Modifications** come from the PD PSM tokens, not from prose: Carbamidomethyl is fixed
  (`−0.0000` residual on 29,490/29,490 unmodified non-C PSMs; `+57.021464 × nC` on 890/890 cysteine
  peptide groups with zero unmodified C). Oxidation (1,288/12,352 Met) and Deamidated N/Q are variable;
  **Met-loss (142) and Met-loss+Acetyl (539)** are variable because their occupancy is partial —
  902 Met-loss-bearing, 329 Met-retained-and-acetylated and 38 untouched among 1,269 M-start
  protein-N-term peptide groups. No phospho anywhere.
- **Tolerances are `not available`.** No deposited file records one (the PD text exports carry no
  parameter block, `sdrf-tools search-params` rejects all three, no `.msf`/`.pdResult` was deposited),
  and the only prose values sit in the falsified paragraph. The data also falsify them: |DeltaM| has
  median 0.97, p99 9.27 and max 10.89 ppm, with 4,516 of 45,873 peptide groups above the claimed 4.5 ppm.
  `parse_sdrf convert-openms` therefore stops on the sentinel; that is documented, and a probe shows the
  converter would otherwise inject its own 10/20 ppm defaults.
- **Site**: hippocampus comes from the paper; the deposit dropdown says only "brain".
- `adult` is inferred from a 5–6-week-old cohort and is declared as inferred.

The single factor (`factor value[treatment]`) mirrors its characteristic cell-for-cell, and the six deposited raws are each claimed
once; the three PD text exports and the XML are search outputs, not data files.

# PXD086770 — BLOCKED

`PXD086770` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD086770)) is held in `sandbox/PXD086770/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Run-to-biological-sample identity (independent biological donors vs. split preparation aliquots from one source/pool) cannot be verified for 81 of 91 deposited raw files (27 of 30 separate-vial composition triplicates), and the unlisted deposited raw file Pellet_unwashed_ctr_VAMS_26.raw lacks verifiable evidence for two required SDRF v2.0.0 fields that forbid 'not available' (characteristics[organism] and comment[cleavage agent details]). Because PXD086770/JPST005050 is a publication-pending deposit (MS:1002858) with no manuscript, protocol, DIA-NN log, or donor/preparation map, resolving these fields requires depositor confirmation rather than fabrication. Under SDRF v2.0.0 §9.2, collapsing the 27 separate-vial triplicates under one source name asserts unproven shared biological origin, while assigning 81 distinct source names with omitted biological replicate fabricates independent biological sample size; similarly, assigning a taxon or cleavage/not-applicable sentinel to Pellet_unwashed_ctr_VAMS_26.raw is unsupported.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD086770&outputMode=XML (publication pending MS:1002858; no protocol)
- https://repository.jpostdb.org/entry/JPST005050 (project metadata and profileSummary; no sample-level key or wet-lab protocol)
- https://storage.jpostdb.org/JPST005050/JPST005050_all.zip (98 archive members: 91 .raw files + 7 metadata/FASTA/output files)
- https://storage.jpostdb.org/JPST005050/File_metadata.xlsx (single visible sheet, 90 rows, no cell comments; omits Pellet_unwashed_ctr_VAMS_26.raw and all donor/pool/replicate-type IDs)
- https://storage.jpostdb.org/JPST005050/report_finch_and_rat.parquet (66 VAMS/P runs; no search log; no Pellet_unwashed_ctr_VAMS_26.raw)
- https://storage.jpostdb.org/JPST005050/Three_species_DIANN_pr_Matrix.csv (24 listed WB/Pellet runs plus unmapped Pellet/Yeast/E.coli columns; no Pellet_unwashed_ctr_VAMS_26.raw)
- https://storage.jpostdb.org/JPST005050/Three_species_DIANN_Iq_pg_matrix_filtered_annotated_linearscaled.csv (same 24 listed runs + Pellet/Yeast/E.coli)
- https://storage.jpostdb.org/JPST005050/MixFiltered_FinchAnchoredNormalised_Iq.txt (66 VAMS/P runs)
- https://storage.jpostdb.org/JPST005050/Pellet_unwashed_ctr_VAMS_26.raw (first 512 KB Thermo RAW header inspected: 260501_Quant_VAMS_26, G:D8, 260408_Micro_DIA_24min_QC_1.meth; no sample/species/digestion notes)
- All 91 Thermo .raw headers in https://storage.jpostdb.org/JPST005050/ (probed/headers.json: autosampler vial positions, creation timestamps, original paths, embedded acquisition method)
- Literature and repository searches across Europe PMC, bioRxiv, GitHub, Zenodo, Figshare, OSF, ResearchGate, and Macquarie University outputs for PXD086770, JPST005050, Zeshan Ali, Paul A. Haynes, and VAMS avian blood proteomics (no matching manuscript, preprint, or code/data repository found; two cached Macquarie theses are unrelated earlier Exploris 480 studies)

## Files

- `sandbox/PXD086770/BLOCKED.md` — this note
- `sandbox/PXD086770/PXD086770.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD086770/PXD086770.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD086770/PXD086770.sdrf.tsv` — local draft artifact, preserved for reference only

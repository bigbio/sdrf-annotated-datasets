# PXD002472

Sixty-four LTQ Orbitrap Velos RAW files from eight samples: WT and EG deposited prefixes, two biological replicates, two bioprocess phases, and eight gel bands per sample. The deposited MaxQuant design tables in BiologicalReplicate1.rar and BiologicalReplicate2.rar confirm the groupings. The experimental hours vary by group and are retained as sample metadata. EG is left as the deposited group name because its equivalence to the paper’s named high-producing strain is not explicit in the deposit.

Validation: `parse_sdrf validate-sdrf -s sandbox/PXD002472/PXD002472.sdrf.tsv -t ms-proteomics --use_ols_cache_only` exits 0 without warnings. `sdrf-tools reconcile` agrees with the accession record.

Independent review round 1 found the shared 0.5 Da fragment tolerance unsupported because the deposited MaxQuant parameters also list 20 ppm FTMS. The revised SDRF leaves fragment tolerance not available pending per-file analyzer evidence.

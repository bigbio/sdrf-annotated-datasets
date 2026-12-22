# PXD074979 / IPX0015687000 - BLOCKED

**Project:** Extracellular vesicle proteome of ZIKV-infected wild-type versus EHD4-knockout HeLa cells.
**Subproject IPX0015687001:** human HeLa, Orbitrap Astral.

## What the deposit contains
- Six RAW runs `Astral-3_24_FPEP250040868-1A` ... `-873-1A`.
- A `Match_result_README.txt` that only explains the columns of DIA-NN `pg_matrix`/`pr_matrix` reports; the report files themselves are not deposited.
- Project description: ZIKV-infected HeLa and EHD4-KO HeLa cells, EVs extracted and analysed.

## Why no SDRF is proposed
The deposit never maps the six numbered runs to the two genotypes. It is not stated which runs are WT and which are EHD4 KO, nor how many replicates each arm has (3+3 is likely but not stated). The run IDs carry only dates/sample numbers; there are no group names, and the referenced DIA-NN matrices are absent so their sample columns cannot supply a mapping either.

An SDRF needs one row per run with a genotype assignment. With six unlabelled runs, any WT/KO split (e.g. 868-870 vs 871-873) would be invented.

## What would unblock it
A run-to-sample sheet giving, for 000868-000873, the genotype (WT vs EHD4 KO), the biological replicate number, and confirmation that all samples are ZIKV-infected HeLa-derived EVs; or the DIA-NN `pg_matrix`/`pr_matrix` files whose column names carry the sample labels.

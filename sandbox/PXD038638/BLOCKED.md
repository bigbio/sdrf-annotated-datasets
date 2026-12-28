# PXD038638: BLOCKED

`PXD038638` is in `sandbox/PXD038638/` because the raw file names contradict the sample names in the tables of the paper. The SDRF files are drafts and not ready for `datasets/`.

Paper: [10.1038/s41375-023-01881-5](https://doi.org/10.1038/s41375-023-01881-5). The samples are Ba/F3 cells with FLT3-ITD in the juxtamembrane domain (JMD) or in the tyrosine kinase domain (TKD), with and without 20 uM cytarabine for 24 h.

## Why it is blocked

We compared each sample column of the tables with each run of the deposited MaxQuant output. Each column is equal to exactly one run (Pearson r = 1.0000). This gives the raw file of each column.

**Proteome (Table S1): no column has the name of its run.**

| Table S1 | Replicate 1 | Replicate 2 | Replicate 3 |
|---|---|---|---|
| JMD_Ctrl | TDM_MIDO_03 (no raw file) | TDM_CYTA_01 | TDM_CYTA_03 |
| JMD_Cyta | JMD_Ctrl_01 | JMD_CYTA_01 | JMD_MIDO_01 (no raw file) |
| TKD_Ctrl | JMD_Ctrl_03 | JMD_CYTA_03 | JMD_MIDO_03 (no raw file) |
| TKD_Cyta | JMD_CYTA_02 | JMD_MIDO_02 (no raw file) | TDM_MIDO_01 (no raw file) |

- The raw files of the five `MIDO` runs are not in the deposit.
- Five deposited runs are not in Table S1: `JMD_Ctrl_02`, `TDM_Ctrl_01`, `TDM_Ctrl_02`, `TDM_Ctrl_03` and `TDM_CYTA_02`.

**Phosphoproteome (Table S2): two control names are exchanged.**

- `JMD_CTRL_03` of the table is the raw file `TKD_CTRL_01`.
- `TKD_CTRL_01` of the table is the raw file `JMD_CTRL_03`.
- Eight other runs have the same name in both.
- `JMD_CYTA_03` and `TDK_CYTA_03` are not in Table S2.

The scan counts of all 24 raw files agree with the deposited `summary.txt`. So the search used the same names as the raw files.

## What the data suggest

The deposited intensities do not settle which name is correct.

- **Proteome:** the file names explain 20% of the variance between the 12 deposited runs. Random groups explain 27% on average, and the groups of Table S1 explain 57%. So the cell line and the treatment in the file names do not describe the data. But the changes between the groups of Table S1 do not agree with the protein changes in the phosphoproteome samples (r = -0.20 for cytarabine in JMD).
- **Proteome, a possible cause:** two groups of Table S1 are complete series of one number in the file names. `JMD_Cyta` is `JMD_Ctrl_01`, `JMD_CYTA_01` and `JMD_MIDO_01`. `TKD_Ctrl` is `JMD_Ctrl_03`, `JMD_CYTA_03` and `JMD_MIDO_03`. So the sample plate was possibly named in the wrong direction. This is only a hypothesis, because the other two groups do not follow the pattern. The drafts do not use it.
- **Phosphoproteome, control runs:** the split of Table S2 explains 55% of the variance, and the split of the file names explains 14%. This supports Table S2.
- **Phosphoproteome, cytarabine runs:** with the file names, markers from the controls give the named cell line for five of six runs. With the names of Table S2, they do so for only two or three of six runs. This supports the file names.

## What the drafts contain

- `PXD038638-phospho.sdrf.tsv`: the ten runs of Table S2 have the names of the table. The two others follow the file names.
- `PXD038638-proteome.sdrf.tsv`: the seven deposited runs of Table S1 have the names of the table. The five others have `not available` for genotype and treatment.

Both files pass `parse_sdrf validate-sdrf` and an independent review.

## Other open points

- The precursor mass tolerance is `not available` in both files, because no source gives it. `convert-openms` therefore stops.

## What would unblock it

1. The cell line and the treatment of each run from the authors.
2. The five missing raw files of the proteome.

A search of the raw files for the peptides of the two human FLT3 insertions could also show the cell line, if these peptides are detected. It cannot show the treatment.

## Sources

- PRIDE record PXD038638, `txt_phospho.zip`, `txt_proteome.zip` and the headers of the 24 raw files
- The publication and its supplementary tables, as listed in the evidence manifests

## Files

- `PXD038638-phospho.sdrf.tsv`: draft, 12 rows
- `PXD038638-proteome.sdrf.tsv`: draft, 12 rows
- `*.evidence.json`, `*.provenance.json`: evidence manifests and provenance records
- `BLOCKED.md`: this note

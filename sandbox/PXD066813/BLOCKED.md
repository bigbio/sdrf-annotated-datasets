# PXD066813: blocked

**Reason:** No source says which spike-in ratio, replicate, workflow (Proteograph or Neat), nanoparticle well or human plasma sample any deposited mzML run holds. The files are named by run codes (for example `EXP23058_2023ms0328X1_A.raw.mzML`, `...XRC7_C2.raw.mzML`), and the deposited search outputs name their runs differently (numeric IDs), with nothing linking the two.

**Unblock:** The submitters provide a table with one row per mzML file: human plasma sample, bovine:human ratio (or control/QC), Proteograph nanoparticle well or Neat, biological/technical replicate, and whether the run was used in the analysis (including what the `XRC7` runs are and the `X37_A`/`X37_B` pair). A table linking the numeric run IDs of `report.tsv` to the mzML names, together with the sample of each run ID, would also serve.

## What was checked

- PRIDE record (https://www.ebi.ac.uk/pride/archive/projects/PXD066813): the sample protocol says bovine plasma was spiked into PC11 pooled human plasma and run through Proteograph and Neat workflows on an Orbitrap Exploris 480. It gives no file-level assignment.
- PRIDE file list: 99 mzML files, `report.tsv` and `seer_swath_convert_PEP.txt`; no sample sheet or SDRF.
- `report.tsv` (DIA-NN 1.8.1) and `seer_swath_convert_PEP.txt`: 80 runs each, identified by numeric IDs (`raw/336019.mzML` and so on). Neither file contains the `EXP23058` / `ms0328` names of the deposit. The run count also differs from the 99 deposited files.
- mzML headers of two files (`X1_A`, `XRC7_A`): the source file is the same code as the file name and the sample name is `RA1` in both; no sample description.
- Article doi:10.1021/acs.jproteome.5c00729 (PMC12604036), its supporting PDF and tables S1-S4: they describe the design (four ratios in triplicate for the Exploris experiment) and give protein abundances by human sample, ratio, assay type and technical replicate, but name no raw files or run IDs. The data availability statement cites PXD066700, not this accession.
- Related PRIDE records PXD066700, PXD066817 and PXD066851 (file lists only): no file was found there that is described as a sample map for this deposit. PXD066851 holds a community SDRF for its own runs, which does not cover these files.

Assigning ratios from the human/bovine identification fractions, run order or file numbering would be inference from the data, so no SDRF was written.

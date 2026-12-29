# PXD031829: kindlin phosphorylation, ubiquitination and interactome (Chen et al. 2022)

Reason: no-sample-map. Most of the 79 raw files cannot be linked to a bait, control, cell line or cell-cycle state from the public sources read.
Unblock: the submitter provides a run table (raw file, cell line, construct, IP, treatment, assay, replicate, fraction); first retry the article's Supplementary Tables.

## Checked

- PRIDE record and file list (79 raw files, 23 search tables), PMC9106588 full text.
- Deposited site tables and proteinGroups tables (all but K2_GlyGly__K_Sites_6.txt, HTTP 403).
- The first 64 KB of the raw files: Q Exactive HF, acquisition method and vial position; no sample description was found.
- Supplementary files: not obtained (Springer 503, Europe PMC 500, PMC served a non-file page).

## Established (usable once the conditions are known)

| Runs | Search tables | Experiment numbers | Condition known |
|---|---|---|---|
| Orbi3283 Sample01-12 | K2_*_Sites_1, Orbi_3283 | 01-12 = Sample01-12 | no |
| Orbi3322 Sample01-08, Blank | K2_*_Sites_2, Orbi_3322 | 1-8 = Sample01-08 | no |
| Orbi3364 Sample01-12 | K2_Phospho_Sites_3, Orbi3364 | 01-12 = Sample01-12 | no |
| Orbi3399 Sample01-12 | K2_*_Sites_4, Orbi_3399 | 01/02=CTRL_01, 03/04=CTRL_02, 05/06=CTRL_03, 07/08=STLC_01, 09/10=STLC_02, 11/12=STLC_03 | CTRL/STLC |
| Orbi3438 sample01-06 | K2_Phospho_Sites_5, Orbi_3438 | 1-6 = sample01-06 | no |
| Orbi3482 Sample1-4_re, 5, 6 | K2_Phospho_Sites_6, Orbi_3482 | 01-06 | no |
| Orbi3564 phospho Sample1-6 | Hela_Ctrl_VS_STLC | 1-6 = Sample1-6 | inferred only (cyclin B1 higher in 4-6) |
| Orbi3564 tp Sample1-6 | Hela_Ctrl_VS_STLC proteinGroups | 1-6, raw link not shown by the tables | no |
| Orbi3912 Sample01, _2, _3, _4 | K2_CDK1_kinase_assay | three search experiments | kinase assay by table name; one method is a targeted inclusion list |
| Orbi3963 Sample01-02 | K1_Phospho_Sites, Orbi_3963 | 1-2 = Sample01-02 | no |

The Orbi3482 files without `_re` (and the three 2020-03-23 QC-named files, one of them only 66 kB) do not appear in the site table's raw-file columns.
The paper reports IP-MS of CUL9 and FBXL10; no file name identifies those runs.

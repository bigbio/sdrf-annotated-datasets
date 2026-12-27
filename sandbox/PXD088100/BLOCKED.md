# PXD088100: BLOCKED (sample material of the four SELENON runs)

## Reason
The deposit contradicts itself on which SELENON runs are whole-cell lysate (WCL) and which are FLAG immunoprecipitate (IP).
Precursor m/z values of the deposited result tables were matched (within 6e-6 m/z) against the raw files
(evidence/psm_mz_match.txt):

| raw file (deposited name; original name; date) | result table and sheet it matches | fraction of m/z found |
|---|---|---|
| SELENON_WT_FLAG_IP.raw (WT.raw; 2025-03-06) | SELENON_WCL.xlsx, WT sheet | 0.62 |
| SELENON_R189X_FLAG_IP.raw (C565T.raw; 2025-03-06) | SELENON_WCL.xlsx, C565T sheet | 0.61 |
| SELENON_WT_WCL.raw (WT_5u.raw; 2026-09-18) | SELENON_IP.xlsx, WT sheet | 0.72 |
| SELENON_R189X_WCL.raw (C565T_5u.raw; 2026-09-18) | SELENON_IP.xlsx, C565T sheet | 0.69 |

All other pairings are 0.01-0.04. Genotype is consistent; material is crossed. Either the raw file names or the
result file names are swapped.

In favour of the result files being right (so raw names swapped): the selenocysteine peptide that the PRIDE
description and JCI204474 Supplemental Figure 7 assign to the WT FLAG IP is in SELENON_IP.xlsx (sheets
WT_3UTR_IP01, C565T_3UTR_IP02), and SELENON ranks higher there. This is suggestive, not proof: protein
composition does not clearly identify either set as an IP, and the raw headers carry no material label.

## What was still written
PXD088100-selenon-20250306 and PXD088100-selenon-20260918 are partial SDRFs, one per acquisition session and
search. They give genotype and technical metadata but no enrichment column. Source names use the date, not
WCL or IP. The data file names still contain the deposited (disputed) labels.

PXD088100-csb-ip (HeLa WT and ERCC6 R77* CSB IP, 2 runs) is not affected.

## What would unblock it
The submitters (or a corrected deposit) confirm which raw files are WCL and which are FLAG IP. Then add
characteristics[enrichment process] to the IP rows and rename the two SELENON SDRF stems if wanted.

## Evidence checked
PRIDE record and file list, FTP listing, four SELENON raw files (header strings and m/z), both xlsx files,
CSB_Report.tsv, header ranges of the two CSB raws, JCI204474 article and supplements 1 and 2, JCI204473 supplement 1.

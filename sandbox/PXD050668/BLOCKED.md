# PXD050668 - BLOCKED (no TMT channel-to-sample map)

## What is established
- Homo sapiens. The paper (PMID 38623327, doi 10.1016/j.isci.2024.109585) describes TMT proteomics of WA09 (H9) hESCs, neural stem cells, neural crest stem cells, SH-SY5Y and SMS-KCN neuroblastoma cells and chondrocyte organoids, prepared as two separate sample groups.
- Deposit: 147 raw files. Total proteome in 24 concatenated basic-reverse-phase fractions per set (061919_TL_MarkG_total_*, TL_Foltz_*); IMAC phosphopeptide fractions; single PTM immunoaffinity runs (acetyl-Lys, methyl-Lys, methyl-Arg, pTyr, AKT, ATM).
- Instrument Orbitrap Fusion Lumos; LysC then trypsin; SPS-MS3 for total protein and HCD MS2 for PTM fractions. Carbamidomethyl C (fixed), TMT on Lys and N-term (fixed), Oxidation M (variable); PTM searches add phospho S/T/Y, acetyl K, methyl K and methyl R.
- The deposited quantification tables name sample columns per group (p1 columns such as nsc, ncsc, sclc_mix, net_mix, smskcn, sy5y_kd, nsc_org, sy5y_wt, wa09; p2 columns such as H526, H69, SY5Y, WA09, NSC_P3, NSC_P75(-), NCSC_P75(+), ORGS, ORGS_A, ORGS_B). The column sets differ between the total-protein and PTM tables for group 1.

## What is missing
No source found gives the TMT reporter channel of any sample. Checked: PRIDE record and file list; all five deposited Excel tables (sample names only, no reporter labels); the paper full text; supplementary mmc1.pdf (text), mmc2.xlsx (cells per cluster) and mmc3.xlsx (statistical tests); the start of one raw file from each total-proteome set (TMT10 method name in TL_Foltz; no sample names seen). The linked Mendeley Data record is listed in the paper as snRNA-seq data (its file listing came back empty). The order of columns in a result table is not a channel map.
Also not stated: which total-proteome raw set belongs to which sample group.

Reason: the TMT channel-to-sample map is not published or deposited.
Unblock: the submitter provides, for every plex (total proteome sets, IMAC sets and each PTM immunoaffinity run), the TMT kit, the reporter channel of each sample or pool (and any unused channel), the sample group of each raw file, and the biological replicate identity of the organoid and NCSC samples.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD050668
- https://europepmc.org/article/PMC/PMC11016914
- https://pmc-oa-opendata.s3.amazonaws.com/PMC11016914.1/mmc1.pdf
- https://pmc-oa-opendata.s3.amazonaws.com/PMC11016914.1/mmc2.xlsx
- https://pmc-oa-opendata.s3.amazonaws.com/PMC11016914.1/mmc3.xlsx
- https://data.mendeley.com/datasets/49gxpjrcn9/1

# PXD024491: blocked

Reason: The host cell line, and therefore characteristics[organism part] and the cell-line fields, could not be established from any source that could be read. The deposit, its protocols, the MaxQuant parameter and summary files that were read, and the analysis files that were read say only "cells" or "mitochondria". The publication is closed access.

Unblock: State which human cell line was used for each of the five experiments (LFQ whole cell, LFQ mitochondria, TgMAF1 IP, TMTpro IP, TMTpro whole cell), from the Materials and Methods of Li et al. 2022 (doi:10.1126/science.abi4343), the first author's thesis at Universitaet zu Koeln, or the submitter.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD024491 (organisms Homo sapiens and Toxoplasma gondii; no cell type)
- Design files in https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/08/PXD024491/ (run and channel to condition; no cell line)
- parameters.txt and summary.txt of LFQ_MAF1_IP_MaxQuant_output.7z and TMT_MaxQuant_output.7z
- Selected scripts from the three deposited R analysis archives
- Method strings in the headers of one raw file of each LFQ series and the TgMAF1 IP series. Some method file names contain "Hela". These are core-facility method names and do not identify the sample.
- Europe PMC record https://europepmc.org/article/MED/35025629 (abstract only, no open full text)
- Science supplement: HTTP 403, not retried
- Molecular Cell commentary on cell.com: HTTP 403
- Thesis https://kups.ub.uni-koeln.de/64792/2/Thesis_XianheLI_27_01_2023.pdf: connection reset or HTTP 503 on every attempt; not read
- MPG.PuRe item_3478351: links to PubMed only, no full text
- bioRxiv 10.64898/2026.04.23.720395 (same laboratory, later study): uses HeLa for its own mitochondrial proteomics. It is a different experiment and was not transferred to this dataset.
- bioRxiv 10.64898/2026.11.16.766804: HTTP 429, not read

## Already established (for the next attempt)
- LFQ whole cell: 12 runs, uninfected 1-6 and infected 1-6 (LFQ_Experimental_design_cell.csv)
- LFQ mitochondria: 6 runs, uninfected 1-3 and infected 1-3 (LFQ_Experimental_design_mito.csv)
- TgMAF1 IP: 4 runs; MaxQuant experiments 1-4 are IP_1 to IP_4, labelled no_toxo, toxo_5_mil, toxo_12_mil, toxo_30_mil in the MAF1 design file
- TMTpro IP and whole cell: channel to condition tables for 126-132N except 128C (design files). The occupant of 128C is not stated in the files read; the file name suffix "wo ui_wt_5" suggests an excluded fifth uninfected sample, which needs confirmation. Raw files are split by FAIMS compensation voltage (FS_50, FS_70).
- Search (both MaxQuant outputs read): Trypsin/P; variable Oxidation (M) and Acetyl (Protein N-term); fixed Carbamidomethyl (C); FTMS MS/MS tolerance 20 ppm; human UP000005640 and T. gondii UP000005641. The protocol text cites UP000000589 (mouse) for human; the parameter files show this is a text error.
- The LFQ whole cell and mitochondria MaxQuant parameters were not read.

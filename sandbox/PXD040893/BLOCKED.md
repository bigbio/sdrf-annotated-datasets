# PXD040893: Unbiased mapping of the MCU interactome

**Reason:** No source states what the in-gel runs hold (`InGel_raw.7z`: 62 files, `20190213_coreQEP2_..._Sample_a01` to `l05`, 60 experiments plus `d02Re` and `k05Re`). Their search output names the experiments only `a01` to `l05`, the only deposited sample table covers the main pulldowns, and the publication (text, appendix, peer review file) describes no in-gel experiment.

**Unblock:** Submitters provide a raw file to sample table for the 62 in-gel files: cell line, bait, knockdown, induction, what letters a-l and numbers 01-05 mean (sample, gel slice or replicate), and which of the `Re` files replace earlier ones. They also state the cell line of the `mitochondria_prot` runs.

## Checked

- PRIDE project record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD040893 (5 files).
- Sample table: https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/09/PXD040893/Metadata_main_pulldowns.txt (no in-gel entries).
- Archive listings of all four 7z files, under the same FTP directory.
- `InGel_txt.7z`: `InGel_txt/summary.txt` and `InGel_txt/parameters.txt` (MaxQuant 1.6.0.15; Trypsin/P; variable Oxidation (M), Acetyl (Protein N-term), Deamidation (NQ)). The archive holds no experimental design or mqpar.xml.
- `Txt_main_pulldowns.7z`: `Txt1/experimentalDesignTemplate.txt`, `Txt1/mqpar.xml`, `Txt1/parameters.txt`, `Txt1/summary.txt`.
- Publication: doi:10.1038/s44318-024-00219-w (PMC11535509), article text, appendix, peer review file and Datasets EV1-EV5. The figure source data archives were not read.
- Not listed inside: the nested `Raw data pulldowns.zip` (187 GB) in `Raw_main_pulldowns.7z`.

## What can be annotated once unblocked

The main pulldown search covers 117 loose `.raw` files in `Raw_main_pulldowns.7z`; `mqpar.xml` names an experiment and fraction group for each. They split into 59 pulldown runs and 58 runs of SCX-fractionated proteomes. The in-gel runs are a separate analysis and need their own SDRF.

Search settings (mqpar.xml): MaxQuant 1.5.5.2, Trypsin/P, 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), main search 4.5 ppm, fragment 20 ppm. Instrument (PRIDE and paper): Q Exactive HF. Organism Homo sapiens; Flp-In T-REx HEK293 cells for the pulldowns (paper).

Likely correspondence between experiment names and rows of the sample table (curator reading of the names, to be confirmed when annotating): eMCU = E_MCU, eMICU = E_MICU, eB1 = E_B1, RE = RE, MCUstar = *MCU, plkoStar = *plko, shEFHA = shEFHA1, shMCUB49/50 = Flip MCU + shMCUB_49/50, shMICUR1 = Flip MCU + shMCUR1, parentalIP_control = parental, plko_ni = MCU_plko ni, EMRE_ni = EMRE_plko ni, HEK_prot = FLIP_parental, mitochondria_prot = mitochondrial proteome, and each other `*_prot` = the `Flip MCU_*` proteome row of the same knockdown.

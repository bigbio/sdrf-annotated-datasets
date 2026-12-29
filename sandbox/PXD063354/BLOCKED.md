# PXD063354: BLOCKED

Verdict: BLOCKED. No SDRF was written, because the sample-to-file mapping and the treatment groups cannot be established from public evidence.

## What the deposit establishes
- Organism Mus musculus, lung tissue, Orbitrap Exploris 480 with FAIMS Pro Duo (CV -45 V and -60 V), 90 min gradient, label-free, 80 raw files (PRIDE record and raw-file headers).
- Design from the PRIDE protocol text: the same samples were digested with FASP (trypsin) and SP3 (Lys-C then trypsin), and each was run as DDA and as DIA (20 FASP-DDA, 20 FASP-DIA, 20 SP3-DDA, 20 SP3-DIA). Search outputs were deposited (combined_protein_DDA.tsv, report_DIA_FASP.parquet, report_DIA_SP3.parquet).
- The DIA reports hold carbamidomethyl (UniMod:4) and, in the FASP report, protein N-terminal acetylation (UniMod:1). Tryptic C-termini dominate.

## Why it is blocked
1. **Group meaning is not documented.** File names use the codes SAL, SSL, VA3, VA24, VS3 and VS24 with replicate suffix "na1..4". PRIDE gives no description of them and the paper is not open (Europe PMC: abstract only, not open access, no supplement; publisher page is paywalled). The codes are not defined anywhere I could read. My reading (S = saline, V = venom, A = antivenom, 3/24 = hours) is a guess and is not established. Nor is it clear what "na" denotes or whether "SAL" and "SSL" are different groups (two saline-type controls) or a timepoint split. Writing disease or treatment, time or dose values would be inventing them.
2. **Sample identity across FASP and SP3 is contradictory.** For the 20 SP3 pairs the raw-file header (original acquisition name) disagrees with the PRIDE file name for the time label: PRIDE `SP3_VA24Lna1_*` was acquired as `VA3r1_*`, `SP3_VA3Lna1_*` as `VA24r1_*`, `SP3_VS24Lna1_*` as `VS3r1_*`, `SP3_VS3Lna1_*` as `VS24r1_*` (all replicates), and `SP3_SALna1_*` was acquired as `SA24r1_*`, `SP3_SSLna1_*` as `SS24r1_*`. The FASP files carry consistent names (PRIDE name = internal name). So either the 3 h and 24 h labels are swapped in the SP3 file names or the internal names are wrong; evidence does not decide which. The SAL and SSL files also carry a "24" in their SP3 internal names, which the PRIDE names do not.
3. **Duplicate raw file.** `SP3_VS3Lna3_DIA.raw` and `SP3_VS24r3_DIA.raw` are byte-identical in the first 2 MiB and last 4 MiB and have the same size (1034064738) and the same internal name (VS24r3_DIA.raw); there is no distinct file for one of them, and `SP3_VS24Lna3_DIA.raw` carries internal name VS3r3_DIA. The deposit lists 80 run files only because of this extra SP3 DIA file (FASP has 39 runs, SP3 has 41). Whether the 80 files are 80 distinct runs is not established.
4. **Missing runs vs the stated 20 samples.** The FASP DIA report lacks VA24Lna3 (no FASP_VA24Lna3_DIA file either), so FASP has 19 DIA runs; the file list totals 80 only because of the duplicate in point 3.
5. Biological replicate numbering ("na1..4"; 4 for SAL/SSL, 3 for the others) cannot be treated as biological replicate identity from run names alone (brief rule), and animal-level metadata (sex, age, strain, venom dose, route, antivenom, time) is not in the deposit.

## Evidence checked
- PRIDE project record and file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD063354 and .../files), FTP listing at https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/10/PXD063354/.
- Raw-file headers (first 2 MiB of all 80 raw files; tails of three files), deposited combined_protein_DDA.tsv and the two DIA report parquet files (run names, modifications, precursor ranges).
- Europe PMC record of PMID 41456809 / DOI 10.1016/j.jprot.2025.105588: abstract only, no open full text, no supplementary files; publisher page not accessible.
- No community SDRF exists for this accession in the repository (datasets/ and sandbox/ checked).

## What would unblock it
- The paper's methods or a supplementary table (or the submitters) defining the group codes SAL, SSL, VA3, VA24, VS3, VS24 (agent, dose, route, time point, antivenom), the number and identity of animals, and whether FASP and SP3 aliquots come from the same animals per code.
- Clarification from the submitters on the SP3 name swaps (point 2), the duplicated SP3 DIA file and the missing FASP VA24Lna3 DIA run (points 3 and 4), ideally with a corrected file list.

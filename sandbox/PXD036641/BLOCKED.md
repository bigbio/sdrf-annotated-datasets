# PXD036641 - BLOCKED (TMT channel maps cannot be established)

Reason: no public source says which TMT channel carries which sample in any of the three experiments in the deposit.
Unblock: the submitters supply the channel-to-sample sheet for the three TPP plexes, the synchronized-cell plex and the SUMO-IP plex, and settle the TPP lactate concentrations.

Dataset: "Lactate regulates cell cycle and proliferation by remodeling the anaphase promoting complex" (PRIDE; Liu et al., Nature 2023, PMID 36921622). Homo sapiens. 24 raw files and 3 result tables.

## What is established
From the raw-file headers (first 300 kB of each file):

| Files | Sample name in header | Instrument and method |
|---|---|---|
| JM04804 to JM04809 | mpj_tpp_lact_con_f1 to f6 | Orbitrap Fusion Lumos, TMT10 SPS-MS3, 200 min |
| JM04816 to JM04821 | mpj_tpp_lact_o.5mM_f1 to f6 | same |
| JM04823 to JM04828 | mpj_tpp_lact_5mM_f1 to f6 | same |
| S4771 to S4775 | LB_dbThyProteomics_2 to 6 | Orbitrap Eclipse, TMTpro FAIMS SPS-MS3, 180 min |
| S4828 | 16plexstd_no_faims_sumo-ip-protein | Orbitrap Eclipse, TMTpro SPS-MS3, 120 min, no FAIMS |

- Thermal proteome profiling (TPP): HEK lysates, control and two lactate doses, 10 temperatures (37, 41, 44, 47, 50, 53, 56, 59, 63, 67 degrees C) in a TMT 10-plex per condition.
- Synchronized cells: the result table has 16 columns (unsynchronized and 0 h, 6 h, 12 h after thymidine block, 4 each).
- SUMO2/3 IP: the result table has 9 columns (NaCl 15 mM, lactate 15 mM, no antibody; 3 each); the paper says TMTpro 17-plex reagents were used.

## Why blocked
- TPP: neither the paper methods, the PRIDE record nor the result table says which TMT10 tag carries which temperature. The paper only says the strategy followed earlier publications.
- Synchronized cells: no source assigns TMTpro tags to the 16 samples. The two sheets of the result table list the groups in different column order, so column order is no guide.
- SUMO IP: no source says which 9 tags were used or for which sample.
- TPP doses disagree: the paper and result table say 15 mM and 25 mM lactate; the raw-header sample names say "o.5mM" and "5mM". It is not settled which is right or whether these runs are the published ones.
- The paper's supplementary files could not be read: Europe PMC reports the article is not open access, and the PMC download links return a browser challenge page, which was not bypassed. Supplementary tables may hold result data but were not checked.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD036641
- https://doi.org/10.1038/s41586-023-05939-3 (PMC12175651, author manuscript)

No SDRF or provenance record was produced.

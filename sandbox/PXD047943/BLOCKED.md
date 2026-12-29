# PXD047943: BLOCKED

Reason: spec-limitation. All 52 deposited raw files are HDX-MS runs acquired MS1-only (instrument method "Full MS - SIM", no MS/MS scan event). The SDRF column comment[proteomics data acquisition method] is required, allows no reserved word, and no term under PRIDE:0000659 describes MS1-only acquisition.

Unblock: the specification or PRIDE CV provides a truthful term for MS1-only (full-scan) acquisition, or allows the column to be marked not applicable.

## Detail
- Deposit: Apo_NrdD.zip (19 raw), ATP_CTP.zip (17 raw), dATP_and_CTP.zip (16 raw), pool.csv (peptide list) and an uptake-plot PDF. Q Exactive Plus.
- The first 1.5 MiB of each of the 52 zip members was read; each holds the Q Exactive Plus method with "Full MS - SIM" (70,000 resolution, 300-2000 m/z in the methods read in full).
- The paper and record say separate undeuterated samples were analysed by data-dependent MS/MS for peptide identification. No such run is in the deposit: the 00s (t = 0) apo runs are also Full MS - SIM.
- Otherwise the design is readable from file names (state and labelling time) and the article methods.
- For a later annotation: the raw files are members of the three zip archives, not separate deposit files. PRIDE names the organism Prevotella corporis DSM 18810 (NCBITaxon 1122981), while the article and record description say the enzyme is from Prevotella copri; this needs settling.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD047943
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/08/PXD047943/
- https://doi.org/10.7554/eLife.89292 (PMC11226230)

# PXD042597 - BLOCKED (no SDRF)

Deposit: TMT10plex of FFPE tumour from 10 stage III CRC patients (6 KRAS mutant, 4 wild type), one plex acquired three times (no FAIMS, FAIMS 2 CVs, FAIMS 3 CVs), 6 fractions each, 18 .raw files inside three zips. Exosomes and cell lines from the paper are not in the deposit.

Why blocked: no source states which TMT channel carries which patient.
- Checked: article full text (PMC10661291), Figure 1 (lists channels, no samples), Supplementary Table S1 (patients MUT1-6/WT1-4, no channels), Figures S1-S3, mqpar.xml, MaxQuant tables (reporter 1-10 only), deposited R history.
- The search zip holds annot_Tejido_1.txt, which lists ten sample names (Mut1, WT1, Mut2, WT2, Mut3, WT3, Mut4, WT4, Mut5, Mut6) without channels. Reading its row order as channel order 126-131 is plausible but is an inference, so it was not used.

To unblock: the authors' channel map (or confirmation that the annot row order is 126, 127N, ... 131).

Established: Orbitrap Exploris 480, DDA, MaxQuant 2.1.3, TCEP / chloroacetamide, trypsin, 6 pooled high-pH reversed-phase fractions, CV -45/-60 or -30/-45/-60.

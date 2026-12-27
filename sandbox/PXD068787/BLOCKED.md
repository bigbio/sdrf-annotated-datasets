# PXD068787: not ready for datasets/

The text below is the annotating agent's report.

# PXD068787 - BLOCKED (no SDRF built)

Deposit: GmSymRKbeta kinase-client (KiC) peptide-library assay (16 timsTOF .d runs in raws.zip, pools 1-8 x WT/DV) and an in vivo HA-bead IP-MS of GmSYP111a from soybean hairy roots (6 .d runs in Co_IP_Raw_data.zip).

Blocker: the identity of the six IP samples is contradictory.
- Deposited folder names: Co-IP_BJ_1..3 and Co-IP_Mock_1..3. Co_IPproteins.xlsx uses the same labels. The paper (PMC13490504, Methods) says mock and rhizobium-inoculated roots expressing HA-EYFP-GmSYP111a, three biological replicates per condition, and describes the WT construct.
- Inside each .d folder, the acquisition marker file and SampleInfo.xml name the same six runs as constructs: WT, S8A, S8D, each Mock and BJ. Co_IP_protein_peptides.xlsx "Source File" uses those names.

| vial / run id | deposited name | acquisition name |
|---|---|---|
| A1 8900 | Mock_3 | WT_Mock |
| A2 8901 | Mock_1 | S8A_Mock |
| A3 8902 | Mock_2 | S8D_Mock |
| A4 8903 | BJ_3 | WT_BJ |
| A5 8904 | BJ_1 | S8A_BJ |
| A6 8905 | BJ_2 | S8D_BJ |

No source read states which is right: three WT biological replicates, or one sample each of three constructs. Genotype and replicate ids would both be guesses.

Unblock: the submitters confirm what the six IP samples express and whether they are replicates.

Sources read: PRIDE record and file list, article full text, Co_IPproteins.xlsx, Co_IP_protein_peptides.xlsx, fasta, KiC result workbook, zip listings, SampleInfo.xml of the six IP runs. Supplementary files of the article were not read.

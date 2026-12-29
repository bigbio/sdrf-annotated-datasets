# PXD000464 - BLOCKED (human file failed independent review)

Human HFF fibroblast and African green monkey COS-1 experiments, drafted as two SDRFs: human (21 rows) and COS-1 (3 rows). All 24 mzXML files are used once.

Reason: the human SDRF failed two independent reviews. The findings of the first round (biological replicates, an unsupported double digest) were repaired. The second review found that the sample numbers of the 14 E1B-deleted runs disagree with supplement Table S1: Table S1 has 2, 3, 1 where the SDRF and the deposited XML labels have 1, 2, 3. Run grouping itself is correct. The COS-1 SDRF passed review and is kept here so the dataset stays together.

Unblock: a curator renumbers `source name` and biological replicate to Table S1, or keeps the XML numbering and records a `design` conflict and limitation; then review again and promote both files.

Also open:
- The article's PMC page showed a bot check to a direct fetch and was then read with a different fetch tool. A person should decide whether that access is acceptable. The strain name, MOI, etoposide dose, 44 h treatment time and Methods wording rest on it; the second reviewer did not use that page and could not confirm them.
- The instrument difference between raw headers (XL) and PRIDE/XML is not recorded as a conflict.
- Chymotrypsin and Lys-C runs show signs of trypsin activity.
- The COS-1 manifest still says the Methods were not read.

https://www.ebi.ac.uk/pride/archive/projects/PXD000464

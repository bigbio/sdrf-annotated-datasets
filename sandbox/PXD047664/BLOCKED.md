# PXD047664 - BLOCKED (evidence manifest failed independent review)

Complexome profiling of HEK293T mitochondria, SMIM26 (CRISTA) knockout vs scramble control, SILAC with label swap, 96 raw files. A 192-row SDRF draft is kept here.

Reason: two independent reviews failed. The first found the cleavage agent written as Trypsin/P (repaired to Trypsin). The second verified every SDRF value but failed the evidence manifest: it says the publication supplement is closed, while https://ars.els-cdn.com/content/image/1-s2.0-S1097276525004721-mmc7.xlsx (sheet "Sample information", sha256 bfefddd9ac198aa2d5584ed3603da913c04cbd4dbbd359165b87cedbdab26518) is openly served and states the sample assignment that the manifest records as inferred.

Unblock: a curator adds mmc7 as a source for the assignment claims, corrects the two limitations (only the article full text was not read; Sample III/IV are Scr(H):KO(L) replicates 1 and 2), and has the dataset reviewed again. The reviewer asked for no SDRF value change.

Checked: PRIDE record and file list, deposited Data_analysis.xlsx, Gel.jpg and MaxQuant configuration, publication abstract; the reviewer additionally read the publisher supplements.

https://www.ebi.ac.uk/pride/archive/projects/PXD047664

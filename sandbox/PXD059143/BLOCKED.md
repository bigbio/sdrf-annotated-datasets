# PXD059143: blocked

Reason: spec-limitation. This is native direct-infusion (static nanoESI) MS of protein-ligand complexes, with MS1, ion-mobility and manual quadrupole-isolated CID acquisitions. comment[proteomics data acquisition method] is required, allows no reserved word, and no PRIDE:0000659 term truthfully describes these runs.

Unblock: a CV term for MS1-only and manual-isolation infusion acquisition, or a permitted reserved word for this column (maintainer ruling).

Detail:
- MSspectradata.zip holds four nested zips (FKBP51-PROTAC-VCB with and without ACN, MG-induced and rapamycin-induced FKBP12-mTOR FRB) of Waters Synapt XS .raw folders. Only the start of each was listed.
- The rapamycin run and the NaI calibration run read are TOF MS (MS1) functions; the CID titration runs read are TOF MSMS.
- The article is subscription only; it was not read beyond the abstract.

Sources:
- https://www.ebi.ac.uk/pride/archive/projects/PXD059143
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/02/PXD059143/Searchfiles.xlsx
- https://doi.org/10.1021/jasms.4c00429

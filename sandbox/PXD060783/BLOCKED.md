# PXD060783: blocked

Reason: the deposit has no per-run raw files. The only raw entry is one 30.0 GB archive (RAW_Cggenome_sp.rar) holding many Waters .raw folders, one per gel band, so comment[data file] cannot name a deposited file per run. The 224 .pkl files are peak lists and are not used as data files.

Unblock: the submitter deposits each .raw folder as its own file (for example one zip per run), or the maintainers accept run names from inside the archive; in the second case a curator can list the whole archive and build the SDRF. The submitter should also state which venom was analysed here (see below).

Details
- Organism: Cerastes gasperettii (NCBITaxon 110202), venom; RP-HPLC and SDS-PAGE, trypsin, Waters SYNAPT G2, CID, label-free.
- The deposited result table says the venom is from one female (UAE). The PRIDE protocol and the paper say a pool of CN6134 and CN6135. The sister deposit PXD060777 has the table for that pool and its own, different archive (RAW_CgPool.rar), so the two are not treated as duplicates.
- The archive listing was read only in part (HTTP range requests, about the first 2.1 GB): of the 18 folders seen, 17 match a .pkl name; Cgasp_14a_40kDaR.raw does not.
- Paper supplementary tables (including Table S1) could not be retrieved in full.

Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD060783
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/02/PXD060783/
- https://europepmc.org/article/PMC/PMC12143202 (doi 10.1093/gigascience/giaf030)
- https://www.ebi.ac.uk/pride/archive/projects/PXD060777

# PXD056344 - BLOCKED (runs bundled in multi-run archives)

Dataset: hydrogen/deuterium exchange MS (HDX-MS) of the purified Nicotiana benthamiana glucosyltransferase NbUGT72AY1, expressed in E. coli, digested online with porcine pepsin and measured on a Waters Synapt G2-Si. Five ligand states (no ligand, apo-8'-carotenal, beta-carotene, retinol, scopoletin), six exchange times (0, 10, 30, 95, 1000, 10000 s), three technical replicates (separate exchange reactions).

Reason: the only raw data are five zip archives (about 10.4 to 11.6 GB each), one per ligand state, each holding 18 Waters .raw folders. The 90 run names are not deposited files, so comment[data file] and comment[file uri] cannot point to a run, and one row per archive would merge six exchange times and three replicates.

Unblock: the submitter deposits one archive per .raw folder. Alternatively a curator decides that rows may name runs inside a bundle.

Ready for a later build (DescriptionOfRawDataFiles.xlsx, confirmed against the archive listings):

| archive | ligand state | run names (t = 0, 10, 30, 95, 1000, 10000; r = 1-3) |
|---|---|---|
| 230227_HX_470_Ba_Apo.zip | none | 230227_HX_470_Ba_Apo_t{t}_{r}.raw |
| 230227_HX_470_Ba_ApoCaro.zip | apo-8'-carotenal, 500 uM | 230227_HX_470_Ba_ApoCaro_t{t}_{r}.raw |
| 230227_HX_470_Ba_BetaCaro.zip | beta-carotene, 500 uM | 230227_HX_470_Ba_BetaCaro_t{t}_{r}.raw |
| 230227_HX_470_Ba_Reti.zip | retinol, 500 uM | 230227_HX_470_Ba_Reti_t{t}_{r}.raw |
| 230227_HX_470_Ba_Scop.zip | scopoletin, 500 uM | 230227_HX_470_Ba_Scop_t{t}_{r}.raw |

The t = 0 runs are the non-deuterated samples (acquired in HDMSE, used for peptide identification with PLGS 3.0.1); deuterated samples were acquired in HDMS. Quantification used DynamX 3.0 (maximum mass error 25 ppm).

Checked: PRIDE record and file list; full text (PMC11954892); DescriptionOfRawDataFiles.xlsx; Supplementary_Table_HDXMS.xlsx (overview and peptide sheets); the deposited PLGS output archive (file listing); ZIP central directories of all five raw archives (evidence/zip_listing.txt). The raw archives were not downloaded.

https://www.ebi.ac.uk/pride/archive/projects/PXD056344

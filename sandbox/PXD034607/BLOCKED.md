# PXD034607 - BLOCKED

Reason: no-sample-map. Seven of the 43 deposited .d.rar runs have no source stating which protein state, exposure time or replicate they hold: 27_11_2017_CP_HDX2_M_3000_1_0_01_4971.d.rar, 27_11_2017_CP_HDX2_R_3000_1_0_01_4969.d.rar, 27_11_2017_CP_HDX2_RM_3000_1_0_01_4973.d.rar, 28_11_2017_CP_HDX2_R_3_3_0_01_5008.d.rar, 28_11_2017_CP_HDX2_RM_30_2_0_01_4997.d.rar, 10_11_17_CamHDX2_M_MSMS_2_0_01_4915.d.rar, 10_11_17_CamHDX2_R_MSMS_2_0_01_4912.d.rar. Neither HDExaminer project references their paths, the PRIDE record, paper and source-data workbook list no run-to-sample table, and the reported exposure series (3 s at 0 C; 3, 30, 300 s) has no 3000 s point. Only the file-name pattern suggests their content.

Unblock: the submitter gives the protein state, exposure time and replicate (or MS/MS role) of each of those seven runs. The other 36 runs are referenced by the deposited HDExaminer projects (states 'M (Maf1 apo)', 'R (Ralgap apo)', 'RM' complex), whose grouping still needs decoding per run.

Public sources checked:
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD034607
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD034607/files/all
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10821591/fullTextXML
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/05/PXD034607/SourceData_MAFRalGAP_MJ_June062022.xlsx
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/05/PXD034607/Maf1_CamHDX2_MJReanalysis.hdx
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/05/PXD034607/Ralgap1_CamHDX2_MJReanalysis.hdx
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/05/PXD034607/ (PEAKS search archives, two .d.rar headers)

Notes for a later annotation: recombinant Toxoplasma gondii MAF1b and human RalGAPalpha1 GAP domain (PRIDE lists only Homo sapiens), immobilised pepsin digestion, Bruker impact HD (MS:1002667).

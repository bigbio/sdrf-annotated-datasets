Reason: files-missing - PXD024665 has no vendor raw files, only MGF peak lists, mzIdentML and MSF search files (66 files, 22 runs).
Unblock: the submitter deposits the 22 Thermo .raw files and states the run-to-sample mapping.

Checked:
- File list: https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD024665/README.txt (and the PRIDE files API). The .mzid files carry the PRIDE category "RAW" but are identification files.
- Paper (CC BY, PMC8227800): https://pmc-oa-opendata.s3.amazonaws.com/PMC8227800.1/PMC8227800.1.xml
- Table S2 (file name ...Table_S3.xlsx) reports 11 samples: a5 x3, aV x3, aVb3 x3, control x2. See samples.tsv. It gives no run names.

Observations for a later annotation:
- Run names end in Sun_I2x, L2x/L6x/L9x, M2x/M6x/M8x, N6x/N8x/N9x, O9x. No source read here says which letter is which construct or control, or what the last digit (1/2) is. The search results may help establish the first; this was not analysed.
- The background of the control embryos was not established.
- PRIDE lists "Q Exactive"; its sample processing protocol says Q Exactive Plus. Confirm from raw headers.
- PRIDE states 10 ppm / 0.02 Da, Mascot, trypsin, 2 missed cleavages. The N82 mzIdentML (Scaffold export) records 5 ppm / 0.01 Da and also lists N-terminal variable modifications (-18, -17) besides Oxidation (M) and Carbamidomethyl (C). Settle this from the MSF/parameter files.
- No SDRF draft was written, since it could only name peak lists.

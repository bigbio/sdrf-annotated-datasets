# PXD039084 - BLOCKED (all runs bundled in one archive)

Dataset: rice (Oryza sativa) shoot and root proteomes of cultivar Pusa-44 and its near-isogenic line NIL-23 (Pup1 QTL), grown with (16 ppm) or without phosphorus, 45 days old; 2 genotypes x 2 tissues x 2 conditions x 3 biological replicates = 24 samples, label-free, Waters Synapt G2, MSE.

Reason: the only raw data is Raw_file.rar (9.4 GB), which holds all 24 Waters .raw folders. An SDRF row must name a deposited file, so all 24 label-free rows would name the same archive; the run folder names are not deposited files.

Unblock: the submitter deposits one archive per .raw folder. Alternatively a curator decides that rows may name runs inside a bundle. The sample-to-run mapping is already established, so a build can follow directly.

Ready for a later build (run folder Pratap_Raw/29012021_GG_<code>_<1-3>.raw):

| code | genotype | tissue | phosphorus |
|---|---|---|---|
| PZL | Pusa-44 | shoot | none (-P) |
| PFL | Pusa-44 | shoot | 16 ppm (+P) |
| PZR | Pusa-44 | root | none (-P) |
| PFR | Pusa-44 | root | 16 ppm (+P) |
| NZL | NIL-23 | shoot | none (-P) |
| NFL | NIL-23 | shoot | 16 ppm (+P) |
| NZR | NIL-23 | root | none (-P) |
| NFR | NIL-23 | root | 16 ppm (+P) |

Basis of the codes: the Treated:Control ratios of supplementary Tables S1/S2 (shoot of NIL-23 under -P) equal those of sheet NZL_Vs_NFL in LFQ_data.xlsx, and those of Tables S3/S4 (shoot of Pusa-44) equal sheet PZL_Vs_PFL (all rows match). Sheets PZL_Vs_PFL and PZR_Vs_PFR label Z as treated and F as control. R as root follows from the study having only shoot and root.

Technical settings: trypsin (sample protocol); PLGS search, 50 ppm precursor, 100 ppm fragment, 1 missed cleavage, Carbamidomethyl (C) and Oxidation (M) (data protocol and Sample_Info sheet; fixed or variable status is not stated). The _extern.inf of PZR_3 shows low- and high-energy parent functions (MSE, data-independent), so dia-acquisition applies with ms-proteomics and plants. The protocol mentions three runs for each sample, but one .raw folder per sample was seen.

Checked: PRIDE record and file list, FTP directory, archive member names and one _extern.inf (HTTP range), LFQ_data.xlsx, the deposited .DAT peptide tables (start and column names), Europe PMC and Unpaywall (article closed access, abstract only), publisher supplementary files mmc1-mmc5.

https://www.ebi.ac.uk/pride/archive/projects/PXD039084

Reason: no-channel-map. The TMT reporter channels are not assigned to the three temperatures anywhere public.
Unblock: The submitter provides, for each raw file group (1-*, 2-*, 3-*, 4-*), which TMT channel carries which temperature and biological replicate, and re-deposits a valid 1-1.raw.

# PXD021460 (Triticum aestivum cv. Chinese Spring, filling grain, 1 h heat treatment)

## What is established
- Design (PMID 33849452, DOI 10.1186/s12864-021-07560-y): 20 (control), 30 and 40 degrees C, four biological replicates each, 12 samples, TMT labelling.
- Deposited search parameters (6050TQ_mqpar.xml): MaxQuant 1.5.2.8; reporter ion MS2; only TMT6plex 126, 127 and 128 (Lys and N-term) configured; 18 fractions (1.raw to 18.raw); Trypsin/P, 2 missed cleavages; fixed Carbamidomethyl (C); variable Oxidation (M) and Acetyl (Protein N-term); main search 4.5 ppm, fragment 0.02 Da.
- File list: 72 names, 1-1.raw to 4-18.raw.
- The paper's Additional file 4 gives protein values in columns P20_1 to P40_4 (temperature and replicate), without any channel labels.

## What is missing
- No channel-to-temperature assignment in the PRIDE record, the mqpar, the article text, Figure 1 or the supplementary spreadsheets inspected. The column order of Additional file 4 is not evidence of the channel order.
- That the groups 1-* to 4-* are the four biological replicates is likely from the counts but not stated.

## Other discrepancies for the submitter
- 1-1.raw is 6603 bytes and contains the text of the PRIDE submission summary, not instrument data.
- PRIDE lists the instrument as LTQ Orbitrap; the header of 1-2.raw records a Q Exactive Orbitrap (method Proteome_TMT_onecolumn_40min_TOP20_30s).
- The mqpar covers one run folder (6050TQ_03, files 1.raw to 18.raw) and names an Ensembl Plants FASTA; the description names IWGSC RefSeq v1.1.

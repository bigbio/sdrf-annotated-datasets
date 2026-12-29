# PXD046187 - HCM and non-failing donor myocardium, IN-Seq fractions (DIA)
Status: BLOCKED - 30 of 56 deposited samples have no identity or group in any source read.
- 168 raw files = 56 samples x 3 extracts (C, M, S).
- The publication (Nollet et al. 2024, PMID 38853772) analyzed proteomics on 26 samples (18 HCM, 8 non-failing donors).
- Matching the deposited report-pg-global.tsv to the paper's supplement s005 'Proteomics' sheet (identical values) resolves those 26:
  NF donors: 5=3112, 10=7040, 21=4021, 26=8004, 32=6008, 44=7054, 56=4049, 61=5039.
  HCM G-: 20=233, 36=235, 55=244, 25=247, 40=252, 4=254, 51=256, 31=257, 39=261.
  HCM G+: 59=234, 48=236, 54=246, 29=251, 43=253, 35=259, 24=262, 64=263. HCM unknown genotype: 60=250.
- The other 30 sample numbers appear in no source; they may be other cohort members (47 HCM + 20 donors), which cannot be assumed.
- To unblock: submitter provides the sample-number to patient/group table for all 56.
- Demographics for the 26 are in supplement s002 (Table S2). DIA-NN log (dia-nn.zip): --cut K*,R*, 1 missed cleavage, fixed carbamidomethyl, variable Met oxidation, automatic mass accuracy.

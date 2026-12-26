# PXD058697
Status: BLOCKED (no SDRF built).

Established: mouse heart, iTRAQ 8-plex, TripleTOF 5600, 18 high-pH fractions (Stephan_1_1..18 .wiff). Publication: Circ Heart Fail 2025, doi 10.1161/CIRCHEARTFAILURE.124.011867 (PMC11995854), 3 biological samples per group for 4 genotypes (CTL, Obsc KO, Obsl1 KO, dKO); the preprint supplement legend says three pooled biological samples from 6-month-old males per group.

Blocker: no iTRAQ channel to sample map. protein-peptides.csv shows reporter signal mainly in 113-118 (some 119/121), which does not fit 12 samples in one 8-plex, and nothing states which genotype or replicate is in which channel.

Sources tried: PRIDE record and file list, protein-peptides.csv, bioRxiv 10.1101/2022.08.24.505098 main PDF (supplement page HTTP 429), NCBI efetch full text, Europe PMC supplementary files (not open access), AHA supplement page (HTTP 403), sdrf-tools channel-evidence (Europe PMC HTTP 500).

To unblock: Supplemental File 3 of the paper if it labels channels, or the submitter's iTRAQ sample sheet (including which channels/genotypes this single set holds).

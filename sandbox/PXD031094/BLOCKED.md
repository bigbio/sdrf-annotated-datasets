# PXD031094 BLOCKED

Reason: PRISMA sample-file map not stated by any source.

Unblock: A table from the authors giving the peptide (sequence and phosphosite) for every membrane spot number, and confirmation of the replicate.plate_spot header code. (ask the authors).

The 503 PRISMA raw files are named by date and a running number. Their headers hold a code of the form replicate.plate_spot (e.g. 1.1_1, 2.4_316, input1) with 166 distinct spot numbers in 1-316. No source read (paper, supplementary Tables S1-S3, STAR Protocols article, Mendeley fasta files, prismaR repository file listing, data and vignettes, PRIDE record and search outputs) gives which peptide is at which spot number. Table S3 lists 166 peptides in claudin order, but assigning them to spot numbers by order would be inference.

The file PXD031094.sdrf.tsv kept here is a partial draft of the CoIP arm only (107 runs, baits and replicates stated by the raw file names). It must not be published as the annotation of the whole deposit without a maintainer decision.

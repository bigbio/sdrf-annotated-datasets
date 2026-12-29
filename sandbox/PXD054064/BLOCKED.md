# PXD054064 - BLOCKED (SILAC channel map not established)

Dataset: "Trans-branching of polyubiquitin chains orchestrates the DNA replication stress response" (Homo sapiens, HEK 293T, SILAC PCNA interactome, Orbitrap Exploris 480, 39 raw files). Two experiments: PIP-E363 versus PIP-E363 delta-RING (double SILAC, 3 replicates x 7 fractions = 21 runs; also re-searched with GlyGly(K)) and the VCP inhibitor experiment (triple SILAC, 3 replicates x 6 fractions = 18 runs).

Reason: the label-to-condition assignment is missing for both experiments. For the VCPi experiment the deposit lists three conditions but does not say which is light, medium or heavy. For the double-SILAC experiment the protocol says one of the three replicates is label-swapped but does not say which. The deposited MaxQuant parameter files name experiments only R1-R3, and the deposited PCNA-interactome protein ratios show no clearly inverted replicate.

Unblock: the label state of each condition in each replicate of both experiments, from the submitter or from the Methods/supplement of the article (doi:10.1038/s41586-026-11384-9).

Checked: PRIDE record and file list; mqpar.xml, parameters.txt and summary.txt of all three result archives (PDF summary tables of two were downloaded); proteinGroups.txt of the PCNA interactome search; Europe PMC search (article and preprint: no full text or supplement); publisher article and supplement URLs (HTTP 503); preprint full text (Europe PMC HTTP 500, bioRxiv refused). Not read: article, preprint full text, VCPi proteinGroups.txt (download failed).

Settled for a later attempt: files R<n>_<k> give replicate n and the fraction order (summary.txt); VCPi labels are Lys4/Arg6 (medium) and Lys8/Arg10 (heavy); trypsin, up to 2 missed cleavages; carbamidomethyl fixed; N-terminal acetylation, Met oxidation, NEM (and GlyGly(K) in the VCPi and diGly searches) variable.

https://www.ebi.ac.uk/pride/archive/projects/PXD054064

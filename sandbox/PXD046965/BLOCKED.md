Reason: files-missing - the archive with the dolphin prestin Cl-/HEPES runs on PRIDE is corrupt, so the annotation is incomplete.
Unblock: the submitters re-upload rawFiles_DolphinPrestin_Cl_HEPES.zip intact; a curator also decides the organism part for purified recombinant proteins.

Checked:
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/12/PXD046965/rawFiles_DolphinPrestin_Cl_HEPES.zip : 4389605813 bytes, no zip header at the start, no central directory at the end, zero-filled in every range sampled beyond about 62-66 MB (100 MB spacing over the whole file).
- The three other raw archives read correctly (73 unique raw files).
- Paper: https://europepmc.org/article/PMC/PMC10699807
- The PRIDE record lists only Homo sapiens (the expression host line); the proteins are from Tursiops truncatus and Mus musculus.

Partial files: PXD046965-hdx.sdrf.tsv (71 MS1-only exchange and control runs), PXD046965-msms.sdrf.tsv (2 DDA runs), with their evidence manifests.

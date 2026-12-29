# PXD047965: not ready for datasets/

The text below is the annotating agent's report.

# PXD047965 - BLOCKED (no SDRF built)

MOLM13 AML cells treated with FHD-286 (100 nM, up to 48 h), TMT10, 25 fractions of one multiplex "Plex1" (Fiskus et al. 2024, PMID 38437498, PMC11830987).

## Why blocked
No channel-to-sample map: the time points, replicate numbers and TMT channel of each are not stated anywhere that could be read. The PRIDE record names no channels; raw file names and the pepXML search header do not either.

## Sources read and not read
- Read: PRIDE record and file list; the article's PMC front matter and abstract; the header of one raw file (first 2 MB); the start of one pepXML file.
- Not read: the article body and supplements. NCBI efetch returns front matter only; Europe PMC supplementaryFiles failed with connection errors on repeated tries. The article carries a rights statement reserving text and data mining and AI training, so no publisher-site retrieval was attempted.

## Other observations
The raw header of F01 names an Orbitrap Fusion Lumos; PRIDE lists Orbitrap Exploris 480. PRIDE also mentions DF16835 cells labelled with TMTpro 16, but only the TMT10 files are deposited.

## What would unblock
The TMT10 channel assignment (time point and replicate per channel) from the authors.

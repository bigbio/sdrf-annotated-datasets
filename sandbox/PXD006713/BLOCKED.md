# PXD006713 (Beauveria bassiana Rpd3 proteome, TMT): blocked

**Reason:** No source read states which sample is in which TMT channel. The PRIDE sample processing protocol says four samples (wild type ARSEF 2860 and the delta-rpd3 mutant; the data processing text mentions two biological repeats) were labelled with TMT 126, 128, 129 and 131, but does not pair channels with strains or replicates.

**Unblock:** The submitters, or the full text or supplement of the paper (DOI 10.1111/1462-2920.14100), give the channel to sample table (channel, strain, biological replicate).

## What was checked

- PRIDE record and file list: 21 RAW files (suffixes 1-21), one Mascot .dat, one .mgf; no design file. https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD006713
- Paper: Europe PMC has the abstract only (not open access, no PMCID, no supplementary files listed). https://europepmc.org/article/MED/29575704
- Publisher page answered HTTP 403; not retried by another route. https://doi.org/10.1111/1462-2920.14100
- OpenAlex lists no open copy. A figshare search by DOI returned nothing.
- First 600 kB of the Mascot result file: method "TMT 6plex_LiZn5" declares channels 126-131 and ratios between them, with no sample names. https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/08/PXD006713/Qing_Cai_Rpd3_SIR2_Proteome_Beauveria_bassiana.dat
- Sister acetylome deposit PXD006714: the same labelling text; summary.txt and parameters.txt of its MaxQuant output name no sample per channel. Output archive listed at https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD006714/files/all

## Other points for whoever unblocks it

- The protocol states 20 proteome fractions; the deposit has 21 RAW files.
- The deposit titles and file names mention Sir2, but the protocol describes only wild type and delta-rpd3.
- The published datasets/PXD006714 SDRF of the sister study has six samples on channels 126-131, including 127 and 130, which the protocol does not list. It should be re-examined.

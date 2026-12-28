# PXD059781 - BLOCKED (no run-to-sample map; deposit files and description do not agree)

Reason: No public source assigns the deposited runs to the four conditions (RY2 and 2001-84, at 0 and 96 hpi) or to their replicates, and the deposited search file does not belong to the deposited raw runs.
Unblock: The submitters give a run-to-sample table for the runs inside DIA_Raw_1.tar.gz, and confirm which raw files (timsTOF .d here, or the Thermo .raw files in PXD059433) are the phosphoproteomics data.

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD059781
Publication: PMID 40624762, PMCID PMC12234378, DOI 10.1111/mpp.70122

## What is established
- Organism: Stylosanthes guianensis (PRIDE: subsp. guianensis), leaf. Paper: cultivar RY2 (susceptible) and accession 2001-84 (resistant), inoculated with Colletotrichum gloeosporioides, sampled at 0 and 96 hpi, three biological replicates per condition (12 samples).
- Deposit: two files, DIA_Raw_1.tar.gz (63.4 GB) and 20231204_151537_22P14570001.sne (3.1 GB, Spectronaut).
- First member of the archive: 22P18550001_BB2_1_8374.d (Bruker timsTOF Pro; DIA method whose name ends in "phosphorylation"; acquired 2022-10-31; sample name 22P18550001). The name carries no condition or replicate. Only the start of the archive was read, so the other run names and the run count are not known.
- The parts of the .sne that were read (first and last 3 MB) list 27 runs, 22P14570001.raw to 22P14570027.raw, processed in September 2022. No condition or replicate assignment was found in those parts.

## Why blocked
- The run codes are facility numbers. Neither the PRIDE record nor the article text says which code is which sample. Run order does not establish condition or replicate.
- The .sne names Thermo runs that are not in this deposit. Archives of the companion deposit PXD059433 (plasma-membrane proteomics of the same paper) start with files of that series (for example 22P14570001.raw), and its .sne has the same size and the same first 3 MB. 27 runs also do not match the 12 samples described.
- The PRIDE sample protocol gives Fusion Lumos for the phosphoproteomics and timsTOF Pro for the plasma-membrane samples, while this deposit's structured instrument field and its first run are timsTOF Pro. The two deposits may have their files crossed, or the protocol may have the instruments swapped. This is not settled.

## Not read
- The supplementary files (including the method text in Data S1) could not be downloaded from Europe PMC (server error).
- The figshare deposit named by the paper (10.6084/m9.figshare.28937324) lists phenotype, enzyme-activity and image data; only the start of its file list was read.

No SDRF or provenance record was produced.

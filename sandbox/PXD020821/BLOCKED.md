# PXD020821 - BLOCKED (channel map and sample map not establishable)

Dataset: "Proteom-wide analysis of lysine N-homocysteinylation and Hcy-induced proteom changes in Saccharomyces cerevisiae" (PRIDE, Q Exactive). Publication: PMID 33797904, DOI 10.1021/acs.jproteome.0c00937.

Reason: the iTRAQ 8plex channels cannot be assigned to samples, and most run names in the modification-mapping part are codes that no source read describes.
Unblock: the submitter supplies a sample sheet with the reporter-channel assignment for each iTRAQ experiment and, for every raw file group, the organism, material, treatment and replicate.

## What is established
- PRIDE lists Saccharomyces cerevisiae, Mus musculus, Bos taurus and Equus caballus, with no sample table.
- The mzIdentML results (.dat.xml.gz) name the run behind each search and give modifications and tolerances.
- iTRAQ 8plex searches cover two run sets: 709091804perl_AJ_hpH_* and 710112172perl_B1B2B3B4BHcy1BHcy2BHcy3BHcy4_*. The second name suggests four control and four Hcy samples, but no source read gives their reporter order. Nothing read says what "AJ" is.
- Modification-mapping run sets: *HTL (0, 1, 5, 10 by 0, 1, 10), 80413913perl_T31, 80413914perl_T310, 812143094perl_1 to 812143103perl_10, Liwt, LiCbs, Brwt, BrCbs, Hcy2mgB, Hcy2mgUB, HTL3mgB, HTL3mgUB, Cyt0/10, BSA0/10, Hist0/10, Mio0/10, spn0/10+100, Histy0/10+100/1000.
- Supplementary Table S1 (N-Hcy sites) has codes for experimental conditions (1 to 5d) but does not tie them to file names. Supplementary Table S2 lists other modifications at those sites.

## Why blocked
- No channel map: PRIDE record, search results and both supplementary files give none; the article text is closed access and was not read.
- No sample map: meanings of AJ, T31, T310, the numbered runs 1 to 10 and several other codes are not stated. Reading organism, tissue or treatment from the file names would be guessing.
- Biological replicates cannot be established from run names.

No SDRF or provenance record was produced.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD020821
- https://doi.org/10.1021/acs.jproteome.0c00937
- https://doi.org/10.1021/acs.jproteome.0c00937.s001
- https://doi.org/10.1021/acs.jproteome.0c00937.s002

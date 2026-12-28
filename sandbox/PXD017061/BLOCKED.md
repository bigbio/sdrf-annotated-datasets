# PXD017061 - BLOCKED (iTRAQ channel to sample map not available)

Reason: no public source that could be read says which iTRAQ 8-plex channel holds which sample (virus or PBS, wild type or knockout, replicate).
Unblock: the submitter supplies the channel to sample table (or the article's methods/supplement showing it), and says which WIFF files the archive holds.

Dataset: "Analysis of protein expression in the lung of mice infected with influenza virus(WSN)" (https://www.ebi.ac.uk/pride/archive/projects/PXD017061).
Publication: Rai et al. 2020, Cell Microbiol, PMID 32596986, DOI 10.1111/cmi.13242; corrigendum PMID 33569910, DOI 10.1111/cmi.13304.

## What is established
- Organism Mus musculus, lung. PRIDE record: C57B/6 wild type and knockout mice, intranasal influenza virus (WSN) or PBS for 24 hours, two repeats per group. The article abstract names p27Kip1 knockout mice in its in vivo experiments.
- Instrument in PRIDE: TripleTOF 5600. Trypsin, iTRAQ labelling, SCX fractionation.
- Deposited files: Rawdata.rar (raw data) and DATA1-txt.rar (one peptide summary and one protein summary).
- Peptide summary: spectra come from 20 runs, P150358_1.wiff to P150358_20.wiff. Its modification column shows iTRAQ8plex (Y) and Oxidation (M); no reporter intensities or ratios are in either table.
- Rawdata.rar holds Rawdata_2.tar.gz, Rawdata_3.tar.gz, Rawdata_4.tar.gz and Rawdata_5.tar.gz (no Rawdata_1.tar.gz is listed). Only the first member of each was read (P150358_13, _17, _20 and _6 .wiff), so it is not established whether all 20 runs are deposited.

## Why blocked
- PRIDE describes four groups with two repeats each but gives no channel assignment; the deposited tables give none.
- The article is closed access (no PMC copy, no open copy per Unpaywall); the publisher page answered HTTP 403. The methods and any supplement were not read. The corrigendum text was not read either.
- Europe PMC has no full text for PXD017061 and a figshare search returned nothing.

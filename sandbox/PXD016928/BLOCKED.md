# PXD016928 - BLOCKED (biological replicate structure of set Z8130TQ cannot be established)

## What is established
- 54 Thermo raw files: three TMT6plex sets (prefixes 71225TQ, Z8130TQ, S8207TQ), each 18 high-pH reversed-phase fractions. The fraction number is the file-name suffix and matches the Fraction column of each set's summary.txt (Z8130TQ search tables call the files 1 to 18).
- Channel map (see channel-map.tsv):
  - 71225TQ: TMT126 wild type, TMT129 Akap3-/-, TMT131 Akap4-/Y.
  - Z8130TQ: TMT126 and TMT127 wild type, TMT128 and TMT129 Akap3-/-, TMT130 and TMT131 Akap4-/Y.
  - S8207TQ: TMT126 wild type, TMT130 Akap3-/-, TMT131 Akap4-/Y; the other three channels carry only isotopic leakage.
- How it was derived:
  - Reporter m/z read from one raw file per set (71225TQ_18, Z8130TQ_13, S8207TQ_2) and matched scan by scan to the reporter columns of msms.txt, which fixes the tag behind each MaxQuant reporter index.
  - Genotypes come from depletion of the Akap3 and Akap4 protein groups in the corresponding channels of proteinGroups.txt.
  - For 71225TQ the deposited report table (columns WT, A3, A4) agrees independently (Pearson r of log ratios about 0.95 for the matching channel).
  - For Z8130TQ and S8207TQ no deposited file names the channels; the genotype assignment there rests on the knock-out protein signature only.
- Organism Mus musculus; sperm isolated from the vas deferens of adult (2 to 3 month) male mice.
- Search (MaxQuant 1.5.2.8, parameters.txt and summary.txt): Trypsin/P, 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), fragment tolerance 0.02 Da. Precursor tolerance 20 ppm first search and 5 ppm main search (PRIDE data protocol). Label TMT6plex (reporter ions; acquisition method folder "TMT6" in the Z8130TQ and S8207TQ headers).
- Instrument: the three raw headers read say "Q Exactive Orbitrap"; the PRIDE record says Q Exactive Plus. Use the header unless the submitter says otherwise.

Reason: The PRIDE record states three experimental repeats with 6 mice of each genotype, but there are four channels per genotype (one in 71225TQ, two in Z8130TQ, one in S8207TQ). No accessible source says whether the two Z8130TQ channels of a genotype are different biological samples or one sample labelled twice, how mice were pooled per channel, or whether material was shared between sets. The SDRF column characteristics[biological replicate] has no value for "unknown", so writing it would be a guess. The article (PMID 31969357) has no open full text (publisher page returned HTTP 403; no Europe PMC full text or preprint found).

Unblock: The submitter, or a curator with access to the article methods, states for each set and channel which biological sample or mouse pool it holds (in particular Z8130TQ 126 vs 127, 128 vs 129, 130 vs 131). The channel map here can then be used directly.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD016928
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/01/PXD016928/ (71225TQ_txt.zip, Z8130TQ_txt.zip, S8207TQ_txt.zip, raw files)
- https://doi.org/10.1242/dev.181057

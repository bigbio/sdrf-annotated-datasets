# PXD010354 - BLOCKED

Study: lysine acetylome (anti-Kac enrichment) of Cryptococcus neoformans H99 (wild type, dac2 and dac4 deletions),
Candida albicans SC5314 and Aspergillus fumigatus Af293; Q Exactive Plus, MaxQuant 1.5.2.8 (PRIDE record and
Commun Biol 2019, PMID 31069264, PMC6494858). 58 raw files are deposited in five groups (PRIDE only; no MassIVE
involvement). At the time of writing there is no datasets/ or sandbox/ entry for PXD010354 on main.

## Why it is blocked

1. TMT channel-to-sample maps are not established (three of the five groups, 22 files).
   - 6416-dac2dac4 (12 files = 3 sets x 4 fractions): the MaxQuant parameter files use only TMT6plex 126, 129 and 131
     (reporter intensity 0/1/2). Neither the paper, Supplementary Data 1-8, Supplementary Information PDFs, the
     PRIDE record nor the deposited MaxQuant files say which channel is H99, dac2 or dac4.
   - 6415-H99 (6 files, one search with 6 "fractions", TMT6plex 126-131 declared): no channel map, and no statement
     whether the 6 files are fractions of one set or the five H99 replicates (30 C / 37 C) the supplement mentions.
   - 5112-H99 (4 files): searched with TMT6plex 128/129 (MaxQuant 1.4.1.2, the project path says iTRAQ); no map,
     no condition for the sample.
   Run names, folder letters and file order do not establish these identities.
2. Label state conflicts inside the deposit. The PRIDE protocol says all peptides were TMT 6-plex labelled, but the
   deposited searches for 7123-SC5314 and 7173-Af293 (36 files) are label-free ("Standard", no isobaric labels, no
   TMT modifications). Raw-file headers were not read  so the true labelling of those groups is unresolved.
3. Replicate/condition identity for 7123 and 7173: the paper states triplicates, with C. albicans yeast+hyphae and
   A. fumigatus 30 C+37 C protein pooled per replicate, and the deposit has three separate searches (folders 01-03,
   6 fractions each). The pairing of search folders to biological replicates is consistent but not stated for any
   individual raw file.
4. Whole-deposit coverage is impossible: at most 36 of 58 runs could be annotated, so a complete SDRF cannot be
   written. The groups are also separate analyses (different organisms, search settings and MaxQuant versions) and
   would need separate SDRF files.
5. PRIDE sample attributes (organism part "fungal cell", disease "fungal meningitis") are submitter dropdowns for
   C. neoformans only and do not describe the other organisms; no tissue/organ term applies to cultured fungal cells
   (sdrf-tools rules would flag organism part).

## Established from public sources

- Organisms: C. neoformans var. grubii H99 (NCBITaxon 235443), C. albicans SC5314, A. fumigatus Af293.
- Enzyme Trypsin/P, up to 4 missed cleavages; fixed Carbamidomethyl (C); variable Acetyl (K), Acetyl (Protein N-term),
  Oxidation (M); precursor 20 ppm first search / 4.5-5 ppm main, fragment 0.02 Da (6415) or search-file default
  (summary.txt/parameters.txt in the PRIDE zip archives); FDR 1 %.
- Instrument Q Exactive Plus, EASY-nLC 1000, NCE 28, HCD; anti-acetyllysine antibody (PTM Bio) enrichment after
  high-pH fractionation.
- Biological triplicates for H99, dac2 deletion, dac4 deletion (Commun Biol Supplementary Information, Fig. 1 legend).

## What would unblock it

- The submitter (PRIDE contact) or the authors stating the TMT channel -> sample (H99 / dac2 / dac4 / 30 C / 37 C) map
  and set -> file mapping for 5112, 6415 and 6416, and confirming whether 7123 and 7173 are label-free.
- Alternatively, annotate only 7123-SC5314 and 7173-Af293 as two label-free SDRFs in sandbox/ after confirming
  the label state from raw headers and the folder-to-replicate pairing, reporting the other 22 runs as uncovered.

## Public sources read

PRIDE record and file list, PMC6494858 full text and supplementary files, and the MaxQuant mqpar.xml, parameters.txt,
summary.txt, evidence.txt and proteinGroups.txt inside the deposited zip archives.

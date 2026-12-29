# PXD020848 - BLOCKED (no TMTpro channel to sample map)

Zinn et al., J Proteome Res 2021, "Improved Proteomics-Based Drug Mechanism-of-Action Studies Using
16-Plex Isobaric Mass Tags" (https://doi.org/10.1021/acs.jproteome.0c00900, PMID 33621079).
Checked 2026-12-28.

Reason: nothing that could be read says which sample or E. coli spike level is in which TMTpro 16-plex channel.
Unblock: a table from the authors (or the article's methods/figure text, if it states it) giving, for each of the
sample identifiers P0231217, P0231233, P0236699A01, P0236715A01, P0236731A01 and P0236747A01, the content of all
16 channels (human material, E. coli relative abundance, replicate) and the human cell line.

## What is established

- 29 `.raw.gz` files and 29 Mascot `.dat` results. No design, sample or parameter table in the deposit.
- The `.dat` headers that carry search settings (27 read; two were not captured) search the database
  `uniprot2018_human-ecoli`, Trypsin/P, with Carbamidomethyl (C), Oxidation (M), Acetyl (protein N-term),
  TMTpro (K) and TMTpro (N-term), 10 ppm precursor tolerance, and 0.02 Da or 0.5 Da fragment tolerance.
- Method names read from raw file headers: `120min_HCD-IQ_TMT` (for example 06885 C01-C03, 06877 R3),
  `120min_HCD-IQ_TMT_04` (06885 C04-C06, 06877 R2) and `120min_MultiNotch_HCD` (06883, 06884, 06877 R4).
  Some header reads returned no method name. The instrument string read is Orbitrap Fusion Lumos.
- Supplementary Figure S1G describes a two-proteome spike-in (E. coli in human) labelled with TMTpro, analysed
  with 0.4 or 0.7 m/z isolation width or SPS-MS3 on an Orbitrap Fusion Lumos, with E. coli relative
  abundances 0.0, 0.1, 0.2, 0.5 and 1.0. That this deposit is that experiment is an inference from the
  database name and method names. The figure gives no channel assignment.
- The PRIDE record names Homo sapiens and Escherichia coli and gives no cell line or channel layout for these runs.

## Sources read

- PRIDE project record and file list.
- Headers of the deposited `.dat` files and of the raw files.
- All four supplementary files from the ACS figshare deposit: the PDF (figures S1, S2, tables S1, S2) and three
  workbooks (thermal proteome profiling, 2D-TPP, proteome dynamics). A text search of the workbooks found none of
  this deposit's sample identifiers. The only channel layout seen (proteome dynamics, SILAC with Indisulam) and the
  2D-TPP channel pairs belong to other experiments.

## Not readable

- Article main text: Europe PMC holds the abstract only (not open access).
- pubs.acs.org supplementary page: HTTP 403. The supplement itself was obtained from figshare.

## Not done

Reporter ion intensities in the `.dat` files were not used to assign channels: a map derived from the measured
ratios would be an inference, not a documented design.

## Evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD020848
- https://doi.org/10.1021/acs.jproteome.0c00900.s001 (also .s002, .s003, .s004)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/02/PXD020848/
